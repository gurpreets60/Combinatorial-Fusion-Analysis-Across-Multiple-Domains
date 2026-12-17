"""The scoring systems: about ten models of different kinds, the same preprocessing for all, and out-of-fold scoring.

Speed: the neural net and nearest neighbours run on the GPU (torch, CUDA); XGBoost runs on the GPU above 20,000 training
items (below that the CPU is faster); forests use every CPU core; the SVM switches to a kernel approximation (Nystroem)
above 10,000 training items. Scores are cached per model and data split, so a run repeated only retrains what changed.

Panels (PANEL_VERSION changes whenever a setting changes, so old caches are not reused)
  classification: lr, lda, nb, knn, svm, tree, rf, et, xgb, mlp       five-model phase: lr, knn, svm, xgb, mlp
  regression:     ridge, lasso, spline, svr, knn, tree, rf, et, xgb, mlp  five-model phase: ridge, knn, svr, xgb, mlp
"""
from __future__ import annotations

import hashlib
import os
import time
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.ensemble import ExtraTreesClassifier, ExtraTreesRegressor, RandomForestClassifier, RandomForestRegressor
from sklearn.kernel_approximation import Nystroem
from sklearn.linear_model import LassoCV, LogisticRegression, RidgeCV
from sklearn.naive_bayes import GaussianNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import SplineTransformer
from sklearn.svm import SVC, SVR
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor
from xgboost import XGBClassifier, XGBRegressor

PANEL_VERSION = "p1"
DEV = "cuda" if torch.cuda.is_available() else "cpu"
KIND = {"lr": "linear", "lda": "linear", "ridge": "linear", "lasso": "linear", "nb": "probabilistic", "spline": "additive",
        "svm": "kernel", "svr": "kernel", "knn": "neighbours", "tree": "single tree", "rf": "bagged trees", "et": "bagged trees",
        "xgb": "boosted trees", "mlp": "neural network"}
LABEL = {"lr": "logistic regression", "lda": "linear discriminant", "nb": "naive Bayes", "knn": "nearest neighbours",
         "svm": "SVM (RBF kernel)", "tree": "decision tree", "rf": "random forest", "et": "extra trees", "xgb": "XGBoost",
         "mlp": "neural network (MLP)", "ridge": "ridge regression", "lasso": "lasso", "spline": "splines (additive)",
         "svr": "SVR (RBF kernel)"}
CLASSIFIERS = ["lr", "lda", "nb", "knn", "svm", "tree", "rf", "et", "xgb", "mlp"]
REGRESSORS = ["ridge", "lasso", "spline", "svr", "knn", "tree", "rf", "et", "xgb", "mlp"]
# the five-model phase (after the first ten projects): one model of each very different kind
FIVE_CLASSIFIERS = ["lr", "knn", "svm", "xgb", "mlp"]
FIVE_REGRESSORS = ["ridge", "knn", "svr", "xgb", "mlp"]


# ------------------------------------------------------------------------------------------------ preprocessing
class Prep:
    """Fitted on training rows only. Numbers: median for missing, clipped to the 0.5-99.5th percentiles (columns with
    more than 10 distinct values), standardised. Categories: one column per level seen in at least 1% of rows (at most 30)."""

    def fit(self, df: pd.DataFrame):
        self.num = [c for c in df.columns if pd.api.types.is_numeric_dtype(df[c]) and not pd.api.types.is_bool_dtype(df[c])]
        self.cat = [c for c in df.columns if c not in self.num]
        X = df[self.num].to_numpy(float)
        self.med = np.nanmedian(X, 0) if X.size else np.zeros(0)
        X = np.where(np.isnan(X), self.med, X)
        many = np.array([len(np.unique(X[:, j])) > 10 for j in range(X.shape[1])], bool)
        lo, hi = (np.percentile(X, [0.5, 99.5], axis=0) if X.size else (np.zeros(0), np.zeros(0)))
        self.lo, self.hi = np.where(many, lo, -np.inf), np.where(many, hi, np.inf)
        X = np.clip(X, self.lo, self.hi)
        self.mu, self.sd = X.mean(0), np.where(X.std(0) > 0, X.std(0), 1.0)
        self.levels = {}
        for c in self.cat:
            vc = df[c].astype(str).value_counts()
            self.levels[c] = list(vc[vc >= max(1, 0.01 * len(df))].index[:30])
        return self

    def transform(self, df: pd.DataFrame) -> np.ndarray:
        X = df[self.num].to_numpy(float)
        X = (np.clip(np.where(np.isnan(X), self.med, X), self.lo, self.hi) - self.mu) / self.sd
        parts = [X] + [(df[c].astype(str).to_numpy()[:, None] == np.array(self.levels[c])[None, :]).astype(float) for c in self.cat]
        return np.hstack(parts).astype(np.float32)


# ------------------------------------------------------------------------------------------------ GPU models
class TorchMLP:
    """Two hidden layers (256, 128), ReLU, dropout 0.1, AdamW; early stopping on 10% of the training rows."""

    def __init__(self, task, k=2, seed=0, epochs=300, patience=25):
        self.task, self.k, self.seed, self.epochs, self.patience = task, k, seed, epochs, patience

    def fit(self, X, y):
        g = torch.Generator().manual_seed(self.seed)
        torch.manual_seed(self.seed)
        n = len(X)
        self.batch = 256 if n < 10000 else 1024 if n < 100000 else 4096   # bigger data, bigger batches keep the GPU busy
        perm = torch.randperm(n, generator=g).numpy()
        nv = max(int(0.1 * n), 1)
        va, tr = perm[:nv], perm[nv:]
        out = 1 if self.task != "multiclass" else self.k
        self.net = torch.nn.Sequential(torch.nn.Linear(X.shape[1], 256), torch.nn.ReLU(), torch.nn.Dropout(0.1),
                                       torch.nn.Linear(256, 128), torch.nn.ReLU(), torch.nn.Dropout(0.1),
                                       torch.nn.Linear(128, out)).to(DEV)
        if self.task == "regression":
            self.ym, self.ys = float(y.mean()), float(y.std() or 1.0)
            yt = torch.tensor((y - self.ym) / self.ys, dtype=torch.float32, device=DEV)[:, None]
            loss_fn = torch.nn.MSELoss()
        elif self.task == "multiclass":
            yt = torch.tensor(y, dtype=torch.long, device=DEV)
            loss_fn = torch.nn.CrossEntropyLoss()
        else:
            yt = torch.tensor(y, dtype=torch.float32, device=DEV)[:, None]
            loss_fn = torch.nn.BCEWithLogitsLoss()
        Xt = torch.tensor(X, dtype=torch.float32, device=DEV)
        opt = torch.optim.AdamW(self.net.parameters(), lr=1e-3, weight_decay=1e-4)
        tr_t, va_t = torch.tensor(tr, device=DEV), torch.tensor(va, device=DEV)
        best, best_state, wait = np.inf, None, 0
        for _ in range(self.epochs):
            self.net.train()
            order = tr_t[torch.randperm(len(tr_t), generator=g).to(DEV)]
            for i in range(0, len(order), self.batch):
                b = order[i:i + self.batch]
                opt.zero_grad()
                loss_fn(self.net(Xt[b]), yt[b]).backward()
                opt.step()
            self.net.eval()
            with torch.no_grad():
                v = float(loss_fn(self.net(Xt[va_t]), yt[va_t]))
            if v < best - 1e-6:
                best, wait = v, 0
                best_state = {k: t.detach().clone() for k, t in self.net.state_dict().items()}
            else:
                wait += 1
                if wait > self.patience:
                    break
        if best_state is not None:
            self.net.load_state_dict(best_state)
        return self

    def scores(self, X):
        self.net.eval()
        with torch.no_grad():
            z = torch.cat([self.net(torch.tensor(X[i:i + 65536], dtype=torch.float32, device=DEV)) for i in range(0, len(X), 65536)])
        if self.task == "regression":
            return z[:, 0].cpu().numpy() * self.ys + self.ym
        if self.task == "multiclass":
            return torch.softmax(z, 1).cpu().numpy()
        return torch.sigmoid(z[:, 0]).cpu().numpy()


class TorchKNN:
    """k nearest neighbours (Euclidean, weights 1/distance) on the GPU, in chunks of queries."""

    def __init__(self, task, k=2, n_neighbors=15):
        self.task, self.k, self.nn = task, k, n_neighbors

    def fit(self, X, y):
        self.X = torch.tensor(X, dtype=torch.float32, device=DEV)
        self.y = torch.tensor(y, dtype=torch.float32 if self.task == "regression" else torch.long, device=DEV)
        return self

    def scores(self, X):
        out = []
        nn = min(self.nn, len(self.X))
        step = int(max(64, min(4096, 3e8 // len(self.X))))       # the distance block stays near 1 GB of GPU memory
        for i in range(0, len(X), step):
            q = torch.tensor(X[i:i + step], dtype=torch.float32, device=DEV)
            d, j = torch.cdist(q, self.X).topk(nn, largest=False)
            w = 1.0 / (d + 1e-6)
            if self.task == "regression":
                out.append(((w * self.y[j]).sum(1) / w.sum(1)).cpu().numpy())
            else:
                kk = self.k
                votes = torch.zeros(len(q), kk, device=DEV).scatter_add_(1, self.y[j], w)
                p = votes / votes.sum(1, keepdim=True)
                out.append((p if self.task == "multiclass" else p[:, 1]).cpu().numpy())
        return np.concatenate(out)


# ------------------------------------------------------------------------------------------------ the panel
class Sk:
    """A scikit-learn or XGBoost model with a scores() method: P(positive), class probabilities, or the prediction."""

    def __init__(self, est, task, decision=False, k=2):
        self.est, self.task, self.decision, self.k = est, task, decision, k

    def fit(self, X, y):
        if self.task == "multiclass":                          # a class can be missing from a fold (group splits, rare
            self.present = np.unique(y)                        # classes): fit on the classes present, renumbered 0..m-1
            y = np.searchsorted(self.present, y)
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            self.est.fit(X, y)
        return self

    def _full(self, p):
        """Class columns back in place for all k classes; a class missing from training gets 0."""
        out = np.zeros((len(p), self.k))
        out[:, self.present] = p
        return out

    def scores(self, X):
        if self.task == "regression":
            return self.est.predict(X)
        if self.decision:                                      # SVM: decision values (softmax over classes if multiclass)
            d = self.est.decision_function(X)
            if self.task == "multiclass":
                if d.ndim == 1:                                # only two classes were present: one decision column
                    d = np.column_stack([-d, d]) / 2
                e = np.exp(d - d.max(1, keepdims=True))
                return self._full(e / e.sum(1, keepdims=True))
            return d
        p = self.est.predict_proba(X)
        return self._full(p) if self.task == "multiclass" else p[:, 1]


class ScaledY:
    """Regression on a standardised target (for SVR, whose epsilon and C assume unit scale)."""

    def __init__(self, est):
        self.est = est

    def fit(self, X, y):
        self.m, self.s = y.mean(), y.std() or 1.0
        self.est.fit(X, (y - self.m) / self.s)
        return self

    def predict(self, X):
        return self.est.predict(X) * self.s + self.m


def make(name, task, n, k=2, seed=0):
    """A fresh, unfitted model. n = number of training rows (picks the SVM form and XGBoost's device)."""
    big = n > 10000
    xdev = DEV if n > 20000 or os.environ.get("CFA_XGB_GPU") == "1" else "cpu"     # the GPU is faster above 20,000 rows (or many classes)
    if task == "regression":
        est = {"ridge": lambda: RidgeCV(alphas=np.logspace(-3, 3, 13)),
               "lasso": lambda: LassoCV(alphas=np.logspace(-4, 1, 30), cv=5, max_iter=5000, n_jobs=-1),
               "spline": lambda: make_pipeline(SplineTransformer(n_knots=5, degree=3), RidgeCV(alphas=np.logspace(-3, 3, 13))),
               "svr": lambda: ScaledY(make_pipeline(Nystroem(n_components=1000, random_state=seed), RidgeCV()) if big else SVR(C=1.0, epsilon=0.1)),
               "tree": lambda: DecisionTreeRegressor(min_samples_leaf=5, random_state=seed),
               "rf": lambda: RandomForestRegressor(500, n_jobs=-1, random_state=seed, max_samples=min(1.0, 200000 / n)),
               "et": lambda: ExtraTreesRegressor(500, n_jobs=-1, random_state=seed),
               "xgb": lambda: XGBRegressor(n_estimators=500, learning_rate=0.05, max_depth=6, subsample=0.8, colsample_bytree=0.8,
                                           tree_method="hist", device=xdev, n_jobs=-1, verbosity=0, random_state=seed)}
    else:
        est = {"lr": lambda: LogisticRegression(C=1.0, max_iter=5000),
               "lda": lambda: LinearDiscriminantAnalysis(solver="lsqr", shrinkage="auto"),
               "nb": lambda: GaussianNB(),
               "svm": lambda: (make_pipeline(Nystroem(n_components=1000, random_state=seed), LogisticRegression(max_iter=3000)) if big
                               else SVC(C=1.0, gamma="scale", cache_size=2000)),
               "tree": lambda: DecisionTreeClassifier(min_samples_leaf=5, random_state=seed),
               "rf": lambda: RandomForestClassifier(500, n_jobs=-1, random_state=seed, max_samples=min(1.0, 200000 / n)),
               "et": lambda: ExtraTreesClassifier(500, n_jobs=-1, random_state=seed),
               "xgb": lambda: XGBClassifier(n_estimators=500, learning_rate=0.05, max_depth=6, subsample=0.8, colsample_bytree=0.8,
                                            tree_method="hist", device=xdev, n_jobs=-1, verbosity=0, random_state=seed)}
    if name == "mlp":
        return TorchMLP(task, k, seed)
    if name == "knn":
        return TorchKNN(task, k)
    return Sk(est[name](), task, decision=(name == "svm" and not big), k=k)


# ------------------------------------------------------------------------------------------------ out-of-fold scoring
def score_all(names, X, y, folds, test_X, task, k=2, cache: Path | None = None, seed=0, log=print):
    """For every model: out-of-fold scores of the training rows (each fold scored by a model fitted on the other folds)
    and test scores from a model fitted on the whole training part. X and test_X are DataFrames (raw); preprocessing is
    fitted inside each fold. Returns (SA, SB, seconds): (n, m) or (n, m, k) arrays."""
    preps = []
    for tr, va in folds:                                       # one preprocessing per fold, shared by all models
        p = Prep().fit(X.iloc[tr])
        preps.append((p.transform(X.iloc[tr]), p.transform(X.iloc[va])))
    p = Prep().fit(X)
    full = (p.transform(X), p.transform(test_X))
    h = hashlib.md5()                                          # the cache belongs to this data, split and seed only
    for a in (np.asarray(y, float), np.array(X.shape), np.array(test_X.shape), np.array([seed]), *[np.asarray(va) for _, va in folds]):
        h.update(np.ascontiguousarray(a).tobytes())
    h.update(",".join(map(str, X.columns)).encode())
    tag = h.hexdigest()[:10]
    SA, SB, secs = [], [], {}
    for name in names:
        f = cache / f"{PANEL_VERSION}_{tag}_{name}.npz" if cache else None
        if f and f.exists():
            z = np.load(f)
            SA.append(z["oof"]), SB.append(z["test"])
            secs[name] = float(z["secs"])
            continue
        t0 = time.time()
        oof = np.zeros((len(X), k)) if task == "multiclass" else np.zeros(len(X))
        for (tr, va), (Xtr, Xva) in zip(folds, preps):
            oof[va] = make(name, task, len(tr), k, seed).fit(Xtr, y[tr]).scores(Xva)
        test = make(name, task, len(X), k, seed).fit(full[0], y).scores(full[1])
        secs[name] = time.time() - t0
        log(f"  {name:7s} {secs[name]:7.1f} s")
        if f:
            f.parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(f, oof=oof, test=test, secs=secs[name])
        SA.append(oof), SB.append(test)
    return np.stack(SA, 1), np.stack(SB, 1), secs


def score_holdout(names, Xtr, ytr, parts, task, k=2, seed=0):
    """Each model fitted once on Xtr and used to score every DataFrame in parts (Xu et al.'s train / validation / test
    protocol). Returns one (n, m) or (n, m, k) array per part."""
    p = Prep().fit(Xtr)
    Xt, P = p.transform(Xtr), [p.transform(x) for x in parts]
    out = [[] for _ in parts]
    for name in names:
        mdl = make(name, task, len(Xt), k, seed).fit(Xt, ytr)
        for i, x in enumerate(P):
            out[i].append(mdl.scores(x))
    return [np.stack(o, 1) for o in out]

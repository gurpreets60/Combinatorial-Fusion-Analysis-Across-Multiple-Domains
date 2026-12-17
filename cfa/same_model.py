"""Same model, very different hyperparameters: does CFA over three versions of one model beat the best version?

In run order, for every saved table (cfa/tables.py) and each of four kinds of model (neural network, XGBoost, nearest
neighbours, SVM):
  1. pool      seven or eight versions of the model with very different hyperparameters (VARIANTS below and in nets.py)
  2. score     every version scores the training part out of fold and the test part once, on the project's own split and
               folds (neural network: also on the ten extra splits of small data sets)
  3. choose    on the training part only: the best version (a tuned model: the benchmark), then three versions to fuse:
                 different   the best one and the two that make the least similar mistakes: lowest mean correlation of their
                             errors, among versions with at least half the best one's skill (Yang et al. 2005: a low to high
                             performance ratio above 0.5)
                 top3        the three best versions, however alike
                 seeds       the best version trained three times from different random starts (a control: what averaging
                             three copies gains without any difference in hyperparameters; neural network only)
  4. fuse      CFA over the three: every pair and the triple x six combination types = 24 combinations, the best on the
               training part
  5. compare   CFA's choice minus the best version on the test part: paired bootstrap per table, the corrected t-test over
               the 11 splits for small tables, and over all tables the Wilcoxon signed-rank test (Demsar 2006)

  .venv/bin/python -I -m cfa.same_model score [nn|xgb|knn|svm ...]   steps 1-2, saved in data/_same_model/ (hours)
  .venv/bin/python -I -m cfa.same_model report                       steps 3-5, writes projects/SAME_MODEL.md"""
from __future__ import annotations

import json
import multiprocessing
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from . import nets, tables
from .core import Outcome
from .models import DEV, Prep, ScaledY, Sk, TorchKNN
from .run import N_EXTRA, SMALL, SMALL_CLASS, folds, split

STORE = tables.ROOT / "data" / "_same_model"
SEEDS = 3
XGB = {"base": dict(n_estimators=500, learning_rate=0.05, max_depth=6, subsample=0.8, colsample_bytree=0.8),
       "stumps": dict(n_estimators=1000, learning_rate=0.1, max_depth=1, subsample=0.8),
       "deep": dict(n_estimators=300, learning_rate=0.03, max_depth=12, subsample=0.5, colsample_bynode=0.3),
       "forest": dict(n_estimators=1, learning_rate=1.0, num_parallel_tree=300, max_depth=12, subsample=0.63, colsample_bynode=0.4, reg_lambda=1e-6),
       "strong_l2": dict(n_estimators=200, learning_rate=0.3, max_depth=4, reg_lambda=100, min_child_weight=20),
       "linear": dict(booster="gblinear", n_estimators=200, learning_rate=0.3, reg_lambda=0.01),
       "few_steps": dict(n_estimators=25, learning_rate=0.5, max_depth=3)}
XGB_TEXT = {"base": "500 trees of depth 6, learning rate 0.05 (the panel's)", "stumps": "1,000 trees with one split each",
            "deep": "300 trees of depth 12, small steps, half the rows", "forest": "one round of 300 parallel trees of depth 12 (a random forest)",
            "strong_l2": "200 trees of depth 4, L2 penalty 100", "linear": "boosted linear model instead of trees",
            "few_steps": "25 trees of depth 3 with large steps"}
KNN = {"base": (15, "l2", "distance"), "one": (1, "l2", "distance"), "five_l1": (5, "l1", "distance"), "fifty": (50, "l2", "uniform"),
       "two_hundred": (200, "l2", "distance"), "cosine": (15, "cosine", "distance"), "pca": (15, "pca", "distance"), "ranks": (15, "ranks", "distance")}
KNN_TEXT = {"base": "15 neighbours, Euclidean, weights 1/distance (the panel's)", "one": "1 neighbour", "five_l1": "5 neighbours, city-block distance",
            "fifty": "50 neighbours, equal weights", "two_hundred": "200 neighbours", "cosine": "15 neighbours by the angle between rows",
            "pca": "15 neighbours on the first five principal components", "ranks": "15 neighbours on the inputs' ranks, city-block distance"}
SVM = {"base": dict(C=1.0), "linear": dict(kernel="linear", C=0.1), "narrow": dict(C=10.0, g=10.0), "broad": dict(C=10.0, g=0.1),
       "soft": dict(C=0.01), "cubic": dict(kernel="poly", degree=3, coef0=1.0, C=1.0), "sigmoid": dict(kernel="sigmoid", C=1.0)}
SVM_TEXT = {"base": "RBF kernel, C 1 (the panel's)", "linear": "linear kernel, C 0.1", "narrow": "RBF kernel ten times narrower, C 10",
            "broad": "RBF kernel ten times wider, C 10", "soft": "RBF kernel, C 0.01", "cubic": "cubic polynomial kernel", "sigmoid": "sigmoid kernel"}
POOL = {"nn": list(nets.VARIANTS), "xgb": list(XGB), "knn": list(KNN), "svm": list(SVM)}
TEXT = {"nn": nets.TEXT, "xgb": XGB_TEXT, "knn": KNN_TEXT, "svm": SVM_TEXT}
NAME = {"nn": "Neural network", "xgb": "XGBoost", "knn": "Nearest neighbours", "svm": "SVM"}


# ------------------------------------------------------------------------------------------------ steps 1-2: scores
def splits_of(t, extra):
    """(seed, training rows, test rows) of the main split, and of the ten extra splits of a small table."""
    y, task = t["y"], t["task"]
    if t["test_index"] is not None:
        te = np.asarray(t["test_index"])
        return [(0, np.setdiff1d(np.arange(len(y)), te), te)]
    small = len(y) <= SMALL or (task != "regression" and np.bincount(y).min() <= SMALL_CLASS)
    return [(s, *split(y, task, t["groups"], seed=s)) for s in range(1 + (N_EXTRA if small and extra else 0))]


def jobs_of(t, tr, te, seed):
    """The six fits of one split: five folds (each scores the fold left out) and the refit (scores the test part)."""
    X, y, task = t["X"], t["y"], t["task"]
    gA = None if t["groups"] is None else np.asarray(t["groups"])[tr]
    XA, XB = X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True)
    F = folds(y[tr], task, gA, seed=seed)
    jobs = []
    for a, b in F:
        p = Prep().fit(XA.iloc[a])
        jobs.append((p.transform(XA.iloc[a]), y[tr][a], [p.transform(XA.iloc[b])]))
    p = Prep().fit(XA)
    return jobs + [(p.transform(XA), y[tr], [p.transform(XB)])], F


def collect(res, F, n, task, k):
    oof = np.zeros((n, k)) if task == "multiclass" else np.zeros(n)
    for (_, b), r in zip(F, res):
        oof[b] = r[0]
    return oof, res[5][0]


class KNNv(TorchKNN):
    """Nearest neighbours with another distance, number of neighbours or weighting."""

    def __init__(self, task, k, conf):
        super().__init__(task, k, conf[0])
        self.dist, self.weights = conf[1:]

    def fit(self, X, y):
        if self.dist == "pca":
            self.mu = X.mean(0)
            self.V = np.linalg.svd((X - self.mu)[np.random.default_rng(0).permutation(len(X))[:20000]], full_matrices=False)[2][:5].T
        if self.dist == "ranks":
            self.ref = np.sort(X, 0)
        super().fit(self.change(X), y)
        return self

    def change(self, X):
        if self.dist == "pca":
            return ((X - self.mu) @ self.V).astype(np.float32)
        if self.dist == "ranks":
            return np.column_stack([(np.searchsorted(self.ref[:, j], X[:, j], "left") + np.searchsorted(self.ref[:, j], X[:, j], "right"))
                                    / (2 * len(self.ref)) for j in range(X.shape[1])]).astype(np.float32)
        if self.dist == "cosine":
            return (X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-9)).astype(np.float32)
        return X

    def scores(self, X):
        import torch
        out, X, nn = [], self.change(X), min(self.nn, len(self.X))
        step = int(max(16, min(4096, 3e8 // len(self.X))))
        for i in range(0, len(X), step):
            q = torch.tensor(X[i:i + step], dtype=torch.float32, device=DEV)
            d, j = torch.cdist(q, self.X, p=1.0 if self.dist in ("l1", "ranks") else 2.0).topk(nn, largest=False)
            w = torch.ones_like(d) if self.weights == "uniform" else 1.0 / (d + 1e-6)
            if self.task == "regression":
                out.append(((w * self.y[j]).sum(1) / w.sum(1)).cpu().numpy())
            else:
                v = torch.zeros(len(q), self.k, device=DEV).scatter_add_(1, self.y[j], w)
                p = v / v.sum(1, keepdim=True)
                out.append((p if self.task == "multiclass" else p[:, 1]).cpu().numpy())
        return np.concatenate(out)


def make(fam, v, task, n, d, k, threads=-1):
    if fam == "knn":
        return KNNv(task, k, KNN[v])
    if fam == "xgb":
        from xgboost import XGBClassifier, XGBRegressor
        c = dict(XGB[v])
        gpu = n > 20000 and c.get("booster") != "gblinear"
        if n > 50000 and v == "forest":
            c["subsample"] = 0.3
        kw = dict(c, n_jobs=threads, verbosity=0, random_state=0, **({} if c.get("booster") == "gblinear" else
                                                                      dict(tree_method="hist", device=DEV if gpu else "cpu")))
        return Sk((XGBRegressor if task == "regression" else XGBClassifier)(**kw), task, k=k)
    from sklearn.kernel_approximation import Nystroem
    from sklearn.linear_model import LogisticRegression, RidgeCV
    from sklearn.pipeline import make_pipeline
    from sklearn.svm import SVC, SVR
    c = dict(SVM[v])
    g, kernel, C = c.pop("g", 1.0) / d, c.pop("kernel", "rbf"), c.pop("C")     # inputs are standardised, so 1/d is sklearn's "scale"
    if n > 10000:                                                # as in models.make: a kernel approximation on big tables
        if kernel == "linear":
            est = RidgeCV(alphas=np.logspace(-3, 3, 13)) if task == "regression" else LogisticRegression(C=C, max_iter=3000)
        else:
            ny = Nystroem(kernel=kernel, gamma=g, n_components=1000, random_state=0, **c)
            est = make_pipeline(ny, RidgeCV(alphas=[1.0 / C]) if task == "regression" else LogisticRegression(C=C, max_iter=3000))
        return Sk(ScaledY(est) if task == "regression" else est, task, k=k)
    if task == "regression":
        return Sk(ScaledY(SVR(kernel=kernel, C=C, gamma=g, epsilon=0.1, cache_size=1000, max_iter=2_000_000, **c)), task, k=k)
    return Sk(SVC(kernel=kernel, C=C, gamma=g, cache_size=1000, max_iter=2_000_000, **c), task, decision=True, k=k)


def one_fit(a):
    fam, v, task, k, (X, y, parts), threads = a
    m = make(fam, v, task, len(X), X.shape[1], k, threads).fit(X, y)
    return [m.scores(x) if len(x) else np.zeros(0) for x in parts]


def score(fam, only=()):
    STORE.mkdir(parents=True, exist_ok=True)
    todo = sorted(tables.load_all().items(), key=lambda kv: kv[1].stat().st_size)
    # fresh worker processes: a forked copy of a process that has touched CUDA cannot start CUDA again, and XGBoost asks for it
    pool = ProcessPoolExecutor(12, mp_context=multiprocessing.get_context("spawn")) if fam in ("xgb", "svm") else None
    for name, path in todo:
        f = STORE / f"{name}__{fam}.npz"
        if f.exists() or (only and not any(o in name for o in only)):
            continue
        t0, t = time.time(), tables.read(path)
        y, task = t["y"], t["task"]
        k = int(y.max()) + 1 if task != "regression" else 2
        S = splits_of(t, extra=fam == "nn")
        prepared = [jobs_of(t, tr, te, s) for s, tr, te in S]
        jobs = [j for js, _ in prepared for j in js]
        out, secs = {}, {}
        small = max(len(j[0]) for j in jobs) <= 20000

        def run(v, r):
            t1 = time.time()
            if fam == "nn":
                out[v, r] = nets.fit_predict(jobs, task, k, nets.VARIANTS[v], seed=100 * r)
            elif fam == "knn" or not small:                       # the GPU, or every core, on one fit at a time
                out[v, r] = [one_fit((fam, v, task, k, j, -1)) for j in jobs]
            else:                                                 # small tables: one core per fit, twelve fits at once
                out[v, r] = list(pool.map(one_fit, [(fam, v, task, k, j, 1) for j in jobs]))
            secs[f"{v}#{r}"] = round(time.time() - t1, 1)

        def scores(v, r, i):
            (_, tr, _), (_, F) = S[i], prepared[i]
            return collect(out[v, r][6 * i:6 * i + 6], F, len(tr), task, k)
        for v in POOL[fam]:
            run(v, 0)
        if fam == "nn":                                           # the control: the best version of any split, two more random starts
            best = set()
            for i, (_, tr, te) in enumerate(S):
                o = Outcome(task, t["metric"], y[tr], y[te], k)
                val = [o.sign * o.run(*scores(v, 0, i))[0] for v in POOL[fam]]
                best.add(POOL[fam][int(np.argmax(val))])
            for v in sorted(best):
                for r in range(1, SEEDS):
                    run(v, r)
        save = {}
        for i, (s, _, _) in enumerate(S):
            c = [scores(v, r, i) for v, r in out]
            save[f"A{s}"], save[f"B{s}"] = np.stack([x[0] for x in c], 1).astype(np.float32), np.stack([x[1] for x in c], 1).astype(np.float32)
        np.savez_compressed(f, names=np.array([f"{v}#{r}" for v, r in out]), secs=json.dumps(secs), **save)
        print(f"{time.strftime('%H:%M:%S')} {fam} {name[:70]:70s} {len(y):7,d} rows, {len(S):2d} split(s): {time.time() - t0:6.1f} s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "score":
        fams = [a for a in sys.argv[2:] if a in POOL]
        for fam in fams or list(POOL):
            score(fam, [a for a in sys.argv[2:] if a not in POOL])
    else:
        from .same_model_report import main
        main()

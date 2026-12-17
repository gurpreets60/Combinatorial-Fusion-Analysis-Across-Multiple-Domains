"""A paper's own set-up, to reproduce its number before CFA is tried: one of our models, the paper's way of splitting
(repeated random hold-out, or k-fold cross-validation), class labels at the usual cut (probability 0.5; an SVM's 0).
Returns the mean (and sd) of each measure over the repetitions or folds."""
from __future__ import annotations

import numpy as np
from sklearn.model_selection import KFold, StratifiedKFold, train_test_split

from . import metrics as M
from .models import Prep, make


def _measures(task, y, s, thr, measures, k):
    w = M.ones(len(y))
    out = {}
    for m in measures:
        if task == "regression":
            o = s
        elif task == "multiclass":
            o = s if m == "auc" else s.argmax(1)
        else:
            o = s if m in M.SCORE_METRICS else (s >= thr).astype(int)
        out[m] = float(M.measure(m, y, o, w, k)[0])
    return out


def _fit_score(name, task, Xtr, ytr, Xte, k, seed):
    """Test scores and the usual cut for labels: 0 for an SVM's decision values, 0.5 for probabilities (every other
    model, and the SVM on big data, which gives probabilities)."""
    p = Prep().fit(Xtr)
    model = make(name, task, len(Xtr), k, seed)
    s = model.fit(p.transform(Xtr), ytr).scores(p.transform(Xte))
    return s, (0.0 if getattr(model, "decision", False) else 0.5)


def summary(runs):
    return {m: {"mean": float(np.mean([r[m] for r in runs])), "sd": float(np.std([r[m] for r in runs], ddof=1)) if len(runs) > 1 else 0.0}
            for m in runs[0]}


def holdout(X, y, task, name, measures, n=100, test_size=0.2, stratify=False):
    """n random hold-out splits (seeds 0..n-1), as in papers that average 100 executions."""
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    runs = []
    for s in range(n):
        tr, te = train_test_split(np.arange(len(y)), test_size=test_size, random_state=s, stratify=y if stratify else None)
        sc, thr = _fit_score(name, task, X.iloc[tr], y[tr], X.iloc[te], k, s)
        runs.append(_measures(task, y[te], sc, thr, measures, k))
    return summary(runs)


def _cv(X, y, task, name, measures, folds, seed, stratify):
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    cv = StratifiedKFold(folds, shuffle=True, random_state=seed) if stratify and task != "regression" else KFold(folds, shuffle=True, random_state=seed)
    return [_measures(task, y[te], *_fit_score(name, task, X.iloc[tr], y[tr], X.iloc[te], k, seed), measures, k)
            for tr, te in cv.split(np.arange(len(y)), y)]


def kfold(X, y, task, name, measures, folds=10, seed=0, stratify=True):
    """k-fold cross-validation: the mean of the folds."""
    return summary(_cv(X, y, task, name, measures, folds, seed, stratify))


def nx2(X, y, task, name, measures, n=10, stratify=True):
    """N x 2-fold cross-validation (Dietterich 1998): two-fold cross-validation repeated with seeds 0..n-1; the mean of
    all 2n folds."""
    return summary([r for s in range(n) for r in _cv(X, y, task, name, measures, 2, s, stratify)])


def ordered(X, y, task, name, measures, test_size=0.2, seed=0):
    """Time order kept: train on the first rows, test on the last test_size of them (as papers that test on the most
    recent data). One run, so no sd."""
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    cut = int(round(len(y) * (1 - test_size)))
    sc, thr = _fit_score(name, task, X.iloc[:cut], y[:cut], X.iloc[cut:], k, seed)
    return summary([_measures(task, y[cut:], sc, thr, measures, k)])


def official(X, y, task, name, measures, test_index, seed=0):
    """The data set's own split: fit on every other row, score the official test rows once. One run, so no sd."""
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    te = np.zeros(len(y), bool)
    te[np.asarray(test_index)] = True
    sc, thr = _fit_score(name, task, X[~te], y[~te], X[te], k, seed)
    return summary([_measures(task, y[te], sc, thr, measures, k)])


def rolling(X, y, task, name, measures, test_size=0.2, window=20000, step=500, seed=0):
    """Rolling windows in time order (Moro et al. 2014): fit on the `window` contacts before each block of `step`
    contacts, score that block, slide on; the measure is taken over all scored rows (the last test_size of the file)."""
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    start = int(round(len(y) * (1 - test_size)))
    scores, thrs = [], set()
    for a in range(start, len(y), step):
        b = min(a + step, len(y))
        sc, thr = _fit_score(name, task, X.iloc[max(0, a - window):a], y[max(0, a - window):a], X.iloc[a:b], k, seed)
        scores.append(sc)
        thrs.add(thr)
    assert len(thrs) == 1, "windows of different sizes gave scores of different kinds"
    return summary([_measures(task, y[start:], np.concatenate(scores), thrs.pop(), measures, k)])


def fmt(res, measures=None):
    """'MCC 0.384 (sd 0.09), AUC 0.800 (sd 0.05)' for the published table."""
    return ", ".join(f"{M.NAMES[m]} {v['mean']:.4f} (sd {v['sd']:.4f})" for m, v in res.items() if not measures or m in measures)

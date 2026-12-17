"""Performance measures, written once for the point value and for paired bootstrap resamples.

Every function takes weights w of shape (c, n): row r says how many times each test item is drawn in resample r (all ones for
the point value). So one call scores many resamples at once, in vectorised numpy, and the resamples are the same for every
series compared (a paired bootstrap).
"""
from __future__ import annotations

import numpy as np

HIGHER = {"auc": True, "ap": True, "accuracy": True, "balanced_accuracy": True, "f1": True, "mcc": True, "gmean": True,
          "macro_f1": True, "weighted_f1": True, "r2": True, "pearson": True, "rmse": False, "mae": False, "mape": False, "logloss": False, "brier": False,
          "aps_cost": False, "within05": True, "within10": True, "gar4": True, "rps": False,
          "q_auc": True, "q_spearman": True, "q_ndcg10": True, "q_ap": True, "q_top1": True, "q_nse": True, "q_pearson": True, "q_owa": False, "q_eer": False}   # q_: one value per group, averaged
LABEL_METRICS = {"accuracy", "balanced_accuracy", "f1", "mcc", "gmean", "macro_f1", "weighted_f1", "aps_cost"}   # need a predicted class
SCORE_METRICS = {"auc", "ap", "gar4"}                                               # use the ranking itself
PROB_METRICS = {"logloss", "brier", "rps"}                                          # need a probability
NAMES = {"auc": "AUC", "ap": "average precision", "accuracy": "accuracy", "balanced_accuracy": "balanced accuracy", "f1": "F1",
         "mcc": "MCC", "gmean": "G-mean", "macro_f1": "macro F1", "weighted_f1": "weighted F1 (each class by its share)", "r2": "R2", "pearson": "Pearson correlation", "rmse": "RMSE", "mae": "MAE", "mape": "MAPE",
         "logloss": "log loss", "brier": "Brier score",
         "aps_cost": "cost per truck (10 a false alarm, 500 a missed failure; IDA 2016 challenge)",
         "within05": "share within 0.5 points", "within10": "share within 1 point",
         "gar4": "genuine accept rate at a false accept rate of 0.01%", "rps": "ranked probability score",
         "q_auc": "mean AUC per group", "q_spearman": "mean Spearman correlation per group", "q_ndcg10": "mean NDCG@10 per group",
         "q_ap": "mean average precision per group", "q_top1": "mean target of the item scored highest in each group",
         "q_eer": "mean equal-error rate per group",
         "q_nse": "mean Nash-Sutcliffe efficiency per group", "q_pearson": "mean Pearson correlation per group",
         "q_owa": "OWA (M4: sMAPE and MASE relative to Naive 2), every series counting the same"}


def ones(n):
    return np.ones((1, n))


def auc(y, s, w):
    """ROC AUC (Mann-Whitney; equal scores count one half) for each row of w."""
    o = np.argsort(s, kind="mergesort")
    s, y, w = s[o], y[o].astype(float), w[:, o]
    start = np.r_[0, np.flatnonzero(np.diff(s)) + 1]           # first index of each run of equal scores
    gp, gn = np.add.reduceat(w * y, start, axis=1), np.add.reduceat(w * (1 - y), start, axis=1)
    below = np.cumsum(gn, axis=1) - gn                           # negatives scored strictly lower
    return ((gp * below).sum(1) + 0.5 * (gp * gn).sum(1)) / (gp.sum(1) * gn.sum(1))


def ap(y, s, w):
    """Average precision as scikit-learn computes it: the precision at each distinct score, weighted by the recall gained there."""
    o = np.argsort(-s, kind="mergesort")
    s, y, w = s[o], y[o].astype(float), w[:, o]
    last = np.r_[np.flatnonzero(np.diff(s)), len(s) - 1]       # last item of each run of equal scores
    tp, fp = np.cumsum(w * y, 1)[:, last], np.cumsum(w * (1 - y), 1)[:, last]
    gain = np.diff(np.c_[np.zeros(len(w)), tp], axis=1) / tp[:, -1:]
    return (tp / np.maximum(tp + fp, 1e-12) * gain).sum(1)


def gar(y, s, w, far=1e-4):
    """Genuine accept rate at a false accept rate of at most `far` (biometrics: the share of true matches that pass a cut
    which lets at most that share of the false matches through). Only the top of the list matters, so only that is summed."""
    o = np.argsort(-s, kind="mergesort")
    y = y.astype(float)
    P, N = w @ y, w @ (1 - y)                                    # weighted true and false matches, per resample
    top = int(np.searchsorted(np.cumsum(1 - y[o]), max(50.0, 10 * far * (1 - y).sum()))) + 1
    while True:
        t = o[:top]
        last = np.flatnonzero(np.diff(s[t])) if top < len(o) else np.r_[np.flatnonzero(np.diff(s[t])), len(t) - 1]
        wt = w[:, t]
        tp, fp = np.cumsum(wt * y[t], 1)[:, last], np.cumsum(wt * (1 - y[t]), 1)[:, last]
        if top >= len(o) or (len(last) and (fp[:, -1] > far * N).all()):
            break
        top = min(4 * top, len(o))
    i = (fp <= far * N[:, None] + 1e-9).sum(1)                  # cuts that pass few enough false matches (fp only grows)
    return np.where(i > 0, tp[np.arange(len(w)), np.maximum(i - 1, 0)], 0.0) / P


def confusion(y, p, k, w):
    """Weighted confusion counts, shape (c, k, k): [true class, predicted class]."""
    idx = y.astype(np.int64) * k + p.astype(np.int64)
    return np.stack([np.bincount(idx, weights=r, minlength=k * k) for r in w]).reshape(len(w), k, k)


def from_confusion(C, metric):
    tp = np.diagonal(C, axis1=1, axis2=2)
    true, pred, tot = C.sum(2), C.sum(1), C.sum((1, 2))
    if metric == "accuracy":
        return tp.sum(1) / tot
    recall = tp / np.maximum(true, 1e-12)
    if metric == "balanced_accuracy":
        return recall.mean(1)
    f1 = 2 * tp / np.maximum(true + pred, 1e-12)
    if metric == "macro_f1":
        return f1.mean(1)
    if metric == "weighted_f1":                                  # the Opportunity challenge's F_w: classes weighted by their share
        return (f1 * true).sum(1) / tot
    if metric == "f1":                                           # binary: the positive class (1)
        return f1[:, 1]
    if metric == "gmean":
        return np.sqrt(recall[:, 0] * recall[:, 1])
    if metric == "mcc":                                          # Gorodkin's multiclass form (binary MCC when k = 2)
        cov = tot * tp.sum(1) - (true * pred).sum(1)
        den = np.sqrt((tot ** 2 - (pred ** 2).sum(1)) * (tot ** 2 - (true ** 2).sum(1)))
        return np.where(den > 0, cov / np.maximum(den, 1e-12), 0.0)
    if metric == "aps_cost":                                     # binary; per item, so training and test compare
        return (10 * C[:, 0, 1] + 500 * C[:, 1, 0]) / tot
    raise ValueError(metric)


def measure(metric, y, out, w, k=2):
    """The value of `metric` for outputs `out` (scores, classes, probabilities or predictions) against `y`, per row of w."""
    if metric.startswith("q_"):                                  # out: one value per group (grouped.py)
        return w @ out / w.sum(1)
    if metric == "auc":
        if out.ndim == 2:                                        # multiclass: macro one-vs-rest
            return np.mean([auc((y == j).astype(float), out[:, j], w) for j in range(out.shape[1])], axis=0)
        return auc(y, out, w)
    if metric == "ap":
        return ap(y, out, w)
    if metric == "gar4":
        return gar(y, out, w)
    if metric in LABEL_METRICS:
        return from_confusion(confusion(y, out, k, w), metric)
    sw = w.sum(1)
    if out.ndim == 2:                                            # multiclass probabilities
        if metric == "rps":                                      # classes in order (home win, draw, away win)
            e = (np.cumsum(out, 1) - np.cumsum(np.eye(out.shape[1])[y], 1))[:, :-1]
            return w @ (e ** 2).mean(1) / sw
        if metric == "logloss":
            return -(w @ np.log(np.maximum(out[np.arange(len(y)), y], 1e-12))) / sw
        return w @ ((out - np.eye(out.shape[1])[y]) ** 2).sum(1) / sw     # Brier score over the classes
    if metric == "logloss":
        p = np.clip(out, 1e-12, 1 - 1e-12)
        return -(w * (y * np.log(p) + (1 - y) * np.log(1 - p))).sum(1) / sw
    if metric == "brier":
        return (w * (out - y) ** 2).sum(1) / sw
    e = out - y
    if metric == "rmse":
        return np.sqrt((w * e ** 2).sum(1) / sw)
    if metric == "mae":
        return (w * np.abs(e)).sum(1) / sw
    if metric in ("within05", "within10"):                      # Cortez et al. (2009): accuracy within a tolerance
        return (w * (np.abs(e) <= (0.5 if metric == "within05" else 1.0))).sum(1) / sw
    if metric == "mape":
        return 100 * (w * np.abs(e / y)).sum(1) / sw
    if metric == "r2":
        ybar = (w * y).sum(1, keepdims=True) / sw[:, None]
        return 1 - (w * e ** 2).sum(1) / (w * (y - ybar) ** 2).sum(1)
    if metric == "pearson":                                     # CASF's scoring power; a constant prediction gives 0
        dy = y - (w * y).sum(1, keepdims=True) / sw[:, None]
        do = out - (w * out).sum(1, keepdims=True) / sw[:, None]
        return (w * dy * do).sum(1) / np.sqrt(np.maximum((w * dy ** 2).sum(1) * (w * do ** 2).sum(1), 1e-300))
    raise ValueError(metric)


def best_threshold(y, s, metric):
    """The cut on score s that gives the best value of a binary label metric on these items (the training part; the
    highest, or the lowest for a cost): every distinct score is tried at once with cumulative sums. Returns (threshold,
    value); items scored >= threshold are called positive."""
    o = np.argsort(-s, kind="mergesort")
    s, y = s[o], y[o].astype(float)
    last = np.r_[np.flatnonzero(np.diff(s)), len(s) - 1]       # cut after the last item of each run of equal scores
    tp = np.cumsum(y)[last]
    fp = np.cumsum(1 - y)[last]
    P, N = y.sum(), len(y) - y.sum()
    fn, tn = P - tp, N - fp
    tp, fp, fn, tn = (np.r_[0.0, a] for a in (tp, fp, fn, tn))  # also "call nothing positive"
    tn[0], fn[0] = N, P
    C = np.stack([np.stack([tn, fp], 1), np.stack([fn, tp], 1)], 1)   # (cuts, true, pred)
    v = from_confusion(C, metric)
    i = int(np.argmax(v if HIGHER[metric] else -v))             # cut i: the first i runs are called positive
    thr = np.inf if i == 0 else -np.inf if i == len(last) else (s[last[i - 1]] + s[last[i - 1] + 1]) / 2
    return float(thr), float(v[i])


def pval(p):
    """'p < 0.001' or 'p = 0.012': three decimals, never 'p = 0.000'."""
    return "p < 0.001" if p < 0.001 else f"p = {p:.3f}"

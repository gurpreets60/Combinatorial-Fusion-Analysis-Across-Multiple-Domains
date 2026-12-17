"""Combinatorial Fusion Analysis: scales and ranks, rank-score characteristic (RSC) functions, cognitive diversity (CD),
Xu et al.'s diversity-aware selection, the six combination types, and the search over every group of the selected models.

The recipe is the thesis's (~/MastersThesis-AgePrediction/analysis/67_single_split.py), written for any task:
  A = the part where every choice is made (the training part, scored out of fold); B = the test part, used once.

Scores per task
  binary      one score per item and model (the probability of the positive class, or an SVM's decision value)
  regression  the prediction itself
  multiclass  a score per class; the rank of a class is its place within the item (Borda, as in the lab's earlier code,
              ~/quantumstd1/cfa.py), and the RSC function is built from each item's top score
"""
from __future__ import annotations

import itertools

import numpy as np

from . import metrics as M

TYPES = ["ASC", "ARC", "WSCDS", "WRCDS", "WSCP", "WRCP"]
RANK = {"ARC", "WRCDS", "WRCP"}
WEIGHTING = [("Average", "ASC", "ARC"), ("Diversity strength", "WSCDS", "WRCDS"), ("Performance", "WSCP", "WRCP")]


class Scales:
    """Each model's min-max scale and rank reference, fixed on A and applied to B; the RSC functions and the CD of every
    pair, on A."""

    def __init__(self, SA, SB):
        self.multi = SA.ndim == 3
        if self.multi:                                           # (n, m, k): one min and max per model over all classes
            lo, hi = SA.min((0, 2))[None, :, None], SA.max((0, 2))[None, :, None]
        else:                                                    # (n, m)
            lo, hi = SA.min(0), SA.max(0)
        rng = np.where(hi > lo, hi - lo, 1.0)
        self.score = {"A": (SA - lo) / rng, "B": (SB - lo) / rng}
        if self.multi:
            k = SA.shape[2]
            borda = lambda S: (k - 1 - np.argsort(np.argsort(-S, axis=2, kind="stable"), axis=2)) / (k - 1)
            self.rank = {"A": borda(SA), "B": borda(SB)}        # 1 = the item's top class, 0 = its last
            conf = SA.max(2)                                      # each item's top score (quantumstd1: confidence)
            c0, c1 = conf.min(0), conf.max(0)
            f = (conf - c0) / np.where(c1 > c0, c1 - c0, 1.0)
        else:
            ref = np.sort(SA, axis=0)
            pct = lambda S: np.column_stack([np.searchsorted(ref[:, j], S[:, j], side="right") for j in range(S.shape[1])]) / len(ref)
            self.rank = {"A": pct(SA), "B": pct(SB)}            # share of A at or below: highest score, highest rank
            f = self.score["A"]
        self.rsc = -np.sort(-f, axis=0)                           # scaled scores from high to low, against rank
        g = self.rsc.T @ self.rsc / len(self.rsc)                 # CD^2 = mean(fi^2) + mean(fj^2) - 2 mean(fi fj)
        d = np.diag(g)
        self.cd = np.sqrt(np.maximum(d[:, None] + d[None, :] - 2 * g, 0.0))

    def fused(self, cols, method, part, ds=None, perf=None):
        cols = list(cols)
        if method in ("ASC", "ARC"):
            w = np.ones(len(cols))
        else:                                                     # rank types use 1 / weight, as in the thesis (InFusionLayer)
            v = (ds if method in ("WSCDS", "WRCDS") else perf)[cols]
            w = 1.0 / v if method in RANK else v
        X = (self.rank if method in RANK else self.score)[part]
        return np.tensordot(X[:, cols], w / w.sum(), axes=([1], [0]))


class Outcome:
    """The last step of every candidate, fitted on A and applied unchanged to B: what turns a fused score into the output
    the measure needs.
      binary, auc / ap         the fused score itself
      binary, label measures   a cut chosen on A to maximise the measure
      binary, logloss / brier  a one-variable logistic regression fitted on A
      multiclass               the class with the highest fused score (or the scores, for macro AUC); for log loss and the ranked
                               probability score, probabilities: each item's fused scores as shares, with one exponent and
                               one factor per class fitted on A (softmax_fit)
      regression               a least-squares line from the fused score to the target's units, fitted on A"""

    def __init__(self, task, metric, yA, yB, k=2):
        self.task, self.metric, self.yA, self.yB, self.k = task, metric, yA, yB, k
        self.sign = 1.0 if M.HIGHER[metric] else -1.0             # sign * value: higher is better
        self.wA, self.wB = M.ones(len(yA)), M.ones(len(yB))

    def outputs(self, zA, zB):
        t, m = self.task, self.metric
        if t == "regression":
            xm, ym = zA.mean(), self.yA.mean()
            b = ((zA - xm) * (self.yA - ym)).sum() / max(((zA - xm) ** 2).sum(), 1e-12)
            return ym + b * (zA - xm), ym + b * (zB - xm)
        if t == "multiclass" and m in M.PROB_METRICS:
            L = lambda z: np.log(np.clip(z / np.maximum(z.sum(1, keepdims=True), 1e-12), 1e-3, None))
            a, b = softmax_fit(L(zA), self.yA)
            return softmax(a * L(zA) + b), softmax(a * L(zB) + b)
        if t == "multiclass":
            return (zA, zB) if m == "auc" else (zA.argmax(1), zB.argmax(1))
        if m in M.SCORE_METRICS:
            return zA, zB
        if m in M.LABEL_METRICS:
            thr, _ = M.best_threshold(self.yA, zA, m)
            return (zA >= thr).astype(int), (zB >= thr).astype(int)
        a, b = logistic_1d(zA, self.yA)                            # probability measures
        sig = lambda z: 1 / (1 + np.exp(-(a + b * z)))
        return sig(zA), sig(zB)

    def run(self, zA, zB):
        """(value on A, value on B, output on B)."""
        oA, oB = self.outputs(zA, zB)
        return (float(M.measure(self.metric, self.yA, oA, self.wA, self.k)[0]),
                float(M.measure(self.metric, self.yB, oB, self.wB, self.k)[0]), oB)


def logistic_1d(z, y, iters=50):
    """Newton's method for P(y=1) = 1 / (1 + exp(-(a + b z)))."""
    X = np.column_stack([np.ones_like(z), z])
    beta = np.zeros(2)
    for _ in range(iters):
        p = 1 / (1 + np.exp(-X @ beta))
        H = X.T @ (X * (p * (1 - p))[:, None]) + 1e-9 * np.eye(2)
        step = np.linalg.solve(H, X.T @ (y - p))
        beta += step
        if np.abs(step).max() < 1e-10:
            break
    return beta


def softmax(u):
    e = np.exp(u - u.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True)


def softmax_fit(L, y, iters=30):
    """Newton's method for P(class c) = softmax(a L_c + b_c), with b_0 = 0: one exponent a for all classes and one constant
    per class. L: (n, k) log shares."""
    n, k = L.shape
    Y = np.eye(k)[y]
    share = np.maximum(Y.mean(0), 1e-9)
    a, b = 0.0, np.log(share / share[0])                          # start: the class shares, whatever the scores say
    loss = lambda a, b: -np.log(np.maximum(softmax(a * L + b)[np.arange(n), y], 1e-300)).mean()
    now = loss(a, b)
    for _ in range(iters):
        P = softmax(a * L + b)
        E, m = P - Y, (P * L).sum(1, keepdims=True)
        g = np.r_[(E * L).sum(), E.sum(0)[1:]] / n
        H = np.empty((k, k))                                     # parameters: a, b_1 .. b_(k-1)
        H[0, 0] = (P * (L - m) ** 2).sum()
        H[0, 1:] = H[1:, 0] = (P * (L - m)).sum(0)[1:]
        H[1:, 1:] = (np.diag(P.sum(0)) - P.T @ P)[1:, 1:]
        step = np.linalg.solve(H / n + 1e-9 * np.eye(k), g)
        for _ in range(30):                                      # halve the step until the loss does not rise
            a1, b1 = a - step[0], b - np.r_[0.0, step[1:]]
            new = loss(a1, b1)
            if new <= now:
                break
            step = step / 2
        else:
            break
        a, b, now = a1, b1, new
        if np.abs(step).max() < 1e-9:
            break
    return a, b


def knee(y):
    """Kneedle on a falling curve (pairs sorted by CD, high to low): both axes scaled to the unit square, the point
    farthest below the straight line joining the ends. Returns the 0-based index of the knee."""
    x = np.linspace(0.0, 1.0, len(y))
    return int(np.argmax((1.0 - x) - (y - y.min()) / max(np.ptp(y), 1e-12)))


def xu_select(cd, perf, eligible, n: int | None = 6) -> dict:
    """Diversity-aware model selection (Xu et al. 2026): leave out models no better than chance; sort the CD of every pair
    of the rest from high to low; find the knee; every model in a pair at or above the knee is a candidate; then the n best
    performers among the candidates (more than n), or the candidates and the best of the rest (fewer). perf: higher = better."""
    idx = [int(i) for i in np.where(eligible)[0]]
    pairs = sorted(((float(cd[i, j]), i, j) for a, i in enumerate(idx) for j in idx[a + 1:]), key=lambda p: -p[0])
    y = np.array([p[0] for p in pairs])
    kn = knee(y) if len(y) > 2 else len(y) - 1
    cand = list(dict.fromkeys(v for p in pairs[:kn + 1] for v in p[1:]))
    order = lambda v: -perf[v]
    if n is None:                                                 # knee only (the five-model phase): no performance cut
        six, how = cand, "the candidates (knee only, no performance cut)"
    elif len(cand) > n:
        six, how = sorted(cand, key=order)[:n], "the best performers of the candidates"
    elif len(cand) < n:
        six, how = cand + sorted((v for v in idx if v not in cand), key=order)[:n - len(cand)], "the candidates and the best of the rest"
    else:
        six, how = cand, "the candidates"
    return {"six": sorted(six), "candidates": sorted(cand), "knee_rank": kn + 1, "n_pairs": len(pairs),
            "pairs": [[i, j] for _, i, j in pairs], "curve": y.tolist(), "how": how, "eligible": idx}


def chance_level(out, task, metric, yA, k):
    """The measure for a scorer with no skill, on A and on B: the training class shares (classification) or the training
    mean (regression; the median for MAE, as in the thesis)."""
    if task == "regression" and metric == "mae":
        med = np.median(yA)
        return float(np.abs(yA - med).mean()), float(np.abs(out.yB - med).mean())
    nA, nB = len(yA), len(out.yB)
    if task == "multiclass":
        p = np.bincount(yA, minlength=k) / nA
        r = out.run(np.tile(p, (nA, 1)), np.tile(p, (nB, 1)))
    else:
        r = out.run(np.full(nA, yA.mean()), np.full(nB, yA.mean()))
    return r[0], r[1]


def search(SA, SB, yA, yB, task, metric, names, n=6, k=2, sc=None, out=None) -> dict:
    """Everything CFA chooses on A, and every candidate scored once on B (the thesis's search, for any task). sc, out: other
    scales and another last step (grouped.py: items in groups)."""
    m = len(names)
    sc = sc or Scales(SA, SB)
    out = out or Outcome(task, metric, yA, yB, k)
    better = lambda a, b: out.sign * a > out.sign * b
    cands = {}

    def run(cols, method, ds=None, perf=None):
        cands[(tuple(cols), method)] = out.run(sc.fused(cols, method, "A", ds, perf), sc.fused(cols, method, "B", ds, perf))
    for j in range(m):                                            # each model alone, in score and in rank form
        run([j], "ASC"), run([j], "ARC")
    value = np.array([cands[((j,), "ASC")][0] for j in range(m)])
    chance, chance_test = out.chance() if hasattr(out, "chance") else chance_level(out, task, metric, yA, k)
    eligible = np.array([better(v, chance) for v in value])
    perf = value if M.HIGHER[metric] else 1.0 / np.maximum(value, 1e-12)   # higher = better (the thesis: 1 / error)
    perf = np.maximum(perf, 1e-6)
    sel = xu_select(sc.cd, perf, eligible, n)
    six = sel["six"]
    ds = np.full(m, np.nan)
    for j in six:
        ds[j] = np.mean([sc.cd[j, q] for q in six if q != j]) if len(six) > 1 else 1.0
    groups = [g for size in range(2, len(six) + 1) for g in itertools.combinations(six, size)]
    for g in groups:
        for meth in TYPES:
            run(g, meth, ds, perf)
    letter = {j: "ABCDEF"[i] for i, j in enumerate(six)}

    def first_best(keys):                                         # by the value on A; the first wins a tie
        best = None
        for key in keys:
            if best is None or better(cands[key][0], cands[best][0]):
                best = key
        return best

    def desc(key):
        cols, meth = key
        v = cands[key]
        return {"group": [names[j] for j in cols], "letters": "".join(letter.get(j, "?") for j in cols), "k": len(cols),
                "type": meth, "family": "rank" if meth in RANK else "score", "choose": v[0], "test": v[1]}
    single_keys = [((j,), meth) for j in range(m) for meth in ("ASC", "ARC")]
    group_keys = [(g, meth) for g in groups for meth in TYPES]
    picks = {"best_single": first_best(single_keys)}
    if group_keys:
        picks["cfa"] = first_best(group_keys)
        for meth in TYPES:
            picks[f"type:{meth}"] = first_best([(g, meth) for g in groups])
        for size in range(2, len(six) + 1):
            picks[f"k{size}"] = first_best([(g, meth) for g in groups if len(g) == size for meth in TYPES])
    bs = cands[picks["best_single"]][1]
    alone = {j: first_best([((j,), "ASC"), ((j,), "ARC")]) for j in range(m)}   # each model in the form A prefers
    combos = []
    for key in group_keys:
        d = desc(key)
        d["beats_best_single"] = bool(better(d["test"], bs))
        d["gain_over_best_single"] = float(out.sign * (d["test"] - bs))
        d["beats_each_member"] = bool(all(better(d["test"], cands[alone[j]][1]) for j in key[0]))
        combos.append(d)
    pairs = []
    for a, b in itertools.combinations(six, 2):
        kp = first_best([((a, b), meth) for meth in TYPES])
        va, vb = cands[alone[a]][1], cands[alone[b]][1]
        pairs.append({"pair": letter[a] + letter[b], "models": [names[a], names[b]], "cd": float(sc.cd[a, b]), "type": kp[1],
                      "gain_over_better_member": float(out.sign * (cands[kp][1] - (va if better(va, vb) else vb)))})
    on_test = lambda keys: max(keys, key=lambda key: out.sign * cands[key][1])
    optimistic = {"best_single": desc(on_test(single_keys))}      # chosen on B itself: an upper bound, never a result
    if group_keys:
        optimistic["best_combination"] = desc(on_test(group_keys))
    return {"task": task, "metric": metric, "names": names, "six": [names[j] for j in six], "letters": {names[j]: letter[j] for j in six},
            "chance_choose": chance, "chance_test": chance_test,
            "selection": {**sel, "eligible": [names[j] for j in sel["eligible"]], "candidates": [names[j] for j in sel["candidates"]],
                          "pairs": [[names[i], names[j]] for i, j in sel["pairs"]], "six": [names[j] for j in six]},
            "performance": dict(zip(names, perf.tolist())), "diversity_strength": {names[j]: float(ds[j]) for j in six},
            "cd": sc.cd.tolist(), "models": [{"model": names[j], "choose_score": cands[((j,), "ASC")][0],
                                              "choose_rank": cands[((j,), "ARC")][0], "test_score": cands[((j,), "ASC")][1],
                                              "test_rank": cands[((j,), "ARC")][1], "selected": j in six,
                                              "eligible": bool(eligible[j]), "performance": float(perf[j])} for j in range(m)],
            "picks": {name: desc(key) for name, key in picks.items()}, "combos": combos, "pairs": pairs, "optimistic": optimistic,
            "_preds": {name: cands[key][2] for name, key in picks.items()}, "_rsc": sc.rsc[:, six], "_sign": out.sign}


def knee_only(SA, names) -> dict:
    """Phase 2 check (no fusion): the CD of every pair of a few very different models and where the knee falls.
    An early knee (the first pair or two) means one model differs and the rest are alike."""
    sc = Scales(SA, SA)
    sel = xu_select(sc.cd, np.ones(len(names)), np.ones(len(names), bool), n=len(names))
    return {"cd": sc.cd.tolist(), "knee_rank": sel["knee_rank"], "n_pairs": sel["n_pairs"], "curve": sel["curve"],
            "pairs": [[names[i], names[j]] for i, j in sel["pairs"]], "candidates": [names[j] for j in sel["candidates"]]}


def refuse(SA, SB, R, pick="cfa"):
    """The fused scores (training part out of fold, test part) of one pick of a finished search: to feed CFA's output into
    a next step (multi-step projects) or into a paper's own measure."""
    names = R["names"]
    p = R["picks"][pick]
    cols = [names.index(m) for m in p["group"]]
    ds = np.array([R["diversity_strength"].get(m, np.nan) for m in names])
    perf = np.array([R["performance"][m] for m in names])
    sc = Scales(SA, SB)
    return sc.fused(cols, p["type"], "A", ds, perf), sc.fused(cols, p["type"], "B", ds, perf)

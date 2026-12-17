"""Checks the engine against scikit-learn and brute force. Run: .venv/bin/python -I tests/check_engine.py"""
import itertools

import numpy as np
from sklearn import metrics as skm

from cfa import metrics as M
from cfa.core import Scales, knee, search, xu_select

rng = np.random.default_rng(1)
ok = lambda a, b, what: (np.testing.assert_allclose(a, b, rtol=1e-9, atol=1e-12, err_msg=what), print(f"ok  {what}"))

# measures, with ties and bootstrap weights (counts = repeated rows)
n = 400
y = rng.integers(0, 2, n)
s = np.round(rng.normal(y * 0.8, 1.0), 1)                         # rounded: many ties
w = np.stack([np.ones(n), rng.integers(0, 4, n).astype(float)])
for r in range(2):
    ok(M.auc(y, s, w[r:r + 1])[0], skm.roc_auc_score(y, s, sample_weight=w[r]), f"AUC, weights {r}")
    ok(M.ap(y, s, w[r:r + 1])[0], skm.average_precision_score(y, s, sample_weight=w[r]), f"average precision, weights {r}")
p = (s > 0.3).astype(int)
for name, f in [("accuracy", skm.accuracy_score), ("balanced_accuracy", skm.balanced_accuracy_score), ("f1", skm.f1_score),
                ("mcc", skm.matthews_corrcoef)]:
    ok(M.measure(name, y, p, w[1:])[0], f(y, p, sample_weight=w[1]), name)
yk, pk = rng.integers(0, 4, n), rng.integers(0, 4, n)
ok(M.measure("mcc", yk, pk, w[1:], k=4)[0], skm.matthews_corrcoef(yk, pk, sample_weight=w[1]), "MCC, 4 classes")
ok(M.measure("macro_f1", yk, pk, w[1:], k=4)[0], skm.f1_score(yk, pk, average="macro", sample_weight=w[1]), "macro F1")
P = rng.dirichlet(np.ones(4), n)
ok(M.measure("auc", yk, P, w[:1])[0], skm.roc_auc_score(yk, P, multi_class="ovr", average="macro"), "macro AUC, 4 classes")
t, e = rng.normal(size=n), rng.normal(size=n)
for name, f in [("rmse", lambda a, b, sample_weight: np.sqrt(skm.mean_squared_error(a, b, sample_weight=sample_weight))),
                ("mae", skm.mean_absolute_error), ("r2", skm.r2_score)]:
    ok(M.measure(name, t, t + e, w[1:])[0], f(t, t + e, sample_weight=w[1]), name)
rep = np.repeat(np.arange(len(t)), w[1].astype(int))            # the weights as repeated items
ok(M.measure("pearson", t, t + e, w[1:])[0], np.corrcoef(t[rep], (t + e)[rep])[0, 1], "pearson")
ok(M.measure("pearson", t, np.full(len(t), 3.0), w[1:])[0], 0.0, "pearson of a constant prediction is 0")

# the cut chosen on training: brute force over every threshold
for name in ["accuracy", "f1", "mcc", "gmean", "balanced_accuracy"]:
    thr, v = M.best_threshold(y, s, name)
    brute = max(M.measure(name, y, (s >= c).astype(int), w[:1])[0] for c in np.r_[np.unique(s), np.inf])
    ok(v, brute, f"best cut for {name}")
    ok(M.measure(name, y, (s >= thr).astype(int), w[:1])[0], v, f"the cut reproduces {name}")

# scales, ranks and cognitive diversity, against the plain definitions
SA, SB = rng.normal(size=(300, 5)), rng.normal(size=(80, 5))
sc = Scales(SA, SB)
lo, hi = SA.min(0), SA.max(0)
ok(sc.score["B"], (SB - lo) / (hi - lo), "min-max scale fixed on the training part")
ok(sc.rank["B"][:, 2], [(SA[:, 2] <= v).mean() for v in SB[:, 2]], "rank = share of the training part at or below")
f = np.sort((SA - lo) / (hi - lo), axis=0)[::-1]
ok(sc.cd[1, 3], np.sqrt(np.mean((f[:, 1] - f[:, 3]) ** 2)), "cognitive diversity of a pair")

# Kneedle: a curve that drops after its third point; the knee is the first point of the flat part (index 3)
y_curve = np.array([1.0, 0.95, 0.9, 0.3, 0.28, 0.26, 0.25, 0.24])
assert knee(y_curve) == 3, knee(y_curve)
print("ok  knee of a curve with a clear bend")
sel = xu_select(sc.cd, np.array([0.9, 0.8, 0.7, 0.6, 0.5]), np.array([True, True, False, True, True]), n=3)
assert 2 not in sel["six"] and len(sel["six"]) == 3
print("ok  selection leaves out a model no better than chance and keeps three")

# a whole search on simulated scores: 6 of 8 models, 342 combinations, a perfect model is the best single
yA, yB = rng.integers(0, 2, 500), rng.integers(0, 2, 200)
mk = lambda yy, j: yy * (j + 1) * 0.3 + rng.normal(size=len(yy))
SA = np.column_stack([mk(yA, j) for j in range(8)])
SB = np.column_stack([mk(yB, j) for j in range(8)])
R = search(SA, SB, yA, yB, "binary", "auc", [f"m{j}" for j in range(8)])
assert len(R["combos"]) == 342 and len(R["six"]) == 6
assert R["picks"]["best_single"]["group"] == ["m7"], R["picks"]["best_single"]
print("ok  search: six models, 342 combinations, the strongest model is the best single")

# a class missing from training (group splits, rare classes): every model still scores all k classes, in place
from cfa.models import CLASSIFIERS, make
Xtr, ytr = rng.normal(size=(120, 4)), np.repeat([0, 1, 3], 40)          # class 2 of 4 is missing
Xtr[:, 0] += ytr
for name in CLASSIFIERS:
    P = make(name, "multiclass", len(Xtr), k=4, seed=0).fit(Xtr.astype(np.float32), ytr).scores(Xtr.astype(np.float32))
    assert P.shape == (120, 4), (name, P.shape)
    assert name == "mlp" or np.allclose(P[:, 2], 0, atol=1e-6), name    # the network keeps a small share for every output
    assert (P.argmax(1) == ytr).mean() > 0.5, name
print("ok  a class missing from training: all ten classifiers still give 4 class columns, the missing one at 0")

# the truck cost (IDA 2016): 10 per false alarm, 500 per missed failure, per truck; lower is better, so the cut minimises it
fp, fn = ((p == 1) & (y == 0)).astype(float), ((p == 0) & (y == 1)).astype(float)
ok(M.measure("aps_cost", y, p, w[1:])[0], (w[1] * (10 * fp + 500 * fn)).sum() / w[1].sum(), "truck cost, weights")
thr, v = M.best_threshold(y, s, "aps_cost")
ok(v, min(M.measure("aps_cost", y, (s >= c).astype(int), w[:1])[0] for c in np.r_[np.unique(s), np.inf]), "best cut for the truck cost")

# shares within 0.5 and 1 point of the true value (Cortez et al. 2009)
for name, tol in [("within05", 0.5), ("within10", 1.0)]:
    ok(M.measure(name, t, t + e, w[1:])[0], (w[1] * (np.abs(e) <= tol)).sum() / w[1].sum(), f"share within {tol}")

# the label cut of the reproductions: 0 for an SVM's decision values, 0.5 for probabilities (the big-data SVM gives those)
from cfa.reproduce import _fit_score
import pandas as pd
Xs = pd.DataFrame(rng.normal(size=(600, 3)), columns=list("abc")); ys = (Xs["a"] + rng.normal(size=600) > 0).astype(int).to_numpy()
assert make("svm", "binary", 600).decision and not getattr(make("svm", "binary", 20000), "decision", False)
assert _fit_score("svm", "binary", Xs.iloc[:500], ys[:500], Xs.iloc[500:], 2, 0)[1] == 0.0
assert _fit_score("lr", "binary", Xs.iloc[:500], ys[:500], Xs.iloc[500:], 2, 0)[1] == 0.5
print("ok  reproductions cut SVM decision values at 0 and probabilities at 0.5")

# CFA needs two models that beat the no-skill level: with one, the search names no CFA pick
SA1 = np.column_stack([mk(yA, 7)] + [-yA * 0.5 + rng.normal(size=len(yA)) for _ in range(4)])
SB1 = np.column_stack([mk(yB, 7)] + [-yB * 0.5 + rng.normal(size=len(yB)) for _ in range(4)])
R1 = search(SA1, SB1, yA, yB, "binary", "auc", [f"m{j}" for j in range(5)], n=None)
assert "cfa" not in R1["picks"] and R1["picks"]["best_single"]["group"] == ["m0"], R1["picks"]
print("ok  one model above the no-skill level: no CFA pick, the best single is that model")

# multi-step chains (cfa/chain.py): what a step passes on, to which items, and which earlier steps a step may use
from pathlib import Path
import cfa.chain as chain
n = 200
Xc = pd.DataFrame(rng.normal(size=(n, 3)), columns=list("abc"))
y1 = (Xc["a"] > 0).astype(int).to_numpy(); y2 = rng.integers(0, 3, n); y3 = Xc["b"].to_numpy()
seen = []
def fake_scores(names, X, y, folds, test_X, task, k=2, cache=None, seed=0, log=print):
    seen.append(list(X.columns))
    r = np.random.default_rng(len(X) + X.shape[1])
    shape = (lambda m: (m, len(names), k)) if task == "multiclass" else (lambda m: (m, len(names)))
    return r.normal(size=shape(len(X))), r.normal(size=shape(len(test_X))), {}
chain.score_all = fake_scores
rows = np.arange(n) % 2 == 0
steps = [{"name": "s1", "y": y1, "task": "binary", "metric": "auc"},
         {"name": "s2", "y": y2, "task": "multiclass", "metric": "accuracy", "class_names": ["p", "q", "r"]},
         {"name": "s3", "y": y3, "task": "regression", "metric": "rmse", "uses": ["s1"], "rows": rows}]
te = np.sort(rng.choice(n, 40, replace=False))
out, F = chain.chain_pass(Xc, steps, None, te, 0, "cfa", Path("unused"))   # the fake scores write no cache
assert seen[1] == ["a", "b", "c", "s1 score (CFA)"] and seen[2] == ["a", "b", "c", "s1 score (CFA)"], seen
assert [c for c in F if c.startswith("s2")] == ["s2 score (CFA): p", "s2 score (CFA): q", "s2 score (CFA): r"]
assert out[2]["_inputs"] == ["s1 score (CFA)"] and np.array_equal(out[2]["_te"], te[rows[te]])
assert np.isnan(F["s3 score (CFA)"][~rows]).all() and not np.isnan(F["s3 score (CFA)"][rows]).any()
print("ok  chains: one column per binary step, one per class, only the steps a step uses, NaN outside a step's items")

# a tiny test part: a resample with one class only has no AUC; the interval leaves such resamples out
from cfa.run import bootstrap, ci
yt = np.array([0] * 30 + [1]); st = rng.normal(size=31)
v = bootstrap(yt, {"m": st}, "auc", 2)["m"]
assert np.isnan(v).any() and not np.isnan(ci(v)).any(), "resamples without the one positive should be left out"
print(f"ok  bootstrap interval skips the {int(np.isnan(v).sum())} of 1,000 resamples that hold no positive item")
# probability measures for several classes: ranked probability score, log loss and Brier score, by hand and by scikit-learn
from sklearn.metrics import log_loss
from cfa import metrics as M
P = rng.dirichlet(np.ones(3), 500); yk = rng.integers(0, 3, 500); w1 = M.ones(500)
E = np.eye(3)[yk]
rps_hand = (((np.cumsum(P, 1) - np.cumsum(E, 1))[:, :2]) ** 2).sum(1).mean() / 2
assert np.isclose(M.measure("rps", yk, P, w1, 3)[0], rps_hand)
assert np.isclose(M.measure("logloss", yk, P, w1, 3)[0], log_loss(yk, P, labels=[0, 1, 2]))
assert np.isclose(M.measure("brier", yk, P, w1, 3)[0], ((P - E) ** 2).sum(1).mean())
print("ok  ranked probability score, multiclass log loss and Brier score match their definitions and scikit-learn")

# the last step for probabilities: one exponent and one constant per class, fitted by Newton steps, as good as a general optimiser
from scipy.optimize import minimize
from cfa.core import softmax, softmax_fit
Z = rng.dirichlet(np.ones(3) * 2, 800); yz = np.array([rng.choice(3, p=z ** 3 / (z ** 3).sum()) for z in Z])
Lz = np.log(np.clip(Z / Z.sum(1, keepdims=True), 1e-3, None))
nll = lambda a, b: -np.log(softmax(a * Lz + b)[np.arange(len(yz)), yz]).mean()
a, b = softmax_fit(Lz, yz)
o = minimize(lambda v: nll(v[0], np.r_[0.0, v[1:]]), np.zeros(3), method="BFGS")
assert nll(a, b) <= o.fun + 1e-7, (nll(a, b), o.fun)
assert nll(a, b) <= nll(0.0, np.log(np.bincount(yz, minlength=3) / len(yz))) + 1e-12
print(f"ok  softmax fit: log loss {nll(a, b):.5f} (BFGS {o.fun:.5f}; class shares alone {nll(0.0, np.log(np.bincount(yz) / len(yz))):.5f})")

# measures inside groups (queries, genes): AUC, Spearman, NDCG@10 and average precision per group, against scikit-learn
from scipy.stats import spearmanr
from sklearn.metrics import average_precision_score, ndcg_score, roc_auc_score
from cfa.grouped import Groups, split_blocks
gid = np.repeat(np.arange(30), rng.integers(12, 40, 30)); nq = len(gid)
zq, yb, yg = rng.normal(size=nq), (rng.random(nq) < 0.3).astype(int), rng.integers(0, 3, nq).astype(float)
for g in range(30):                                               # every group needs both classes for AUC
    i = np.flatnonzero(gid == g); yb[i[:2]] = [0, 1]
mine = lambda m, yy: Groups(zq[:, None], yy, gid, m).value(zq)
ref = {"q_auc": [roc_auc_score(yb[gid == g], zq[gid == g]) for g in range(30)],
       "q_ap": [average_precision_score(yb[gid == g], zq[gid == g]) for g in range(30)],
       "q_spearman": [spearmanr(yg[gid == g], zq[gid == g]).statistic for g in range(30)],
       "q_ndcg10": [ndcg_score([yg[gid == g]], [zq[gid == g]], k=10) for g in range(30)]}
for m, r in ref.items():
    got = mine(m, yg if m in ("q_spearman", "q_ndcg10") else yb)
    assert np.allclose(got, r), (m, np.abs(got - np.array(r)).max())
blk = np.repeat(np.arange(10), 3)                                 # two or three groups per block: a block is never divided
ga, gb = split_blocks(blk, 0.2, 0)
assert not set(blk[ga]) & set(blk[gb]) and len(ga) + len(gb) == 30
print("ok  measures inside groups match scikit-learn and scipy (AUC, average precision, Spearman, NDCG@10); blocks stay whole")

# measures added on 2026-12-14: class-weighted F1 (the Opportunity challenge), and inside groups the Nash-Sutcliffe efficiency
# (river flow per basin), Pearson correlation (CASP per target) and M4's OWA; the quantile map of cfa/units.py
from sklearn.metrics import f1_score
from cfa.metrics import measure
from cfa.units import _qmap
yw = rng.integers(0, 6, 4000); pw = np.where(rng.random(4000) < 0.55, yw, rng.integers(0, 6, 4000))
assert np.isclose(measure("weighted_f1", yw, pw, np.ones((1, 4000)), k=6)[0], f1_score(yw, pw, average="weighted"))
yr = rng.gamma(2.0, 3.0, nq); zr = yr * rng.uniform(0.6, 1.4, nq) + rng.normal(0, 1, nq)
nse = [1 - ((zr[gid == g] - yr[gid == g]) ** 2).sum() / ((yr[gid == g] - yr[gid == g].mean()) ** 2).sum() for g in range(30)]
assert np.allclose(Groups(zr[:, None], yr, gid, "q_nse").value(zr), nse)
assert np.allclose(Groups(zr[:, None], yr, gid, "q_pearson").value(zr), [np.corrcoef(zr[gid == g], yr[gid == g])[0, 1] for g in range(30)])
scale_g, c1, c2 = rng.uniform(0.5, 3.0, 30), 12.0, 1.7                # each series' MASE scale; Naive 2's sMAPE and MASE
kq = scale_g[gid] * c2
smape = [100 * np.mean(2 * np.abs(zr[gid == g] - yr[gid == g]) / (np.abs(zr[gid == g]) + np.abs(yr[gid == g]))) for g in range(30)]
mase = [np.mean(np.abs(zr[gid == g] - yr[gid == g])) / scale_g[g] for g in range(30)]
owa = Groups(zr[:, None] / kq[:, None], yr / kq, gid, "q_owa", ideal={g: 100 / c1 for g in range(30)}).value(zr / kq)
assert np.allclose(owa, 0.5 * (np.array(smape) / c1 + np.array(mase) / c2))
assert np.isclose(owa.mean(), 0.5 * (np.mean(smape) / c1 + np.mean(mase) / c2))          # M4's OWA of the totals
raw2, rq = rng.normal(size=(nq, 3)), rng.random(nq)
st = np.r_[0, np.cumsum(np.bincount(gid))]
want = np.concatenate([np.quantile(raw2[a:b][:, [0, 2]].ravel(), rq[a:b]) for a, b in zip(st, st[1:])])
assert np.allclose(_qmap(raw2, np.array([0, 2]), rq, st), want)                 # after the grouped functions ran (see cfa/units.py)
# the equal-error rate inside each group, against a sweep over every cut (keystroke dynamics: genuine against impostor)
yb = (rng.random(nq) < 0.45).astype(float)
sb = yb * 0.6 + rng.normal(0, 0.5, nq)


def eer_sweep(s_, t_):
    best = (2.0, 0.5)
    for thr in np.r_[np.inf, np.sort(s_)[::-1]]:
        acc = s_ >= thr
        miss, fa = (acc & (t_ == 0)).sum() / (t_ == 0).sum(), ((~acc) & (t_ == 1)).sum() / (t_ == 1).sum()
        best = min(best, (abs(miss - fa), (miss + fa) / 2))
    return best[1]


assert np.allclose(Groups(sb[:, None], yb, gid, "q_eer").value(sb),
                   [eer_sweep(sb[gid == g], yb[gid == g]) for g in range(30)])
print("ok  weighted F1 matches scikit-learn; NSE, Pearson, M4's OWA and the equal-error rate inside groups match their formulas; the quantile map matches np.quantile")

print("all checks passed")

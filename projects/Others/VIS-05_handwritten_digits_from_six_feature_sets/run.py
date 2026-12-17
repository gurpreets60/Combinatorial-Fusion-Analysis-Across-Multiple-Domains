"""VIS-05: handwritten digits (0-9) from Dutch utility maps, 200 per digit, described six ways (UCI 72, Multiple Features):
Fourier coefficients (76), profile correlations (216), Karhunen-Loeve coefficients (64), pixel averages in 2 x 3 windows
(240), Zernike moments (47), morphological features (6).

Does CFA gain when its scoring systems see different information? Two designs on the same splits:
  pooled/  the usual project: the five phase-2 models on all 649 inputs together
  views/   one scoring system per feature set: on each set the five models are scored out of fold, and the one with the best
           training-part accuracy is kept (chosen on the training part only); CFA fuses the six
Then the bottom line: CFA over the views against the best single model of the pooled design, on the same test items
(paired bootstrap on the main split; corrected resampled t-test over the 11 splits).
Paper: Jain, Duin & Mao (2000), Section 6.4, with 500 training and 1,000 test digits; repeated here as "their set-up".
Run: .venv/bin/python -I projects/Others/VIS-05_handwritten_digits_from_six_feature_sets/run.py"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from cfa import fetch, run_project, unzip
from cfa import metrics as M
from cfa.core import search
from cfa.models import FIVE_CLASSIFIERS, score_all
from cfa.run import across_splits, compare, folds, index, split

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/72/multiple+features.zip", "VIS-05"))
VIEWS = {"fou": "Fourier coefficients", "fac": "profile correlations", "kar": "Karhunen-Loeve coefficients",
         "pix": "pixel averages", "zer": "Zernike moments", "mor": "morphological features"}
Xv = {v: pd.DataFrame(np.loadtxt(d / f"mfeat-{v}")).add_prefix(f"{v}_") for v in VIEWS}
X = pd.concat(Xv.values(), axis=1)
y = np.repeat(np.arange(10), 200)
K = 10
PICKED = {}                                                    # seed (or "paper") -> {view: model kept for it}


def views(tr, te, seed, cache, key=None):
    """One scoring system per feature set: the five models out of fold on the training rows, the best kept."""
    yA = y[tr]
    F = folds(yA, "multiclass", seed=seed)
    A, B, pick, secs = [], [], {}, {}
    for v in VIEWS:
        SA, SB, s5 = score_all(FIVE_CLASSIFIERS, Xv[v].iloc[tr].reset_index(drop=True), yA, F,
                              Xv[v].iloc[te].reset_index(drop=True), "multiclass", K,
                              cache=None if cache is None else cache / v, seed=seed, log=lambda _: None)
        acc = [M.measure("accuracy", yA, SA[:, j].argmax(1), M.ones(len(yA)), K)[0] for j in range(len(FIVE_CLASSIFIERS))]
        j = int(np.argmax(acc))
        pick[v] = FIVE_CLASSIFIERS[j]
        A.append(SA[:, j])
        B.append(SB[:, j])
        secs[v] = float(sum(s5.values()))                     # the five models on this feature set (kept in the cache)
    PICKED[int(seed) if key is None else key] = pick
    return np.stack(A, 1), np.stack(B, 1), list(VIEWS), secs


PAPER = ("Jain A.K., Duin R.P.W., Mao J. (2000). Statistical pattern recognition: a review. IEEE Transactions on Pattern "
         "Analysis and Machine Intelligence 22(1), 4-37 (Section 6.4)")
PUB = {"Jain et al. 2000, best overall error (trained combiner over the six feature sets; 500 training, 1,000 test)": 0.015}

# their set-up: 500 training digits (50 per class), 1,000 test digits (100 per class); one stratified random draw
tr5, rest = train_test_split(np.arange(len(y)), train_size=500, stratify=y, random_state=0)
te5, _ = train_test_split(rest, train_size=1000, stratify=y[rest], random_state=0)
SA5, SB5, names5, _ = views(tr5, te5, 0, None, key="paper")
V5 = search(SA5, SB5, y[tr5], y[te5], "multiclass", "accuracy", names5, n=None, k=K)
Fp = folds(y[tr5], "multiclass", seed=0)
SP5, SQ5, _ = score_all(FIVE_CLASSIFIERS, X.iloc[tr5].reset_index(drop=True), y[tr5], Fp, X.iloc[te5].reset_index(drop=True),
                        "multiclass", K, seed=0, log=lambda _: None)
P5 = search(SP5, SQ5, y[tr5], y[te5], "multiclass", "accuracy", FIVE_CLASSIFIERS, n=None, k=K)
err = lambda R, p: f"{1 - R['picks'][p]['test']:.2%} error"
REP = {"their set-up (500 training, 1,000 test), CFA over the six views": err(V5, "cfa"),
       "... best single view model": err(V5, "best_single") + f" ({V5['picks']['best_single']['group'][0]})",
       "... best single model on all inputs pooled": err(P5, "best_single") + f" ({P5['picks']['best_single']['group'][0]})",
       "... CFA over the five models on all inputs pooled": err(P5, "cfa")}
print(REP)

# the main split, drawn as run_project draws it: its scores are cached for run_project, and the kept models are known for the report
tr0, te0 = split(y, "multiclass", None, seed=0)
views(tr0, te0, 0, HERE / "views" / "cache")
KEPT0 = dict(PICKED[0])

NOTE = ("Two designs on the same splits (seed 0 and 1-10): pooled/ (five models on all 649 inputs) and views/ (one model "
        "per feature set, the best of the five on the training part). The project's RESULTS.md compares them.")
P = run_project("VIS-05", "Handwritten digits, all six feature sets pooled (five models)", X, y, "multiclass", "accuracy",
                HERE / "pooled", phase=2, extra=("macro_f1",), paper=PAPER, published=PUB, reproduced=REP, notes=[NOTE])
V = run_project("VIS-05", "Handwritten digits, one model per feature set (six views)", X, y, "multiclass", "accuracy",
                HERE / "views", phase=2, extra=("macro_f1",), paper=PAPER, published=PUB, reproduced=REP, scorer=views,
                notes=[NOTE, "Model kept per feature set, main split: " + ", ".join(f"{VIEWS[v]} {m}" for v, m in KEPT0.items())])


# ------------------------------------------------------------------ the bottom line: views CFA against the pooled best single
def again(sub):
    z = np.load(HERE / sub / "arrays.npz")
    R = json.loads((HERE / sub / "results.json").read_text())
    return search(z["SA"], z["SB"], z["yA"], z["yB"], "multiclass", "accuracy", R["names"], n=None, k=K), z["yB"]


SP, yB = again("pooled")
SV, yB2 = again("views")
assert np.array_equal(yB, yB2)
B = compare(yB, {"best_single": SP["_preds"]["best_single"], "views_cfa": SV["_preds"]["cfa"],
                 "views_best_single": SV["_preds"]["best_single"], "pooled_cfa": SP["_preds"]["cfa"]}, "accuracy", K, 1.0)
rows_p = {r["seed"]: r for r in P["one_vs_many"]["rows"]}
rows_v = {r["seed"]: r for r in V["one_vs_many"]["rows"]}
seeds = sorted(set(rows_p) & set(rows_v))
dv = np.array([rows_v[s]["cfa"] - rows_p[s]["best_single"] for s in seeds])
ratio = P["n_test"] / P["n_train"]
T = across_splits(dv, ratio)
C = {"main_split": {k: {"test": float(M.measure("accuracy", yB, v, M.ones(len(yB)), K)[0]), **B[k]} for k, v in
                    {"best_single": SP["_preds"]["best_single"], "views_cfa": SV["_preds"]["cfa"],
                     "views_best_single": SV["_preds"]["best_single"], "pooled_cfa": SP["_preds"]["cfa"]}.items()},
     "across": {"seeds": seeds, "views_cfa_minus_pooled_best": dv.tolist(), **T,
                "views_cfa_ahead": int((dv > 0).sum()), "mean": float(dv.mean())},
     "picked": PICKED}
(HERE / "comparison.json").write_text(json.dumps(C, indent=1))

index(HERE, "VIS-05: handwritten digits, pooled inputs or one model per feature set")
m = C["main_split"]
f = lambda k: f"{m[k]['test']:.4f}"
ci = lambda k: f"[{m[k]['diff_vs_best_single'][0]:+.4f}, {m[k]['diff_vs_best_single'][1]:+.4f}]"
L = ["", "## The two designs against one benchmark", "",
     "The benchmark is the best single model of the pooled design (all 649 inputs, chosen on the training part): "
     f"{SP['picks']['best_single']['group'][0]}, accuracy {f('best_single')} on the main split's test part.", "",
     "| Main split (seed 0) | Accuracy | Minus the benchmark (95% CI) | Verdict |", "|---|---|---|---|",
     f"| CFA over the five models, pooled inputs | {f('pooled_cfa')} | {ci('pooled_cfa')} | {m['pooled_cfa']['verdict']} |",
     f"| Best single view model ({SV['picks']['best_single']['group'][0]}) | {f('views_best_single')} | {ci('views_best_single')} | {m['views_best_single']['verdict']} |",
     f"| CFA over the six views | {f('views_cfa')} | {ci('views_cfa')} | {m['views_cfa']['verdict']} |", "",
     f"Over {len(seeds)} splits, CFA over the views minus the benchmark: mean {dv.mean():+.4f}, ahead in {(dv > 0).sum()} of "
     f"{len(seeds)}; corrected resampled t-test (Nadeau & Bengio 2003) t = {T['t']:.2f}, p = {T['p']:.4f}: {T['verdict']}.", "",
     "Model kept per feature set on the main split (best training-part accuracy of the five): "
     + ", ".join(f"{VIEWS[v]}: {mm}" for v, mm in PICKED[0].items()) + ".", "",
     "Paper's set-up (500 training, 1,000 test, one stratified draw): " + "; ".join(f"{k}: {v}" for k, v in REP.items())
     + f". The paper's best: 1.5% error.", ""]
with open(HERE / "RESULTS.md", "a") as fh:
    fh.write("\n".join(L))
print("\n".join(L))

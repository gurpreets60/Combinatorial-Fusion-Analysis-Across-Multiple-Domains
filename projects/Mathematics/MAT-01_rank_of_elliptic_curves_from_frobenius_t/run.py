"""MAT-01: the rank of an elliptic curve over Q from its Frobenius traces. Cremona's database, conductors below 50,000:
for each isogeny class the first 25 Frobenius traces a_p (p = 2, 3, 5, ..., 97) and the rank. Ranks 0, 1 and 2.
The traces are the only input the published work uses; this project also keeps the classical ways of reading them (the
Sato-Tate normalisation a_p/sqrt(p), and the running sums that number theorists use as a rank heuristic) and the curve's
other recorded invariants, each as its own scoring system.
Two designs on the same splits (cfa/views.py): the five models on everything pooled, and one model per reading of the
traces fused by CFA.
Measure: accuracy, as in He, Lee and Oliver (2023); MCC and macro F1 also reported.
Run: .venv/bin/python -I projects/Mathematics/MAT-01_rank_of_elliptic_curves_from_frobenius_t/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.reproduce import fmt, holdout
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
B = "https://raw.githubusercontent.com/JohnCremona/ecdata/master"
PRIMES = np.array([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97])
BLOCKS = [f"{i * 10000:05d}-{i * 10000 + 9999:05d}" for i in range(5)]           # conductors below 50,000
MARK = {"+": 1.0, "-": -1.0}                                                     # bad primes: split, non-split, additive

ap, curves, in_class = {}, {}, {}
for b in BLOCKS:
    for ln in fetch(f"{B}/aplist/aplist.{b}", "MAT-01").read_text().splitlines():
        t = ln.split()
        if t:                                                    # conductor, class, 25 traces, sometimes a trailing note
            ap[(int(t[0]), t[1])] = [MARK.get(x, x) for x in t[2:27]]
    for ln in fetch(f"{B}/allcurves/allcurves.{b}", "MAT-01").read_text().splitlines():
        t = ln.split()
        if t:
            key = (int(t[0]), t[1])
            in_class[key] = in_class.get(key, 0) + 1              # how many curves the isogeny class holds
            if t[2] == "1":                                      # one row per class (the rank is an isogeny invariant)
                curves[key] = (int(t[4]), int(t[5]))              # rank, torsion order

keys = sorted(k for k in ap if k in curves and len(ap[k]) == 25)
A = np.array([ap[k] for k in keys], float)
rank = np.array([curves[k][0] for k in keys])
torsion = np.array([curves[k][1] for k in keys], float)
conductor = np.array([k[0] for k in keys], float)
size = np.array([in_class[k] for k in keys], float)

n_all = len(keys)
k3 = rank <= 2
A, rank, torsion, conductor, size = A[k3], rank[k3], torsion[k3], conductor[k3], size[k3]
y = rank.copy()

root = np.sqrt(PRIMES)
norm = A / root                                                   # Sato-Tate normalisation
weights = np.log(PRIMES) / PRIMES                                 # the classical rank heuristic's weights
sums = np.cumsum(A * weights, axis=1)[:, [4, 9, 14, 19, 24]]      # running sums to p = 11, 29, 47, 71, 97

Xv = {"traces": pd.DataFrame(A, columns=[f"a{p}" for p in PRIMES]),
      "normalised": pd.DataFrame(norm, columns=[f"n{p}" for p in PRIMES]),
      "running_sums": pd.DataFrame(sums, columns=[f"s{p}" for p in (11, 29, 47, 71, 97)]),
      "invariants": pd.DataFrame({"conductor": conductor, "curves_in_class": size, "torsion": torsion})}

# the published set-up: rank 0 against rank 1, the two classes balanced, only the traces
two = np.flatnonzero(y <= 1)
rs = np.random.RandomState(0)
n = min((y[two] == 0).sum(), (y[two] == 1).sum())
bal = np.r_[rs.choice(two[y[two] == 0], n, replace=False), rs.choice(two[y[two] == 1], n, replace=False)]
rep = {f"our {m}, rank 0 against rank 1 on the traces alone, {2 * n:,} classes balanced, 5 random hold-outs "
       f"(their set-up): accuracy, MCC":
       fmt(holdout(Xv["traces"].iloc[bal], (y[bal] == 1).astype(int), "binary", m, ["accuracy", "mcc"], n=5,
                   stratify=True)) for m in ("mlp", "lr")}

two_designs(
    "MAT-01", "Rank of elliptic curves from Frobenius traces", Xv, y, "multiclass", "accuracy", HERE,
    extra=("mcc", "macro_f1"), class_names=["rank 0", "rank 1", "rank 2"],
    labels={"traces": "the first 25 Frobenius traces a_p, as the published work uses them",
            "normalised": "the same traces divided by the square root of p (the Sato-Tate normalisation)",
            "running_sums": "the running sums of a_p log(p)/p, the classical heuristic for the rank",
            "invariants": "the curve's other recorded invariants: conductor, how many curves are in its isogeny class, "
                          "and the order of the torsion group"},
    paper="He Y.-H., Lee K.-H., Oliver T. (2023). Machine learning invariants of arithmetic curves. Journal of Symbolic "
          "Computation 115, 478-491",
    published={"He, Lee & Oliver 2023, classifiers on the Frobenius traces (their words: high accuracies above 0.97)": 0.97},
    reproduced=rep,
    notes=[f"Cremona's database up to conductor 50,000: {n_all:,} isogeny classes, of which {len(y):,} have rank 0, 1 or "
           f"2 (the {n_all - len(y)} of rank 3 or more are left out). One row per isogeny class, since both the traces "
           f"and the rank are the same for every curve in a class; the rank here is the Mordell-Weil rank recorded in "
           f"the database.",
           "At a prime of bad reduction the database writes a sign rather than a number: + for split multiplicative "
           "reduction (a_p = 1), - for non-split (a_p = -1) and 0 for additive. These are read as those values, so the "
           "trace vector is complete.",
           "The published work classifies curves by rank from the traces alone and reports accuracies above 0.97; its "
           "exact sample and split are not given in reproducible detail, so the row above repeats the nearest thing: "
           "rank 0 against rank 1, balanced, on the traces alone.",
           "The three readings of the traces are not independent information: the normalisation and the running sums "
           "are functions of the traces. They are kept apart because number theory reads them apart, and because a "
           "model has to find such a transformation for itself from the raw traces."])

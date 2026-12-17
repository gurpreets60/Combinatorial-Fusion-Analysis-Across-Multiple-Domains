"""PHY-03: pulsar candidates (HTRU 2, High Time Resolution Universe survey). 17,898 candidates, 8 inputs (mean, standard
deviation, skewness and excess kurtosis of the integrated pulse profile and of the DM-SNR curve); predict whether the
candidate is a real pulsar (1,639) or noise.
Measure: G-mean (the square root of recall times specificity), as in Lyon et al. (2016); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/PHY-03_pulsar_candidates_htru2/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, metrics as M, run_project, unzip
from cfa.reproduce import _fit_score

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/372/htru2.zip", "PHY-03"))
df = pd.read_csv(d / "HTRU_2.csv", header=None,
                 names=["profile_mean", "profile_sd", "profile_skew", "profile_kurt", "dm_mean", "dm_sd", "dm_skew", "dm_kurt", "pulsar"])
y = df.pop("pulsar").to_numpy()

# their set-up: train on 200 pulsars and 200 non-pulsars drawn at random, test on all the rest (500 draws; 20 here)
rep = {}
for m in ("svm", "mlp"):
    g = []
    for s in range(20):
        r = np.random.default_rng(s)
        tr = np.concatenate([r.choice(np.flatnonzero(y == c), 200, replace=False) for c in (0, 1)])
        te = np.setdiff1d(np.arange(len(y)), tr)
        sc, thr = _fit_score(m, "binary", df.iloc[tr], y[tr], df.iloc[te], 2, s)
        g.append(float(M.measure("gmean", y[te], (sc >= thr).astype(int), M.ones(len(te)))[0]))
    rep[f"our {m}, trained on 200 + 200 drawn at random, tested on the rest, 20 draws (their set-up): G-mean"] = f"{np.mean(g):.4f} (sd {np.std(g, ddof=1):.4f})"
run_project(
    "PHY-03", "Pulsar candidates (HTRU 2)", df, y, "binary", "gmean", HERE, phase=2, extra=("auc",),
    paper="Lyon R.J., Stappers B.W., Cooper S., Brooke J.M., Knowles J.D. (2016). Fifty years of pulsar candidate selection: "
          "from simple filters to a new principled real-time classification approach. Monthly Notices of the Royal "
          "Astronomical Society 459(1), 1104-1123 (arXiv:1603.05166)",
    published={"Lyon et al. 2016, results table, HTRU 2, balanced training samples of 200 + 200, G-mean: C4.5": 0.926,
               "... MLP": 0.931, "... naive Bayes": 0.902, "... SVM": 0.919, "... GH-VFDT (their stream tree)": 0.907},
    reproduced=rep,
    notes=["Their training sets are balanced and tiny (400 candidates); the CFA run trains on 80% of all candidates.",
           "17,898 rows: one split."])

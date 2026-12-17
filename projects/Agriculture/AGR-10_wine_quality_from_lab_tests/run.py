"""AGR-10: wine quality from lab tests (vinho verde, Portugal, 2004-2007). 11 inputs (fixed and volatile acidity, citric
acid, residual sugar, chlorides, free and total sulphur dioxide, density, pH, sulphates, alcohol); predict the median
grade of at least three tasters (0-10). Red (1,599) and white (4,898) wines are run separately, as in the paper.
Measure: MAE (the paper's MAD); the shares within 0.5 and 1 point of the true grade (the paper's accuracy at T = 0.5 and
1.0) also reported.
240 red and 937 white rows are exact copies of others (always with the same grade): copies stay on one side of every
split (as groups), so a test wine never has a copy in training. The paper split at random.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Agriculture/AGR-10_wine_quality_from_lab_tests/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import _cv, fmt, summary
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/186/wine+quality.zip", "AGR-10"))
paper = ("Cortez P., Cerdeira A., Almeida F., Matos T., Reis J. (2009). Modeling wine preferences by data mining from "
         "physicochemical properties. Decision Support Systems 47(4), 547-553")
table = {"red": {"MR": (0.50, 0.591, 0.886), "NN": (0.51, 0.591, 0.888), "SVM": (0.46, 0.624, 0.890)},
         "white": {"MR": (0.59, 0.517, 0.843), "NN": (0.58, 0.526, 0.847), "SVM": (0.45, 0.646, 0.868)}}
long = {"MR": "multiple regression", "NN": "neural network", "SVM": "SVM"}
for colour in ("red", "white"):
    df = pd.read_csv(d / f"winequality-{colour}.csv", sep=";")
    y = df.pop("quality").to_numpy().astype(float)
    same = df.groupby(list(df.columns), sort=False).ngroup().to_numpy()
    runs = [r for s in range(20) for r in _cv(df, y, "regression", "svr", ["mae", "within05", "within10"], 5, s, False)]
    pub = {}
    for m, (mad, t05, t10) in table[colour].items():
        pub[f"Cortez et al. 2009, Table 2, {colour}, {long[m]}, 20 runs of 5-fold cross-validation: MAE"] = mad
        pub[f"... share within 0.5 points"] = t05
        pub[f"... share within 1 point"] = t10
    run_project(
        "AGR-10", f"Wine quality from lab tests ({colour})", df, y, "regression", "mae", HERE / colour, phase=2,
        extra=("within05", "within10"), groups=same, paper=paper, published=pub,
        reproduced={"our SVR (fixed settings), 20 runs of 5-fold cross-validation, rows split at random (their set-up)": fmt(summary(runs))},
        notes=["The paper tuned the SVM's kernel width and picked inputs by sensitivity analysis; our SVR uses fixed settings "
               "and all 11 inputs.",
               "Copies of a wine stay on one side in the CFA run; the reproduction splits at random, as the paper did.",
               f"{len(y):,} rows: small, so 10 extra splits."])
index(HERE, "AGR-10 Wine quality from lab tests: red and white wines")

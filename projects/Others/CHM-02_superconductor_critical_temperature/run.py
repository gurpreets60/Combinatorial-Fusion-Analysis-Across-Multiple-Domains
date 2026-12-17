"""CHM-02: superconductor critical temperature (NIMS SuperCon database). 21,263 superconductors, 81 inputs computed from
the chemical formula (number of elements; mean, weighted mean, geometric means, entropy, range and spread of each of 8
element properties: atomic mass, first ionisation energy, atomic radius, density, electron affinity, fusion heat,
thermal conductivity, valence); predict the critical temperature (K).
6,093 rows have the same inputs as another (the same composition measured again): such rows stay on one side of every
split (as groups).
Measure: RMSE, as in Hamidieh (2018); R2 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/CHM-02_superconductor_critical_temperature/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/464/superconductivty+data.zip", "CHM-02"))
df = pd.read_csv(d / "train.csv")
y = df.pop("critical_temp").to_numpy()
same = df.groupby(list(df.columns), sort=False).ngroup().to_numpy()

rep = {m: holdout(df, y, "regression", m, ["rmse", "r2"], n=25, test_size=1 / 3) for m in ("xgb", "ridge")}
run_project(
    "CHM-02", "Superconductor critical temperature", df, y, "regression", "rmse", HERE, phase=2, extra=("r2",),
    groups=same,
    paper="Hamidieh K. (2018). A data-driven statistical model for predicting the critical temperature of a superconductor. "
          "Computational Materials Science 154, 346-354 (arXiv:1803.10260)",
    published={"Hamidieh 2018, 25 random 2/3-1/3 splits, out-of-sample: XGBoost (tuned) RMSE": 9.5, "... XGBoost R2": 0.92,
               "... multiple regression RMSE": 17.6, "... multiple regression R2": 0.74},
    reproduced={f"our {m}, 25 random 2/3-1/3 splits (their set-up; repeated compositions on both sides)": fmt(r)
                for m, r in rep.items()},
    notes=["The paper tuned XGBoost (750 trees, depth 16, learning rate 0.02); ours uses its standard settings.",
           "21,263 rows: one split."])

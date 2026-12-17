"""ENR-01: combined-cycle power-plant output. 9,568 hourly readings (2006-2011, full load), 4 inputs (ambient temperature,
exhaust vacuum, ambient pressure, relative humidity); predict the net electrical output (MW).
Measure: RMSE (MW); MAE and R2 also reported.
Run: .venv/bin/python -I projects/Others/ENR-01_combined_cycle_power_plant_output/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/294/combined+cycle+power+plant.zip", "ENR-01"))
df = pd.read_excel(d / "CCPP" / "Folds5x2_pp.xlsx", sheet_name="Sheet1")
df.columns = ["temperature", "exhaust_vacuum", "pressure", "humidity", "output_mw"]
y = df.pop("output_mw").to_numpy()

# their set-up: 5x2 cross-validation (five shuffles, two folds each); bagged trees are our random forest
runs = [kfold(df, y, "regression", "rf", ["mae", "rmse"], folds=2, seed=s) for s in range(5)]
rep = {m: float(np.mean([r[m]["mean"] for r in runs])) for m in ("mae", "rmse")}
run_project(
    "ENR-01", "Combined-cycle power-plant output", df, y, "regression", "rmse", HERE, extra=("mae", "r2"),
    paper="Tüfekci P. (2014). Prediction of full load electrical power output of a base load operated combined cycle power "
          "plant using machine learning methods. International Journal of Electrical Power & Energy Systems 60, 126-140 (5x2 CV)",
    published={"Tüfekci 2014, bagged REP trees (best of 15 methods), RMSE (MW), as quoted by later papers": 3.79,
               "Tüfekci 2014, bagged REP trees, MAE (MW): best single validation part, as quoted by later papers; mean of the "
               "validation parts 3.22": 2.82},
    reproduced={"our random forest, 5x2 cross-validation (their set-up): MAE, RMSE": f"{rep['mae']:.4f}, {rep['rmse']:.4f}"},
    notes=["The paper is behind a paywall; its numbers are quoted from later papers (arXiv:1808.03216 gives MAE 2.82 for the best "
           "validation part and 3.22 on average; a 2025 study gives RMSE 3.79).",
           "9,568 rows: one split, no extra splits (the rule is at most 5,000 rows)."])

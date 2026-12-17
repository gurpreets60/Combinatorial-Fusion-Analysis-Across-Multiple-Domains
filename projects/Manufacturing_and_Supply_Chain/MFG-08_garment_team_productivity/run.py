"""MFG-08: garment team productivity (a factory in Bangladesh, January-March 2015). 1,197 team-days, inputs: quarter of
the month, department (sewing or finishing), day, team, targeted productivity, standard minute value, work in progress,
overtime, incentive, idle time and idle workers, style changes, number of workers; predict the actual productivity (0-1).
Measure: MAE, as in Al Imran et al. (2019); RMSE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-08_garment_team_productivity/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip", "MFG-08"))
df = pd.read_csv(d / "garments_worker_productivity.csv").drop(columns="date")
df["department"] = df["department"].str.strip().replace({"sweing": "sewing"})
df["team"] = df["team"].astype(str)
df["wip"] = df["wip"].fillna(0)                  # finishing teams have no work in progress recorded
y = df.pop("actual_productivity").to_numpy()

rep = kfold(df, y, "regression", "mlp", ["mae"], folds=10, stratify=False)
run_project(
    "MFG-08", "Garment team productivity", df, y, "regression", "mae", HERE, phase=2, extra=("rmse",),
    paper="Al Imran A., Amin M.N., Islam Rifat M.R., Mehreen S. (2019). Deep neural network approach for predicting the "
          "productivity of garment employees. 6th International Conference on Control, Decision and Information "
          "Technologies (CoDIT 2019), 1402-1407",
    published={"Al Imran et al. 2019 (abstract): deep neural network, MAE": 0.086, "... their baseline": 0.15},
    reproduced={"our neural network, 10-fold cross-validation (their split is not given in the abstract)": fmt(rep)},
    notes=["The department name is cleaned ('sweing', 'finishing ' with a space).",
           "Work in progress is blank for every finishing team: set to 0.",
           "1,197 rows: small, so 10 extra splits."])

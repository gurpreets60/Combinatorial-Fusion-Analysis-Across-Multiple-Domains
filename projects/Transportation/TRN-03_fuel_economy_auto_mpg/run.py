"""TRN-03: fuel economy (Auto MPG, cars of 1970-1982). 398 cars, 7 inputs (cylinders, displacement, horsepower, weight,
acceleration, model year, origin: USA, Europe or Japan); predict miles per gallon.
Measure: MAE (mpg); RMSE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Transportation/TRN-03_fuel_economy_auto_mpg/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/9/auto+mpg.zip", "TRN-03"))
rows = [line.split("\t")[0].split() for line in open(d / "auto-mpg.data") if line.strip()]
df = pd.DataFrame(rows, columns=["mpg", "cylinders", "displacement", "horsepower", "weight", "acceleration", "model_year", "origin"])
df = df.replace("?", np.nan).astype(float)
df["origin"] = df["origin"].map({1: "USA", 2: "Europe", 3: "Japan"})
y = df.pop("mpg").to_numpy()

run_project(
    "TRN-03", "Fuel economy (Auto MPG)", df, y, "regression", "mae", HERE, phase=2, extra=("rmse",),
    paper="Quinlan J.R. (1993). Combining instance-based and model-based learning. Proceedings of the Tenth International "
          "Conference on Machine Learning (ICML 1993), 236-243",
    published={"Quinlan 1993: errors of instance-based, model-based and combined learners; no open copy of the numbers could be checked": "not checked"},
    notes=["Horsepower is missing for 6 cars: filled with the training median. The car's name is left out.",
           "398 rows: small, so 10 extra splits."])

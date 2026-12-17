"""ENR-03: appliance energy use of a low-energy house (Stambruges, Belgium, January-May 2016). 19,735 ten-minute readings,
inputs: lights (Wh), temperature and humidity in nine rooms and outside, weather-station pressure, wind, visibility and
dew point, seconds since midnight, weekday and weekend; predict the appliances' energy use (Wh).
Split: the paper's own 75/25 partition (its testing.csv in the authors' repository).
Measure: RMSE, as in the paper; R2 and MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENR-03_appliance_energy_use_in_a_house/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, official

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip", "ENR-03"))
df = pd.read_csv(d / "energydata_complete.csv")
test_dates = pd.read_csv(fetch("https://raw.githubusercontent.com/LuisM78/Appliances-energy-prediction-data/master/testing.csv",
                               "ENR-03", "testing.csv"), usecols=["date"])["date"]
test = np.flatnonzero(df["date"].isin(set(test_dates)).to_numpy())
when = pd.to_datetime(df.pop("date"))
df["NSM"] = when.dt.hour * 3600 + when.dt.minute * 60
df["weekend"] = (when.dt.weekday >= 5).astype(int)
df["weekday"] = when.dt.day_name()
y = df.pop("Appliances").to_numpy().astype(float)
X = df.drop(columns=["rv1", "rv2"])              # two random numbers the authors added to test variable selection

rep = {m: official(X, y, "regression", m, ["rmse", "r2", "mae"], test) for m in ("rf", "svr", "ridge", "xgb")}
run_project(
    "ENR-03", "Appliance energy use in a house", X, y, "regression", "rmse", HERE, phase=2, extra=("r2", "mae"),
    test_index=test, split_label="The paper's own 75/25 split (testing.csv in the authors' repository)",
    paper="Candanedo L.M., Feldheim V., Deramaix D. (2017). Data driven prediction models of energy use of appliances in a "
          "low-energy house. Energy and Buildings 140, 81-97",
    published={"Candanedo et al. 2017, test set, from the comments in the authors' published code: GBM RMSE": 66.65,
               "... GBM R2": 0.57, "... random forest RMSE": 68.48, "... random forest R2": 0.54, "... random forest MAE": 31.85,
               "... SVM (radial) RMSE": 70.74, "... SVM (radial) R2": 0.5152, "... SVM (radial) MAE": 31.36,
               "... linear model RMSE": 93.18, "... linear model R2": 0.16, "... linear model MAE": 51.97},
    reproduced={f"our {m}, the paper's split": fmt(r) for m, r in rep.items()},
    notes=["Source of the published numbers: 'Data driven models.R' in github.com/LuisM78/Appliances-energy-prediction-data "
           "(comments after each test command).",
           "Neighbouring ten-minute readings are alike and the paper's split is random, so test readings have close "
           "neighbours in training.",
           "Official split, so no extra splits."])

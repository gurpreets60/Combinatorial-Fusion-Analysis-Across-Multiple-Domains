"""MFG-07: steel-plant energy use (DAEWOO Steel, Gwangyang, 2018). 35,040 quarter-hours, inputs: lagging and leading
reactive power and power factors, time of day, weekday or weekend, day of the week, load type (light, medium, maximum);
predict the electricity used (kWh).
Left out: CO2 (tCO2). It is the energy use itself in other units (correlation 0.99, only 8 distinct values): with it the
task is reading the answer off a rounded copy.
Measure: RMSE; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-07_steel_plant_energy_consumption/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip", "MFG-07"))
df = pd.read_csv(d / "Steel_industry_data.csv")
df["month"] = pd.to_datetime(df.pop("date"), format="%d/%m/%Y %H:%M").dt.month
y = df.pop("Usage_kWh").to_numpy()

with_co2 = holdout(df, y, "regression", "xgb", ["rmse"], n=5)
run_project(
    "MFG-07", "Steel-plant energy consumption", df.drop(columns="CO2(tCO2)"), y, "regression", "rmse", HERE, phase=2,
    extra=("mae",),
    paper="Sathishkumar V E, Shin C., Cho Y. (2021). Efficient energy consumption prediction model for a data "
          "analytic-enabled industry building in a smart city. Building Research & Information 49(1), 127-143",
    published={"Sathishkumar et al. 2021 (abstract): CUBIST best of five models; its errors could not be checked": "not checked"},
    reproduced={"our XGBoost with CO2 among the inputs (as in the paper), 5 random 80/20 splits: RMSE": fmt(with_co2)},
    notes=["The paper keeps CO2 among the inputs; the reproduction line shows how much it gives away.",
           "35,040 rows: one split (random quarter-hours; neighbouring quarter-hours are alike)."])

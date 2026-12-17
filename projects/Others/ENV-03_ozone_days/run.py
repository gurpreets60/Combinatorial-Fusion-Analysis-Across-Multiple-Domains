"""ENV-03: ozone days (Houston, Galveston and Brazoria, 1998-2004). 2,534 days, 72 weather inputs (hourly wind speed and
temperature, their peaks and means, temperature, humidity, wind and height at 850, 700 and 500 hPa, K index, totals
index, sea-level pressure and its change, precipitation) plus the month; predict whether the eight-hour ozone peak
exceeds the limit (160 days, 6.3%).
Measure: AUC; F1 for ozone days also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENV-03_ozone_days/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/172/ozone+level+detection.zip", "ENV-03"))
names = (["date"] + [f"WSR{h}" for h in range(24)] + ["WSR_PK", "WSR_AV"] + [f"T{h}" for h in range(24)] + ["T_PK", "T_AV"]
         + [f"{v}{p}" for p in (85, 70, 50) for v in ("T", "RH", "U", "V", "HT")] + ["KI", "TT", "SLP", "SLP_", "Precp", "ozone"])
df = pd.read_csv(d / "eighthr.data", header=None, names=names, na_values="?")
df["month"] = pd.to_datetime(df.pop("date"), format="%m/%d/%Y").dt.month
y = df.pop("ozone").astype(int).to_numpy()

run_project(
    "ENV-03", "Ozone days (eight-hour peak)", df, y, "binary", "auc", HERE, phase=2, extra=("f1",),
    paper="Zhang K., Fan W. (2008). Forecasting skewed biased stochastic ozone days: analyses, solutions and beyond. "
          "Knowledge and Information Systems 14(3), 299-326",
    published={"Zhang & Fan 2008: results of their ensembles; no open copy of the numbers could be checked": "not checked"},
    notes=["8% of the values are missing; they get the training median.",
           "Days are split at random; neighbouring days have similar weather.",
           "2,534 rows and 160 ozone days: small, so 10 extra splits."])

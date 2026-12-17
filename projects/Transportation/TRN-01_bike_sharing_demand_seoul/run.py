"""TRN-01: bike-sharing demand (Seoul, December 2017 - November 2018). 8,760 hours, 13 inputs (hour, temperature,
humidity, wind, visibility, dew point, solar radiation, rain, snow, season, holiday, whether the system ran, plus the day
of the week and the month from the date); predict the number of bikes rented in the hour.
Measure: RMSE; R2 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Transportation/TRN-01_bike_sharing_demand_seoul/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip", "TRN-01"))
df = pd.read_csv(d / "SeoulBikeData.csv", encoding="latin-1")
date = pd.to_datetime(df.pop("Date"), format="%d/%m/%Y")
df["weekday"], df["month"] = date.dt.day_name(), date.dt.month
y = df.pop("Rented Bike Count").to_numpy(float)
df.columns = [c.split("(")[0].strip().lower().replace(" ", "_") for c in df.columns]

run_project(
    "TRN-01", "Bike-sharing demand (Seoul)", df, y, "regression", "rmse", HERE, phase=2, extra=("r2",),
    paper="Sathishkumar V E, Park J., Cho Y. (2020). Using data mining techniques for bike sharing demand prediction in "
          "metropolitan city. Computer Communications 153, 353-366",
    published={"Sathishkumar et al. 2020: RMSE and R2 of several regressors; no open copy of the numbers could be checked": "not checked"},
    notes=["On the 295 hours when the system did not run, the count is 0; those hours are kept (the 'functioning day' input "
           "tells the models).",
           "8,760 rows: one split (random hours, as in most uses of this file; neighbouring hours are alike)."])

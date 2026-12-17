"""ENV-02: Beijing PM2.5 (US Embassy, 2010-2014). 41,757 hours with a reading, inputs from the weather at Beijing
Capital Airport: dew point, temperature, pressure, wind direction, cumulated wind speed, cumulated hours of snow and of
rain, plus month, weekday and hour; predict the hourly PM2.5 concentration (microg/m3).
Split: time-ordered, 2010-2013 for training and 2014 for testing (no earlier PM2.5 readings among the inputs).
Measure: RMSE; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENV-02_beijing_pm2_5/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/381/beijing+pm2+5+data.zip", "ENV-02"))
df = pd.read_csv(d / "PRSA_data_2010.1.1-2014.12.31.csv").dropna(subset=["pm2.5"]).reset_index(drop=True)
df["weekday"] = pd.to_datetime(df[["year", "month", "day"]]).dt.weekday
y = df.pop("pm2.5").to_numpy()
test = np.flatnonzero(df["year"].to_numpy() == 2014)
X = df.drop(columns=["No", "year", "day"])        # the row number and the calendar position

run_project(
    "ENV-02", "Beijing PM2.5 from weather", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",), test_index=test,
    split_label="Time-ordered: 2010-2013 for training, 2014 for testing",
    paper="Liang X., Zou T., Guo B., Li S., Zhang H., Zhang S., Huang H., Chen S.X. (2015). Assessing Beijing's PM2.5 "
          "pollution: severity, weather impact, APEC and winter heating. Proceedings of the Royal Society A 471, 20150257",
    published={"Liang et al. 2015 adjust PM2.5 for weather in a statistical analysis; no prediction error to compare": "not comparable"},
    notes=["Without earlier PM2.5 readings this is the weather's share of the pollution, not a forecast.",
           "Time-ordered split, so no extra splits."])

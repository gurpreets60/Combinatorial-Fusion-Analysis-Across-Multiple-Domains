"""TRN-02: car-park occupancy (Birmingham, 30 car parks, October - December 2016). Readings about every half hour from
8:00 to 16:30; predict a car park's occupancy rate (occupied / capacity) at the next reading from the car park, its
capacity, the time of day, the day of the week and the rates now and at the two readings before.
Time order kept: the last 20% of the readings (about the final two weeks) are the test part.
Measure: RMSE of the rate; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Transportation/TRN-02_car_park_occupancy_birmingham/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/482/parking+birmingham.zip", "TRN-02"))
df = pd.read_csv(d / "dataset.csv", parse_dates=["LastUpdated"]).sort_values(["SystemCodeNumber", "LastUpdated"])
df["rate"] = df["Occupancy"] / df["Capacity"]
g = df.groupby("SystemCodeNumber")
gap = pd.Timedelta(minutes=45)
day = df["LastUpdated"].dt.date
for k in (1, 2):                                   # earlier readings, the same day and close in time
    t, r = g["LastUpdated"].shift(k), g["rate"].shift(k)
    df[f"rate_before_{k}"] = r.where((df["LastUpdated"] - t <= k * gap) & (t.dt.date == day))
t_next = g["LastUpdated"].shift(-1)
df["next_rate"] = g["rate"].shift(-1)
df = df[(t_next - df["LastUpdated"] <= gap) & (t_next.dt.date == day)].sort_values("LastUpdated").reset_index(drop=True)
X = pd.DataFrame({"car_park": df["SystemCodeNumber"], "capacity": df["Capacity"],
                  "time_of_day": df["LastUpdated"].dt.hour + df["LastUpdated"].dt.minute / 60,
                  "weekday": df["LastUpdated"].dt.day_name(), "rate_now": df["rate"],
                  "rate_before_1": df["rate_before_1"], "rate_before_2": df["rate_before_2"]})
y = df["next_rate"].to_numpy()
cut = int(round(len(y) * 0.8))
test = np.arange(cut, len(y))
persist = float(np.sqrt(np.mean((X["rate_now"].to_numpy()[test] - y[test]) ** 2)))
run_project(
    "TRN-02", "Car-park occupancy (Birmingham)", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",),
    test_index=test, split_label=f"Time order kept: readings up to {df['LastUpdated'].iloc[cut - 1]:%d %B} for training, the last 20% for testing",
    paper="Stolfi D.H., Alba E., Yao X. (2017). Predicting car park occupancy rates in smart cities. Smart Cities "
          "(Smart-CT 2017), Lecture Notes in Computer Science 10268, 107-117",
    published={"Stolfi et al. 2017: occupancy forecasts per car park; no open copy of the numbers could be checked": "not checked"},
    reproduced={"persistence (the next rate = the rate now) on the test part: RMSE": f"{persist:.4f}"},
    notes=["Built here: one row per reading that has a next reading within 45 minutes on the same day.",
           "Some car parks report more cars than places (rates above 1); kept as recorded.",
           "Time-ordered split, so no extra splits."])

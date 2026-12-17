"""ENV-01: benzene from low-cost gas sensors (a roadside station in an Italian city, March 2004 - April 2005). 8,991
hours with a reference reading, inputs: five metal-oxide sensor responses, temperature, relative and absolute
humidity; predict the true benzene level (microg/m3) measured by the reference analyser (a sensor-calibration task).
Left out: the other reference analysers (CO, NMHC, NOx, NO2): a low-cost device would not have them.
Split: time-ordered, the last 20% of hours for testing (sensors drift).
Measure: MAE; RMSE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENV-01_benzene_from_low_cost_gas_sensors/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/360/air+quality.zip", "ENV-01"))
df = pd.read_csv(d / "AirQualityUCI.csv", sep=";", decimal=",").dropna(axis=1, how="all").dropna(how="all")
df = df.replace(-200, np.nan).dropna(subset=["C6H6(GT)"]).reset_index(drop=True)
df["hour"] = df["Time"].str[:2].astype(int)
y = df.pop("C6H6(GT)").to_numpy()
X = df[["PT08.S1(CO)", "PT08.S2(NMHC)", "PT08.S3(NOx)", "PT08.S4(NO2)", "PT08.S5(O3)", "T", "RH", "AH", "hour"]]
test = np.arange(int(round(0.8 * len(y))), len(y))

run_project(
    "ENV-01", "Benzene from low-cost gas sensors", X, y, "regression", "mae", HERE, phase=2, extra=("rmse",),
    test_index=test, split_label="Time-ordered: the first 80% of hours for training, the last 20% for testing",
    paper="De Vito S., Massera E., Piga M., Martinotto L., Di Francia G. (2008). On field calibration of an electronic nose "
          "for benzene estimation in an urban pollution monitoring scenario. Sensors and Actuators B: Chemical 129(2), 750-757",
    published={"De Vito et al. 2008: neural-network calibration errors; no open copy of the numbers could be checked": "not checked"},
    notes=["Missing readings are coded -200 in the file; hours without a reference benzene reading are dropped.",
           "Time-ordered split, so no extra splits."])

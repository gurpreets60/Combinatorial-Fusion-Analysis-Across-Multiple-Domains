"""MFG-06: gas-turbine NOx emissions (a power plant in north-western Turkey, 2011-2015). 36,733 hours, 9 inputs (ambient
temperature, pressure and humidity, air-filter pressure drop, exhaust pressure, turbine inlet and after temperatures,
compressor discharge pressure, energy yield); predict the hourly NOx emission (mg/m3).
The authors' protocol: the first three years (2011-2013) for training, the last two (2014-2015) for testing.
Measure: MAE; R2 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-06_gas_turbine_nox_emissions/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/551/gas+turbine+co+and+nox+emission+data+set.zip", "MFG-06"))
parts = [pd.read_csv(d / f"gt_{yr}.csv").assign(year=yr) for yr in range(2011, 2016)]
df = pd.concat(parts, ignore_index=True)
y = df.pop("NOX").to_numpy()
year = df.pop("year").to_numpy()
X = df.drop(columns="CO")                         # the other target
test = np.flatnonzero(year >= 2014)

run_project(
    "MFG-06", "Gas-turbine NOx emissions", X, y, "regression", "mae", HERE, phase=2, extra=("r2",),
    test_index=test, split_label="The authors' protocol (2011-2013 for training, 2014-2015 for testing)",
    paper="Kaya H., Tüfekci P., Uzun E. (2019). Predicting CO and NOx emissions from gas turbines: novel data and a benchmark "
          "PEMS. Turkish Journal of Electrical Engineering & Computer Sciences 27(6), 4783-4796",
    published={"Kaya et al. 2019: benchmark MAE and R2 on 2014-2015; the paper is open, but its PDF could not be downloaded by script, so the numbers were not checked": "not checked"},
    notes=["CO, the data set's second target, is left out of the inputs.",
           "The test years come after the training years, so drift in the turbine shows up as error.",
           "Fixed split, so no extra splits."])

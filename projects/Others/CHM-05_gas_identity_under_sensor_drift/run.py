"""CHM-05: gas identity under sensor drift (UCSD, January 2008 - February 2011). 13,910 exposures of an array of 16
metal-oxide sensors to one of six gases (ethanol, ethylene, ammonia, acetaldehyde, acetone, toluene) at various
concentrations; 128 inputs (8 features of each sensor's response: steady-state change, normalised change, and rising and
decaying transients); predict the gas.
Split: by time, as in the paper: batches 1-9 (the first 30 months) for training, batch 10 (months 31-36, recorded after
the sensors had been switched off for five months) for testing.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/CHM-05_gas_identity_under_sensor_drift/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/224/gas+sensor+array+drift+dataset.zip", "CHM-05"))
rows, labels, batch = [], [], []
for b in range(1, 11):
    for line in open(d / "Dataset" / f"batch{b}.dat"):
        f = line.split()
        labels.append(int(f[0].split(";")[0]) - 1)
        rows.append([float(v.split(":")[1]) for v in f[1:]])
        batch.append(b)
X = pd.DataFrame(np.array(rows), columns=[f"s{i // 8 + 1}_f{i % 8 + 1}" for i in range(128)])
y, batch = np.array(labels), np.array(batch)
test = np.flatnonzero(batch == 10)

run_project(
    "CHM-05", "Gas identity under sensor drift", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    test_index=test, split_label="By time: batches 1-9 for training, batch 10 for testing",
    class_names=["ethanol", "ethylene", "ammonia", "acetaldehyde", "acetone", "toluene"],
    paper="Vergara A., Vembu S., Ayhan T., Ryan M.A., Homer M.L., Huerta R. (2012). Chemical gas sensor drift compensation "
          "using classifier ensembles. Sensors and Actuators B: Chemical 166-167, 320-329",
    published={"Vergara et al. 2012: weighted SVM ensembles trained batch by batch; no open copy of the numbers could be checked": "not checked"},
    notes=["The concentration (the second number on each line, when present) is not used.",
           "Time-ordered split, so no extra splits."])

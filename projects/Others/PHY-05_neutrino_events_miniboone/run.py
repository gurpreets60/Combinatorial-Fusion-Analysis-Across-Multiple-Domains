"""PHY-05: neutrino events (MiniBooNE particle identification, Monte Carlo). 129,596 simulated events, 50 particle-ID
variables from the reconstruction; predict whether the event is an electron-neutrino signal (36,499 of the file) or
background.
Left out: 468 events whose 50 variables are all -999 (the reconstruction failed).
Measure: AUC; average precision also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/PHY-05_neutrino_events_miniboone/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/199/miniboone+particle+identification.zip", "PHY-05"))
path = d / "MiniBooNE_PID.txt"
n_signal = int(open(path).readline().split()[0])
df = pd.read_csv(path, sep=r"\s+", header=None, skiprows=1)
df.columns = [f"v{c + 1}" for c in df.columns]
y = (np.arange(len(df)) < n_signal).astype(int)  # the file lists the signal events first
ok = ~(df == -999).all(axis=1).to_numpy()
df, y = df[ok].reset_index(drop=True), y[ok]

run_project(
    "PHY-05", "Neutrino events (MiniBooNE)", df, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Roe B.P., Yang H.J., Zhu J., Liu Y., Stancu I., McGregor G. (2005). Boosted decision trees as an alternative to "
          "artificial neural networks for particle identification. Nuclear Instruments and Methods in Physics Research A "
          "543(2-3), 577-584 (arXiv:physics/0408124)",
    published={"Roe et al. 2005 compare background kept at fixed signal efficiency, in figures; no single number to compare": "not comparable"},
    notes=["129,596 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

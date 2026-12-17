"""MFG-04: semiconductor pass/fail (SECOM). 1,567 production runs, 590 anonymised process signals (4.5% missing; 116
never change); predict whether the lot fails the in-house line test (104 failures).
Measure: balanced accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-04_semiconductor_pass_fail_secom/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/179/secom.zip", "MFG-04"))
X = pd.read_csv(d / "secom.data", sep=" ", header=None)
X.columns = [f"s{c + 1}" for c in X.columns]
y = (pd.read_csv(d / "secom_labels.data", sep=" ", header=None)[0] == 1).astype(int).to_numpy()
X = X.loc[:, X.nunique() > 1]                      # signals that never change carry nothing

run_project(
    "MFG-04", "Semiconductor pass/fail (SECOM)", X, y, "binary", "balanced_accuracy", HERE, phase=2, extra=("auc",),
    paper="Munirathinam S., Ramadoss B. (2016). Predictive models for equipment fault detection in the semiconductor "
          "manufacturing process. IACSIT International Journal of Engineering and Technology 8(4), 273-285",
    published={"Munirathinam & Ramadoss 2016: several classifiers after feature selection; no open copy of the numbers could be checked": "not checked"},
    notes=["The 116 signals that never change are left out; missing values get the training median.",
           "1,567 rows and 104 failures: small, so 10 extra splits."])

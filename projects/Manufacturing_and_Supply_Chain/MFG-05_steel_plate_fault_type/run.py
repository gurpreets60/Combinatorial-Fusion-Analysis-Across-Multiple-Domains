"""MFG-05: steel-plate fault type (Semeion). 1,941 plates, 27 inputs (position and size of the fault, perimeters,
luminosity, conveyer length, steel type, thickness, shape indices); predict the fault: pastry (158), Z scratch (190),
K scratch (391), stains (72), dirtiness (55), bumps (402) or other (673).
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-05_steel_plate_fault_type/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/198/steel+plates+faults.zip", "MFG-05"))
names = open(d / "Faults27x7_var").read().split()
df = pd.read_csv(d / "Faults.NNA", sep=r"\s+", header=None, names=names)
faults = names[27:]
y = df[faults].to_numpy().argmax(1)
X = df[names[:27]]

run_project(
    "MFG-05", "Steel-plate fault type", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=[f.replace("_", " ").lower() for f in faults],
    paper="Tian Y., Fu M., Wu F. (2015). Steel plates fault diagnosis on the basis of support vector machines. "
          "Neurocomputing 151, 296-303",
    published={"Tian et al. 2015: SVM accuracy; no open copy of the numbers could be checked": "not checked"},
    notes=["1,941 rows: small, so 10 extra splits."])

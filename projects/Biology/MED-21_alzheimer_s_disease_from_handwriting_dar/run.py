"""MED-21: Alzheimer's disease from handwriting (DARWIN). 174 people (89 with Alzheimer's, 85 healthy) each wrote 25
tasks on a tablet; 18 features per task (time in the air and on paper, speed, acceleration, jerk, pressure, ...), 450
inputs; predict Alzheimer's.
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-21_alzheimer_s_disease_from_handwriting_dar/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/732/darwin.zip", "MED-21"))
df = pd.read_csv(d / "data.csv")
y = (df.pop("class") == "P").astype(int).to_numpy()
X = df.drop(columns="ID")

run_project(
    "MED-21", "Alzheimer's disease from handwriting (DARWIN)", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Cilia N.D., De Gregorio G., De Stefano C., Fontanella F., Marcelli A., Parziale A. (2022). Diagnosing "
          "Alzheimer's disease from on-line handwriting: a novel dataset and performance benchmarking. Engineering "
          "Applications of Artificial Intelligence 111, 104822",
    published={"Cilia et al. 2022: per-task and combined benchmarks; no open copy of its numbers could be checked": "not checked"},
    notes=["450 inputs for 174 people: more inputs than people.",
           "174 rows: small, so 10 extra splits."])

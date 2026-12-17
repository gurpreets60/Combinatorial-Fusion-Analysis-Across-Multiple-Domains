"""MED-18: diabetic retinopathy screening (Messidor images, Debrecen features). 1,151 retina images, 19 features from image
analysis (quality, pre-screening, microaneurysm counts at six confidence levels, exudate measures, macula and optic-disc
distance, optic-disc diameter, an AM/FM classification); predict signs of diabetic retinopathy (611).
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-18_diabetic_retinopathy_screening_debrecen/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/329/diabetic+retinopathy+debrecen.zip", "MED-18"))
df = pd.DataFrame(arff.loadarff(d / "messidor_features.arff")[0])
y = df.pop("Class").str.decode("utf-8").astype(int).to_numpy()

run_project(
    "MED-18", "Diabetic retinopathy screening (Debrecen)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Antal B., Hajdu A. (2014). An ensemble-based system for automatic screening of diabetic retinopathy. "
          "Knowledge-Based Systems 60, 20-27",
    published={"Antal & Hajdu 2014: an ensemble of classifiers on these features; no open copy of its numbers could be checked": "not checked"},
    notes=["1,151 rows: small, so 10 extra splits."])

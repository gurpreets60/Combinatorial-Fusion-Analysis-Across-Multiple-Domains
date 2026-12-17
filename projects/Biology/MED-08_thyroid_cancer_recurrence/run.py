"""MED-08: thyroid-cancer recurrence (differentiated thyroid cancer, Iran, 15-year cohort). 383 patients, 16 clinical and
pathological inputs (age, sex, smoking, radiotherapy history, thyroid function, examination, adenopathy, pathology,
focality, risk, T, N, M, stage, response to treatment); predict recurrence (108 recurred).
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-08_thyroid_cancer_recurrence/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/915/differentiated+thyroid+cancer+recurrence.zip", "MED-08"))
df = pd.read_csv(d / "Thyroid_Diff.csv")
y = (df.pop("Recurred") == "Yes").astype(int).to_numpy()

run_project(
    "MED-08", "Thyroid-cancer recurrence", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Borzooei S., Briganti G., Golparian M., Lechien J.R., Tarokhian A. (2024). Machine learning for risk stratification "
          "of thyroid cancer patients: a 15-year cohort study. European Archives of Oto-Rhino-Laryngology 281, 2095-2104",
    published={"Borzooei et al. 2024: several classifiers on the same 383 patients; no open copy of its numbers could be checked": "not checked"},
    notes=["Every input but age is a category (one-hot encoded).",
           "'Response' (to the first treatment) is measured after treatment; it is kept, as in the data set and the paper, "
           "but it makes this a follow-up prediction rather than one at diagnosis.",
           "383 rows: small, so 10 extra splits."])

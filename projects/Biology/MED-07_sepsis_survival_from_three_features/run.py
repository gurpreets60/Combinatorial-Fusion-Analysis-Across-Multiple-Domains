"""MED-07: sepsis survival from three features (Norway, 2011-2012 hospital records). 110,204 sepsis admissions, 3 inputs (age,
sex, number of the septic episode); predict survival to discharge (92.6% survive).
Measure: precision-recall AUC (average precision) with survival as the positive class, as in Chicco & Jurman (2020);
ROC AUC and MCC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-07_sepsis_survival_from_three_features/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(unzip(fetch("https://archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical+records.zip", "MED-07"))
          / "s41598-020-73558-3_sepsis_survival_dataset.zip")
df = pd.read_csv(d / "s41598-020-73558-3_sepsis_survival_primary_cohort.csv")
y = df.pop("hospital_outcome_1alive_0dead").to_numpy()
df.columns = ["age", "female", "episode"]

run_project(
    "MED-07", "Sepsis survival from three features", df, y, "binary", "ap", HERE, phase=2, extra=("auc", "mcc"),
    paper="Chicco D., Jurman G. (2020). Survival prediction of patients with sepsis from age, sex, and septic episode number "
          "alone. Scientific Reports 10, 17156",
    published={"Chicco & Jurman 2020 (abstract): top PR AUC on the primary cohort": 0.966},
    notes=["The primary cohort (110,204 admissions) is used; the paper's smaller study cohort and Korean validation cohort are "
           "not.",
           "With 92.6% survivors, a model without skill already has PR AUC 0.926 (survival positive); the report gives that "
           "level on the test part.",
           "110,204 rows: the SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

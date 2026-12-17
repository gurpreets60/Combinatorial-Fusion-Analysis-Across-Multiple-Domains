"""MED-26: Indian liver patients (ILPD, Andhra Pradesh). 583 people, 10 inputs (age, sex, total and direct bilirubin,
alkaline phosphatase, ALT, AST, total protein, albumin, albumin/globulin ratio); predict liver disease (416).
Measure: accuracy, as in Straw & Wu (2022); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-26_indian_liver_patients_ilpd/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip", "MED-26"))
df = pd.read_csv(d / "Indian Liver Patient Dataset (ILPD).csv", header=None,
                 names=["age", "sex", "TB", "DB", "ALP", "ALT", "AST", "TP", "ALB", "AG_ratio", "selector"])
y = (df.pop("selector") == 1).astype(int).to_numpy()

# their set-up (experiment 1): 100 random 70/30 splits of the original rows
rep = {m: holdout(df, y, "binary", m, ["accuracy"], n=100, test_size=0.3) for m in ("lr", "svm")}
run_project(
    "MED-26", "Indian liver patients (ILPD)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Straw I., Wu H. (2022). Investigating for bias in healthcare algorithms: a sex-stratified analysis of supervised "
          "machine learning models in liver disease prediction. BMJ Health & Care Informatics 29, e100457 (the data: "
          "Ramana B.V., Babu M.S.P., Venkateswarlu N.B. (2011), International Journal of Database Management Systems 3(2), 101-114)",
    published={"Straw & Wu 2022 (abstract): published models reproduced, 100 random 70/30 splits, accuracy of logistic regression": 0.7131,
               "... of the SVM": 0.7940},
    reproduced={f"our {m}, 100 random 70/30 splits (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["71% of the people have liver disease, so always saying 'disease' scores 0.71.",
           "Straw & Wu also balanced the classes with SMOTE for some experiments and tuned each model; the paper's text "
           "does not make clear whether experiment 1 used the oversampled rows. Our models are not tuned and see the "
           "original rows only.",
           "Their sex-stratified analysis is not repeated here.",
           "583 rows: small, so 10 extra splits."])

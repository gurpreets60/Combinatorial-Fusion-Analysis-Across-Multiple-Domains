"""EDU-02: university dropout and academic success (Polytechnic of Portalegre, Portugal). 4,424 students, 36 inputs known at
enrolment and after the first two semesters (background, grades, units approved, economy); predict the outcome at the
normal end of the degree: dropout, still enrolled, or graduate.
Measure: macro F1 (three uneven classes); accuracy and MCC also reported.
Run: .venv/bin/python -I projects/Others/EDU-02_university_dropout_and_academic_success/run.py   (add --quick to skip the repeated splits)"""
import sys
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/697/predict+students+dropout+and+academic+success.zip", "EDU-02"))
df = pd.read_csv(d / "data.csv", sep=";")
df.columns = [c.strip() for c in df.columns]
classes = ["Dropout", "Enrolled", "Graduate"]
y = df.pop("Target").map({c: i for i, c in enumerate(classes)}).to_numpy()
codes = ["Marital status", "Application mode", "Course", "Previous qualification", "Nacionality", "Mother's qualification",
         "Father's qualification", "Mother's occupation", "Father's occupation"]
df[codes] = df[codes].astype(str)          # category codes, not quantities (one column per common level)

quick = "--quick" in sys.argv
rep = None if quick else kfold(df, y, "multiclass", "xgb", ["macro_f1", "accuracy"], folds=10)
run_project(
    "EDU-02", "University dropout and academic success", df, y, "multiclass", "macro_f1", HERE, extra=("accuracy", "mcc"),
    class_names=classes,
    paper="Martins M.V., Tolledo D., Machado J., Baptista L.M.T., Realinho V. (2021). Early prediction of student's performance "
          "in higher education: a case study. Trends and Applications in Information Systems and Technologies (WorldCIST 2021), "
          "Advances in Intelligent Systems and Computing 1365, 166-175",
    published={"Martins et al. 2021: the data set's first study (boosting and other classifiers, F1 per class); no open copy of "
               "its numbers could be checked": "not checked"},
    reproduced=None if quick else {"our XGBoost, 10-fold cross-validation": fmt(rep)},
    repeats=0 if quick else None,
    notes=["Category codes (marital status, application mode, course, previous qualification, nationality, parents' "
           "qualifications and occupations) are one-hot encoded for the levels seen in at least 1% of the training rows.",
           "The paper is behind Springer's paywall and no open copy of its results could be checked."])

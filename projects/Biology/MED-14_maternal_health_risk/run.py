"""MED-14: maternal health risk (rural Bangladesh, IoT monitoring). 1,014 records, 6 inputs (age, systolic and diastolic
blood pressure, blood sugar, body temperature, heart rate); predict the risk level: low, mid or high.
Measure: accuracy; macro F1 also reported.
Only 452 of the 1,014 rows are distinct: identical rows are kept on the same side of every split (as groups), so a test
row never has an exact copy in training.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-14_maternal_health_risk/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/863/maternal+health+risk.zip", "MED-14"))
df = pd.read_csv(d / "Maternal Health Risk Data Set.csv")
classes = ["low risk", "mid risk", "high risk"]
same = df.groupby(list(df.columns), sort=False).ngroup().to_numpy()      # one id per distinct row
y = df.pop("RiskLevel").map({c: i for i, c in enumerate(classes)}).to_numpy()

rep = kfold(df, y, "multiclass", "xgb", ["accuracy"], folds=10)          # rows split at random, as most papers do
run_project(
    "MED-14", "Maternal health risk", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    groups=same, class_names=classes,
    paper="Ahmed M., Kashem M.A., Rahman M., Khatun S. (2020). Review and analysis of risk factor of maternal health in remote "
          "area using the Internet of Things (IoT). InECCE2019, Lecture Notes in Electrical Engineering 632, 357-365",
    published={"Ahmed et al. 2020: no open copy of its numbers could be checked": "not checked"},
    reproduced={"our XGBoost, 10-fold cross-validation with rows split at random (copies on both sides)": fmt(rep)},
    notes=["562 rows are exact copies of others. Splitting rows at random puts copies on both sides and overstates accuracy; "
           "here every copy of a row stays on one side. The reproduction above splits rows at random, to show the difference.",
           "1,014 rows: small, so 10 extra splits."])

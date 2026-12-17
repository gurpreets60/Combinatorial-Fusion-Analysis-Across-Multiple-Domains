"""MED-01: heart-failure survival. 299 patients (Faisalabad, 2015), 11 clinical inputs; predict death during follow-up.
Measure: MCC, the headline of Chicco & Jurman (2020); AUC, F1 and accuracy also reported.
Run: .venv/bin/python -I projects/Biology/MED-01_heart_failure_survival/run.py   (add --quick to skip the repeated splits)"""
import sys
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/519/heart+failure+clinical+records.zip", "MED-01"))
df = pd.read_csv(d / "heart_failure_clinical_records_dataset.csv")
y = df.pop("DEATH_EVENT").to_numpy()
df = df.drop(columns="time")        # the follow-up period: short follow-up partly records the death itself (the paper's Table 4 leaves it out)

quick = "--quick" in sys.argv
# reproduce first: the paper's set-up (100 random 80/20 splits, random forest, labels at probability 0.5)
rep = None if quick else holdout(df, y, "binary", "rf", ["mcc", "f1", "accuracy", "auc"], n=100)
run_project(
    "MED-01", "Heart-failure survival", df, y, "binary", "mcc", HERE, extra=("auc", "f1", "accuracy"),
    paper="Chicco D., Jurman G. (2020). Machine learning can predict survival of patients with heart failure from serum creatinine "
          "and ejection fraction alone. BMC Medical Informatics and Decision Making 20, 16 (Table 4: all clinical features, mean of 100 executions)",
    published={"Chicco & Jurman 2020, random forests (best of ten methods): MCC": 0.384, "... F1": 0.547, "... accuracy": 0.740, "... ROC AUC": 0.800,
               "Chicco & Jurman 2020, gradient boosting: MCC": 0.367, "Chicco & Jurman 2020, decision tree: MCC": 0.376},
    reproduced=None if quick else {"our random forest, 100 random 80/20 splits (their set-up)": fmt(rep)},
    repeats=0 if quick else None,
    notes=["The follow-up period (`time`) is left out, as in the paper's main table: patients who died were followed for less time, "
           "so it carries the answer. The paper's Table 11 adds it back.",
           "MCC needs a cut on the fused score: the cut that maximises MCC on the training part (out of fold). The paper labels at "
           "probability 0.5, as our reproduction does.",
           "The paper averages 100 random 80/20 splits of 60 test patients; our main result is one split (60 test patients) "
           "plus 10 extra splits."])

"""MFG-01: machine failure (AI4I 2020, a synthetic data set modelled on a real milling process). 10,000 process records,
6 inputs (product quality type, air and process temperature, rotational speed, torque, tool wear); predict a machine failure
(339 failures, 3.4%).
Measure: AUC; average precision (suited to rare failures), F1 and accuracy also reported.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-01_machine_failure_ai4i_2020/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip", "MFG-01"))
df = pd.read_csv(d / "ai4i2020.csv")
y = df.pop("Machine failure").to_numpy()
df = df.drop(columns=["UDI", "Product ID", "TWF", "HDF", "PWF", "OSF", "RNF"])   # ids, and the five failure modes (they are the answer)

rep = kfold(df, y, "binary", "rf", ["accuracy", "f1", "auc"], folds=10)
run_project(
    "MFG-01", "Machine failure (AI4I 2020)", df, y, "binary", "auc", HERE, extra=("ap", "f1", "accuracy"),
    paper="Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third "
          "International Conference on Artificial Intelligence for Industries (AI4I), 69-74",
    published={"Matzka 2020: introduces the data set and an explainable model; no open copy of its numbers could be checked": "not checked"},
    reproduced={"our random forest, 10-fold cross-validation": fmt(rep)},
    notes=["The five failure-mode columns (tool wear, heat dissipation, power, overstrain, random) are left out: machine failure "
           "is defined as any of them, so they carry the answer.",
           "339 failures: the data set counts as small (at most 500 items in the rarer class), so it gets 10 extra splits.",
           "The paper is behind IEEE's paywall and no open copy of its results could be checked."])

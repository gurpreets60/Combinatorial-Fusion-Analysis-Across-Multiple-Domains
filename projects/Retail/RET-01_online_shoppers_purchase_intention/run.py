"""RET-01: online shoppers' purchase intention. 12,330 sessions of an online store over a year, 17 inputs (pages visited
of three kinds and time on each, bounce and exit rates, page values, closeness to a special day, month, operating system,
browser, region, traffic source, visitor type, weekend); predict whether the session ends in a purchase (1,908).
Measure: F1 for a purchase (15% of sessions); accuracy and AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Retail/RET-01_online_shoppers_purchase_intention/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip", "RET-01"))
df = pd.read_csv(d / "online_shoppers_intention.csv")
y = df.pop("Revenue").astype(int).to_numpy()
for c in ("OperatingSystems", "Browser", "Region", "TrafficType"):
    df[c] = df[c].astype(str)                      # codes, not amounts

run_project(
    "RET-01", "Online shoppers' purchase intention", df, y, "binary", "f1", HERE, phase=2, extra=("accuracy", "auc"),
    paper="Sakar C.O., Polat S.O., Katircioglu M., Kastro Y. (2019). Real-time prediction of online shoppers' purchasing "
          "intention using multilayer perceptron and LSTM recurrent neural networks. Neural Computing and Applications 31, 6893-6908",
    published={"Sakar et al. 2019: accuracy and F1 of their MLP and LSTM; no open copy of the numbers could be checked": "not checked"},
    notes=["Operating system, browser, region and traffic type are codes: treated as categories.",
           "12,330 rows: one split."])

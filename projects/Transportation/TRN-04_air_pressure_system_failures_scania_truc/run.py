"""TRN-04: air-pressure system failures in Scania trucks (IDA 2016 industrial challenge). 76,000 trucks, 170 anonymised
operational counters and histogram bins; predict whether a failure is in the air-pressure system. Official split: 60,000
training trucks (1,000 such failures), 16,000 test trucks (375).
Measure: the challenge's cost, 10 for each false alarm (a needless check) and 500 for each missed failure, given here per
truck (the challenge's total = 16,000 x this on the test part); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Transportation/TRN-04_air_pressure_system_failures_scania_truc/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/421/aps+failure+at+scania+trucks.zip", "TRN-04"))


def part(f):
    skip = next(i for i, line in enumerate(open(f)) if line.startswith("class,"))   # a licence text comes first
    return pd.read_csv(f, skiprows=skip, na_values="na")


a, b = part(d / "aps_failure_training_set.csv"), part(d / "aps_failure_test_set.csv")
df = pd.concat([a, b], ignore_index=True)
y = (df.pop("class") == "pos").astype(int).to_numpy()
test = np.arange(len(a), len(df))
P, N = int(y[test].sum()), int(len(test) - y[test].sum())
run_project(
    "TRN-04", "Air-pressure system failures (Scania trucks)", df, y, "binary", "aps_cost", HERE, phase=2, extra=("auc",),
    test_index=test, split_label="The challenge's official split (60,000 training trucks, 16,000 test trucks)",
    paper="Gondek C., Hafner D., Sampson O.R. (2016). Prediction of failures in the air pressure system of Scania trucks "
          "using a random forest and feature engineering. Advances in Intelligent Data Analysis XV (IDA 2016), Lecture "
          "Notes in Computer Science 9897, 398-402",
    published={"Gondek et al. 2016 and the challenge's ranking: total cost on these 16,000 test trucks; the numbers could not be checked here": "not checked",
               "for scale, on the test part: calling no truck faulty costs (per truck)": f"{500 * P / len(test):.4f} (total {500 * P:,})",
               "... calling every truck faulty costs (per truck)": f"{10 * N / len(test):.4f} (total {10 * N:,})"},
    notes=["The cut that turns scores into 'check this truck' is the one with the lowest cost on the training part's "
           "out-of-fold scores, for each model and each combination.",
           "Missing counters (8% of values) get the training median.",
           "Official split, so no extra splits."])

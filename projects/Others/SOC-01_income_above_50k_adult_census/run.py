"""SOC-01: income above $50K (Adult; the 1994 US Census). 45,222 people with no unknown values, 14 inputs (age, work
class, census weight, education and its years, marital status, occupation, relationship, race, sex, capital gain and
loss, hours per week, native country); predict whether the person earns more than $50,000 a year.
Split: the official training file (30,162 after removing unknowns) and test file (15,060), as in the data set's notes.
Measure: accuracy (1 - the error rates in the notes); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SOC-01_income_above_50k_adult_census/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, official

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/2/adult.zip", "SOC-01"))
cols = ["age", "workclass", "fnlwgt", "education", "education_num", "marital_status", "occupation", "relationship", "race",
        "sex", "capital_gain", "capital_loss", "hours_per_week", "native_country", "income"]
read = lambda f, skip: pd.read_csv(d / f, header=None, names=cols, skipinitialspace=True, na_values="?", skiprows=skip).dropna()
a, b = read("adult.data", 0), read("adult.test", 1)
df = pd.concat([a, b], ignore_index=True)
y = df.pop("income").str.rstrip(".").eq(">50K").astype(int).to_numpy()
test = np.arange(len(a), len(df))

rep = {m: official(df, y, "binary", m, ["accuracy"], test) for m in ("nb", "tree", "knn")}
run_project(
    "SOC-01", "Income above $50K (Adult census)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), test_index=test,
    split_label="The official training and test files (rows with unknown values removed, as in the notes)",
    paper="Kohavi R. (1996). Scaling up the accuracy of naive-Bayes classifiers: a decision-tree hybrid. Proceedings of the "
          "Second International Conference on Knowledge Discovery and Data Mining (KDD-96), 202-207",
    published={"adult.names (the data set's notes), official split, unknowns removed, MLC++ defaults: accuracy of NBTree": 0.8590,
               "... FSS naive Bayes": 0.8595, "... C4.5": 0.8446, "... naive Bayes": 0.8388, "... 1 nearest neighbour": 0.7858,
               "... 3 nearest neighbours": 0.7965},
    reproduced={f"our {m}, the official split": fmt(r) for m, r in rep.items()},
    notes=["Our naive Bayes is Gaussian on scaled inputs; MLC++'s discretised the numbers first.",
           "Official split, so no extra splits."])

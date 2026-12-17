"""CHM-01: concrete compressive strength. 1,030 concrete samples, 8 inputs (seven mixture amounts in kg per cubic metre, and
age in days); predict compressive strength (MPa). The first regression project.
Measure: RMSE (MPa); R2 and MAE also reported.
Run: .venv/bin/python -I projects/Others/CHM-01_concrete_compressive_strength/run.py   (add --quick to skip the repeated splits)"""
import sys
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/165/concrete+compressive+strength.zip", "CHM-01"))
df = pd.read_excel(d / "Concrete_Data.xls")
df.columns = ["cement", "slag", "fly_ash", "water", "superplasticizer", "coarse_aggregate", "fine_aggregate", "age_days", "strength"]
y = df.pop("strength").to_numpy()

quick = "--quick" in sys.argv
rep = None if quick else kfold(df, y, "regression", "mlp", ["rmse", "r2", "mae"], folds=4)
run_project(
    "CHM-01", "Concrete compressive strength", df, y, "regression", "rmse", HERE, extra=("r2", "mae"),
    paper="Yeh I-C. (1998). Modeling of strength of high-performance concrete using artificial neural networks. "
          "Cement and Concrete Research 28(12), 1797-1808",
    published={"Yeh 1998: a neural network fits strength better than a regression model (R2 is the paper's measure)": "not checked"},
    reproduced=None if quick else {"our neural network, 4-fold cross-validation": fmt(rep)},
    repeats=0 if quick else None,
    notes=["The paper is behind a paywall and no open copy of its results could be checked, so no number of theirs is quoted. "
           "The reproduction uses a neural network in 4-fold cross-validation, a common set-up for this data set.",
           "Regression: every fused score goes through a straight line to MPa fitted on the training part (out of fold), "
           "as the thesis did for age; the chance level is the RMSE of predicting the training mean."])

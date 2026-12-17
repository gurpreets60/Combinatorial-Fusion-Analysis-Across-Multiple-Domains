"""FIN-03: credit-card approval (Australian; Quinlan's credit screening file). 690 applications, 15 anonymised attributes
(9 categories, 6 numbers; 37 applications have a missing value); predict approval (307 approved).
Measure: accuracy, as in the lab's CFA paper (Wu et al. 2025); AUC (Lessmann et al. 2015) and MCC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-03_credit_card_approval_australian_quinlan/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, nx2

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/27/credit+approval.zip", "FIN-03"))
df = pd.read_csv(d / "crx.data", header=None, na_values="?")
df.columns = [f"A{i}" for i in range(1, 17)]
y = (df.pop("A16") == "+").astype(int).to_numpy()

rep = nx2(df, y, "binary", "lr", ["auc", "accuracy"], n=10)        # Lessmann et al.'s set-up: 10 x 2-fold CV
run_project(
    "FIN-03", "Credit-card approval (Australian)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc", "mcc"),
    paper="Wu Y., Xu J., Ye W., Schweikert C., Hsu D.F. (2025). A model fusion approach for enhancing credit approval decision "
          "making. 2025 Artificial Intelligence for Business (AIxB), 35-40 (the lab's CFA paper on this data set; five models)",
    published={"Wu et al. 2025 (lab), CFA, accuracy (abstract)": 0.8913,
               "Lessmann et al. 2015, logistic regression, AUC (Statlog version of the same data, 10 x 2-fold CV)": 0.931,
               "Lessmann et al. 2015, random forest, AUC": 0.931,
               "Lessmann et al. 2015, simple average of all base models (AvgS), AUC": 0.931},
    reproduced={"our logistic regression, 10 x 2-fold cross-validation (Lessmann et al.'s set-up)": fmt(rep)},
    notes=["0.8913 = 123 of 138, which is what a 20% test part of 690 gives: the lab paper's test part is likely the same "
           "size as ours (138 items), but a different random draw, and its paper is behind IEEE's paywall, so its models and "
           "split could not be checked.",
           "Missing values ('?') are filled by the training median (numbers) or kept as their own level (categories).",
           "Lessmann et al. use UCI's Statlog version (missing values replaced, categories relabelled); here the original "
           "credit screening file is used."])

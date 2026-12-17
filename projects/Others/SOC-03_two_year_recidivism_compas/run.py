"""SOC-03: two-year recidivism (Broward County, Florida, 2013-2014; ProPublica's COMPAS data). 7,214 defendants, the 7
inputs of Dressel & Farid (2018): age, sex, juvenile misdemeanour and felony counts, prior adult convictions, charge
degree (felony or misdemeanour) and charge; predict re-arrest within two years (3,251).
Left out: race, the COMPAS scores (the commercial tool's own predictions), names, dates and the later charges.
Measure: accuracy, as in the paper; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SOC-03_two_year_recidivism_compas/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://raw.githubusercontent.com/propublica/compas-analysis/master/compas-scores-two-years.csv",
                       "SOC-03", "compas-scores-two-years.csv"))
y = df["two_year_recid"].to_numpy()
compas = float(((df["decile_score"] >= 5).astype(int) == df["two_year_recid"]).mean())
X = df[["age", "sex", "juv_misd_count", "juv_fel_count", "priors_count", "c_charge_degree", "c_charge_desc"]]

lr7 = holdout(X, y, "binary", "lr", ["accuracy", "auc"], n=200)
lr2 = holdout(X[["age", "priors_count"]], y, "binary", "lr", ["accuracy", "auc"], n=200)
run_project(
    "SOC-03", "Two-year recidivism (COMPAS data)", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Dressel J., Farid H. (2018). The accuracy, fairness, and limits of predicting recidivism. Science Advances 4(1), "
          "eaao5580",
    published={"Dressel & Farid 2018, Table 2, 1,000 random 80/20 splits: logistic regression on the 7 inputs, accuracy": 0.666,
               "... logistic regression on age and prior convictions only": 0.668, "... nonlinear SVM on the 7 inputs": 0.652,
               "... COMPAS (137 inputs), all defendants": 0.654},
    reproduced={"our logistic regression on the 7 inputs, 200 random 80/20 splits": fmt(lr7),
                "our logistic regression on age and prior convictions, 200 random 80/20 splits": fmt(lr2),
                "COMPAS's own score (decile 5 or above = will re-offend), all 7,214 defendants: accuracy": f"{compas:.4f}"},
    notes=["The paper also compares error rates between black and white defendants; the CFA report does not.",
           "7,214 rows and 3,251 re-arrests: above both small-data limits, so one split."])

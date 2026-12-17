"""FIN-01: credit-card default (Taiwan, 2005). 30,000 card holders, 23 inputs (limit, sex, education, marriage, age, six months
of repayment status, bills and payments); predict default on next month's payment.
Measure: AUC; accuracy (1 - the paper's error rate) and Brier score also reported. Also the paper's own check of predicted
probabilities, the sorting smoothing method, for our neural network and for CFA's choice.
Run: .venv/bin/python -I projects/Finance/FIN-01_credit_card_default_taiwan/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.core import logistic_1d, refuse
from cfa.run import rewrite

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/350/default+of+credit+card+clients.zip", "FIN-01"))
df = pd.read_excel(d / "default of credit card clients.xls", header=1, engine="xlrd").drop(columns="ID")
y = df.pop("default payment next month").to_numpy()
df[["SEX", "EDUCATION", "MARRIAGE"]] = df[["SEX", "EDUCATION", "MARRIAGE"]].astype(str)   # codes, not quantities


def ssm(y, p, n=50):
    """Yeh & Lien's sorting smoothing method: sort by predicted probability, estimate each item's real probability as the
    default rate of its 2n+1 neighbours, regress real on predicted. Returns R2, intercept A, slope B (ideal: 1, 0, 1)."""
    o = np.argsort(p, kind="mergesort")
    ys, ps = y[o], p[o]
    c = np.r_[0.0, np.cumsum(ys)]
    i = np.arange(len(ys))
    lo, hi = np.maximum(i - n, 0), np.minimum(i + n + 1, len(ys))
    real = (c[hi] - c[lo]) / (hi - lo)
    b, a = np.polyfit(ps, real, 1)
    return float(np.corrcoef(ps, real)[0, 1] ** 2), float(a), float(b)


R = run_project(
    "FIN-01", "Credit-card default (Taiwan)", df, y, "binary", "auc", HERE, extra=("accuracy", "brier"),
    paper="Yeh I-C., Lien C-h. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of "
          "default of credit card clients. Expert Systems with Applications 36(2), 2473-2480",
    published={"Yeh & Lien 2009 (abstract): of six methods (kNN, logistic regression, discriminant analysis, naive Bayes, neural "
               "network, classification tree), only the neural network estimates the real probability of default accurately "
               "(sorting smoothing method)": "not a number",
               "Pyzhov & Pyzhov 2017 (MPRA 79326), replication on a 5,000-row sample, 10-fold CV: AUC kNN / logistic / neural "
               "network / random forest": "0.725 / 0.739 / 0.735 / 0.762",
               "... accuracy, same models": "0.811 / 0.819 / 0.820 / 0.819"},
    notes=["The paper's tables (error rates and lift-chart area ratios of the six methods) are behind a paywall and no open copy "
           "could be checked, so no number of theirs is quoted here; the replication above is open.",
           "Sex, education and marriage are codes and are one-hot encoded; the repayment-status columns are kept as numbers "
           "(months of delay).",
           "30,000 rows: one split, no extra splits (the rule is at most 5,000 rows)."])

# the paper's own measure, on our test part: probabilities from a one-variable logistic fitted on the training part
z = np.load(HERE / "arrays.npz")
SA, SB, yA, yB = z["SA"], z["SB"], z["yA"], z["yB"]
rows = {}
for label, (a, b) in {"neural network alone": (SA[:, R["names"].index("mlp")], SB[:, R["names"].index("mlp")]),
                      "best single model": refuse(SA, SB, R, "best_single"), "CFA's choice": refuse(SA, SB, R, "cfa")}.items():
    beta = logistic_1d(a, yA.astype(float))
    p = 1 / (1 + np.exp(-(beta[0] + beta[1] * b)))
    r2, A, B = ssm(yB.astype(float), p)
    rows[f"sorting smoothing method (test part), {label}: R2, intercept A, slope B"] = f"{r2:.4f}, {A:+.4f}, {B:.4f}"
R["reproduced"] = rows
rewrite(R, HERE)
print("\n".join(f"{k}: {v}" for k, v in rows.items()))

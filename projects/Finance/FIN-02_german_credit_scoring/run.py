"""FIN-02: German credit scoring (Statlog). 1,000 loan applicants, 20 attributes (13 coded categories such as checking
account status, credit history and purpose; 7 numbers such as duration, amount and age); predict a bad credit risk (300 bad).
Measure: AUC, as in Lessmann et al. (2015); Brier score and accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-02_german_credit_scoring/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, nx2

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/144/statlog+german+credit+data.zip", "FIN-02"))
df = pd.read_csv(d / "german.data", sep=" ", header=None)
df.columns = ["checking", "duration", "history", "purpose", "amount", "savings", "employed_since", "rate_of_income",
              "status_sex", "other_debtors", "residence_since", "property", "age", "other_plans", "housing", "n_credits",
              "job", "n_dependants", "telephone", "foreign", "risk"]
y = (df.pop("risk") == 2).astype(int).to_numpy()        # 1 = good, 2 = bad in the file; bad is the positive class

rep = {m: nx2(df, y, "binary", m, ["auc"], n=10) for m in ("lr", "svm", "knn")}     # their set-up: 10 x 2-fold CV
run_project(
    "FIN-02", "German credit scoring", df, y, "binary", "auc", HERE, phase=2, extra=("brier", "accuracy"),
    paper="Lessmann S., Baesens B., Seow H.-V., Thomas L.C. (2015). Benchmarking state-of-the-art classification algorithms "
          "for credit scoring: an update of research. European Journal of Operational Research 247(1), 124-136 "
          "(10 x 2-fold cross-validation for this data set; accepted manuscript, Tables 5 and 6)",
    published={"Lessmann et al. 2015, logistic regression, AUC": 0.784, "... SVM (RBF kernel)": 0.799, "... k nearest neighbours": 0.772,
               "... neural network": 0.791, "... random forest": 0.789,
               "... simple average of all their base models (AvgS; best heterogeneous ensemble on this data set)": 0.807},
    reproduced={f"our {m}, 10 x 2-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["Categories are the file's codes (A11, A12, ...), one-hot encoded; nothing else is changed.",
           "Lessmann et al. tune each model's settings on inner cross-validation; our models use fixed settings, so a small "
           "gap to their numbers is expected.",
           "The all-five reference (WSCDS of lr+knn+xgb+mlp) and logistic regression have the same test AUC, 0.7865, by "
           "coincidence: both order exactly 6,607 of the 8,400 (bad, good) pairs correctly, with different scores (checked "
           "from arrays.npz; their test scores correlate 0.92)."])

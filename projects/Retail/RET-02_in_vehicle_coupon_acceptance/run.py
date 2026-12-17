"""RET-02: in-vehicle coupon acceptance (Mechanical Turk survey). 12,684 answers: a driving scenario (destination,
passengers, weather, time, coupon type and expiry, distance and direction to the venue) and the driver (sex, age, family,
education, job, income, how often they go to bars, coffee houses, take-aways and restaurants); predict whether the
driver would accept the coupon (57%).
Measure: AUC, as in Wang et al. (2017); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Retail/RET-02_in_vehicle_coupon_acceptance/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation.zip", "RET-02"))
df = pd.read_csv(d / "in-vehicle-coupon-recommendation.csv")
y = df.pop("Y").to_numpy()
X = df.drop(columns="car")                         # answered by 108 of 12,684

# their set-up: one model per coupon type, 5-fold cross-validation, AUC
kinds = {"Bar": "bar", "Carry out & Take away": "takeaway food", "Coffee House": "coffee house",
         "Restaurant(<20)": "cheap restaurant", "Restaurant(20-50)": "expensive restaurant"}
rep = {}
for code, kind in kinds.items():
    m = (X["coupon"] == code).to_numpy()
    rep[f"our logistic regression, {kind} coupons only, 5-fold CV (their set-up): AUC"] = \
        f"{kfold(X[m].drop(columns='coupon'), y[m], 'binary', 'lr', ['auc'], folds=5)['auc']['mean']:.3f}"
lasso = {"bar": 0.795, "takeaway food": 0.673, "coffee house": 0.786, "cheap restaurant": 0.769, "expensive restaurant": 0.706}
brs = {"bar": 0.773, "takeaway food": 0.682, "coffee house": 0.760, "cheap restaurant": 0.736, "expensive restaurant": 0.705}
run_project(
    "RET-02", "In-vehicle coupon acceptance", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Wang T., Rudin C., Doshi-Velez F., Liu Y., Klampfl E., MacNeille P. (2017). A Bayesian framework for learning rule "
          "sets for interpretable classification. Journal of Machine Learning Research 18(70), 1-37",
    published={**{f"Wang et al. 2017, Table 3, Lasso, {k} coupons, 5-fold AUC": v for k, v in lasso.items()},
               **{f"... Bayesian rule set (BRS1), {k} coupons": v for k, v in brs.items()}},
    reproduced=rep,
    notes=["The paper fits one model per coupon type; the CFA run fits one model to all coupons, with the coupon type as an "
           "input, so its AUC is not the same experiment as the table.",
           "'car' (answered by 108 people) is left out; the 74 repeated answers are kept.",
           "12,684 rows: one split."])

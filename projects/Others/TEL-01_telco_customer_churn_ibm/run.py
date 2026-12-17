"""TEL-01: telecom customer churn (IBM's sample data of a fictional company in California). 7,043 customers, 19 inputs
(sex, senior citizen, partner, dependants, months with the company, phone and internet services, security, backup,
device protection, support, streaming, contract, paperless billing, payment method, monthly and total charges);
predict whether the customer left in the last month (1,869).
Measure: AUC; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/TEL-01_telco_customer_churn_ibm/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv",
                       "TEL-01", "Telco-Customer-Churn.csv"))
y = (df.pop("Churn") == "Yes").astype(int).to_numpy()
df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")   # blank for the 11 customers who just joined
X = df.drop(columns="customerID")

run_project(
    "TEL-01", "Telco customer churn (IBM)", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Lalwani P., Mishra M.K., Chadha J.S., Sethi P. (2022). Customer churn prediction system: a machine learning "
          "approach. Computing 104, 271-294",
    published={"Lalwani et al. 2022: accuracy and AUC of several classifiers; no open copy of the numbers could be checked": "not checked"},
    notes=["7,043 rows and 1,869 leavers: above both small-data limits, so one split."])

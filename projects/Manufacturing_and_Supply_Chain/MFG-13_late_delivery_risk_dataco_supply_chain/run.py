"""MFG-13: late-delivery risk (DataCo Global supply chain, 2015-2018). 180,519 order items (65,752 orders); inputs known
when the order is placed: shipping mode and scheduled days, payment type, customer segment, market and region, product,
category and department, price, discount, quantity, sales, profit, store location, order and customer cities, states and
countries, order month, weekday and hour; predict whether the order is delivered late (54.8%).
Left out because they are recorded after delivery and give the answer away: real shipping days, delivery status,
shipping date, order status. Left out as names and codes: customer names, street, e-mail, password, zip codes, IDs.
Items of one order share the answer, so every order stays on one side of every split (as a group).
Measure: accuracy, as in Dwivedi et al. (2025); F1 for late also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-13_late_delivery_risk_dataco_supply_chain/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded",
                       "MFG-13", "DataCoSupplyChainDataset.csv"), encoding="latin-1")
y = df.pop("Late_delivery_risk").to_numpy()
order = df["Order Id"].to_numpy()
when = pd.to_datetime(df.pop("order date (DateOrders)"), format="%m/%d/%Y %H:%M")
df["order_year"], df["order_month"], df["order_weekday"], df["order_hour"] = when.dt.year, when.dt.month, when.dt.weekday, when.dt.hour
after = ["Days for shipping (real)", "Delivery Status", "shipping date (DateOrders)", "Order Status"]
names = ["Customer Email", "Customer Password", "Customer Fname", "Customer Lname", "Customer Street", "Customer Zipcode",
         "Order Zipcode", "Customer Id", "Order Customer Id", "Order Id", "Order Item Id", "Order Item Cardprod Id",
         "Product Card Id", "Product Category Id", "Category Id", "Department Id", "Product Description", "Product Image",
         "Product Status"]
X = df.drop(columns=after + names)

leak = holdout(df.drop(columns=names), y, "binary", "rf", ["accuracy"], n=1)
fair = holdout(X, y, "binary", "rf", ["accuracy"], n=1)
run_project(
    "MFG-13", "Late-delivery risk (DataCo supply chain)", X, y, "binary", "accuracy", HERE, phase=2, extra=("f1",),
    groups=order,
    paper="Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of machine "
          "learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485 (the data: "
          "Constante F., Silva F., Pereira A. (2019), DataCo smart supply chain for big data analysis, Mendeley Data)",
    published={"Dwivedi et al. 2025, Table 6: random forest accuracy (their inputs include delivery status, which is the answer, "
               "and columns this data set does not have: distance, weather, carrier, order priority)": 0.90443},
    reproduced={"our random forest, one random 80/20 split of items, with the after-delivery columns kept": fmt(leak),
                "our random forest, one random 80/20 split of items, order-time inputs only (as in the CFA run)": fmt(fair)},
    notes=["Not comparable with the paper: see the published line. The first reproduction shows what the after-delivery "
           "columns give away.",
           "Shipping mode fixes the scheduled days (first class 1, second class 2, standard 4, same day 0) and most of the "
           "answer: 95% of first-class orders are late, 38% of standard ones.",
           "180,519 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

"""MS-23: supply chain in two linked steps (DataCo Global, 2015-2018; 180,519 order items in 65,752 orders; the inputs
known when the order is placed, as in MFG-13: shipping mode and scheduled days, payment type, customer segment, market
and region, product, category and department, price, discount, quantity, sales, profit, store and customer places, order
month, weekday and hour).
  Step 1: late or not (54.8% late); measure F1 for late (the cut chosen on training), with accuracy
  Step 2: the real shipping days (0-6), with step 1's score as an input; measure mean absolute error in days
Items of one order stay on one side of every split (as a group). 180,519 rows: one split. Chain design: cfa/chain.py.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MS-23_supply_chain_late_delivery_risk_then_shi/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch
from cfa.chain import run_chain

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded",
                       "MFG-13", "DataCoSupplyChainDataset.csv"), encoding="latin-1")
late = df.pop("Late_delivery_risk").to_numpy()
days = df["Days for shipping (real)"].to_numpy()
order = df["Order Id"].to_numpy()
when = pd.to_datetime(df.pop("order date (DateOrders)"), format="%m/%d/%Y %H:%M")
df["order_year"], df["order_month"], df["order_weekday"], df["order_hour"] = when.dt.year, when.dt.month, when.dt.weekday, when.dt.hour
after = ["Days for shipping (real)", "Delivery Status", "shipping date (DateOrders)", "Order Status"]   # known after delivery
names = ["Customer Email", "Customer Password", "Customer Fname", "Customer Lname", "Customer Street", "Customer Zipcode",
         "Order Zipcode", "Customer Id", "Order Customer Id", "Order Id", "Order Item Id", "Order Item Cardprod Id",
         "Product Card Id", "Product Category Id", "Category Id", "Department Id", "Product Description", "Product Image",
         "Product Status"]
X = df.drop(columns=after + names)
steps = [
    {"name": "1_late", "title": "late or not", "y": late, "task": "binary", "metric": "f1", "extra": ("accuracy",),
     "published": {"Dwivedi et al. 2025: random forest accuracy for late delivery (their inputs include delivery status, "
                   "which is the answer, and columns this data set does not have); see MFG-13": 0.90443}},
    {"name": "2_days", "title": "real shipping days", "y": days, "task": "regression", "metric": "mae",
     "published": {"Dwivedi et al. 2025: shipment duration, random forest 'accuracy' (a regression scored as accuracy, with "
                   "distance, weather and carrier as inputs, which this data set does not have): not comparable": 0.81351}},
]
run_chain("MS-23", "Supply chain: late-delivery risk, then shipping days (DataCo)", X, steps, HERE, groups=order,
          paper="Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of "
                "machine learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485",
          notes=["Late means the real shipping days exceed the scheduled days (an input), so the two steps ask nearly the "
                 "same question in two forms: a yes/no and a number of days.",
                 "Left out because they are recorded after delivery and give the answer away: real shipping days (the step 2 "
                 "answer), delivery status, shipping date, order status. Left out as names and codes: customer names, "
                 "street, e-mail, password, zip codes, IDs.",
                 "180,519 rows: one split. The SVM and SVR are replaced by a kernel approximation (Nystroem) and XGBoost "
                 "runs on the GPU."])

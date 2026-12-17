"""FIN-12: real-estate valuation (Sindian District, New Taipei City). 414 sales (2012-2013), 6 inputs (transaction date,
house age, distance to the nearest MRT station, convenience stores nearby, latitude, longitude); predict the price per unit
area (10,000 New Taiwan dollars per ping, 3.3 square metres).
Measure: RMSE; MAPE (the paper's second measure) and R2 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-12_real_estate_valuation_taipei/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/477/real+estate+valuation+data+set.zip", "FIN-12"))
df = pd.read_excel(d / "Real estate valuation data set.xlsx").drop(columns="No")
df.columns = ["date", "age", "mrt_distance", "stores", "latitude", "longitude", "price"]
y = df.pop("price").to_numpy()

rep = holdout(df, y, "regression", "mlp", ["rmse", "mape"], n=30, test_size=1 / 3)     # their split: 2/3 training, 1/3 test
run_project(
    "FIN-12", "Real-estate valuation (Taipei)", df, y, "regression", "rmse", HERE, phase=2, extra=("mape", "r2"),
    paper="Yeh I-C., Hsu T.-K. (2018). Building real estate valuation models with comparative approach through case-based "
          "reasoning. Applied Soft Computing 65, 260-271 (random 2/3 training, 1/3 test, as the UCI page says)",
    published={"Yeh & Hsu 2018: case-based reasoning against regression and neural networks (RMSE, MAPE); no open copy of its numbers could be checked": "not checked"},
    reproduced={"our neural network, 30 random 2/3 : 1/3 splits (their split sizes)": fmt(rep)},
    notes=["The paper is behind Elsevier's paywall and no open source quoting its RMSE or MAPE was found.",
           "One sale has a price far above the rest (117.5 against a 75th percentile of 46.6); it is kept, as in the file."])

"""FIN-15: Istanbul Stock Exchange daily returns. 536 trading days (January 2009 to February 2011) of the ISE-100 index
and seven other indices (S&P 500, DAX, FTSE, Nikkei, Bovespa, MSCI Europe, MSCI Emerging Markets); predict the next
day's ISE-100 return (in Turkish lira) from the previous day's returns of all eight series and the dollar-based ISE.
Measure: RMSE; MAE also reported.
Time order is kept: training on the first 80% of the days, testing on the last 20% (a random split would test on days
in between training days).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-15_istanbul_stock_exchange_daily_returns/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/247/istanbul+stock+exchange.zip", "FIN-15"))
raw = pd.read_excel(d / "data_akbilgic.xlsx", header=None, skiprows=2)
raw.columns = ["date", "ise_tl", "ise_usd", "sp", "dax", "ftse", "nikkei", "bovespa", "eu", "em"]
X = raw.drop(columns="date").shift(1).add_suffix("_prev").iloc[1:].reset_index(drop=True)   # the previous day's returns
y = raw["ise_tl"].iloc[1:].to_numpy()
cut = int(round(len(y) * 0.8))

run_project(
    "FIN-15", "Istanbul Stock Exchange daily returns", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",),
    test_index=np.arange(cut, len(y)), split_label="Time order kept, the first 80% of the days for training and the last 20% for testing",
    paper="Akbilgic O., Bozdogan H., Balaban M.E. (2014). A novel hybrid RBF neural networks model as a forecaster. "
          "Statistics and Computing 24(3), 365-375",
    published={"Akbilgic et al. 2014: a hybrid RBF network (regression trees and ridge regression inside) forecasts the "
               "ISE-100 and its daily direction; no open copy of its numbers could be checked": "not checked"},
    notes=["The paper is behind Springer's paywall; its inputs and forecasting set-up could not be checked, so the task here "
           "is defined plainly: tomorrow's ISE-100 return from today's returns.",
           "Inside the training part the five folds are random, as in every project; only the test part is kept in time order.",
           "Daily returns are close to unpredictable; the chance level (the training mean) is the bar to watch. On the "
           "test part, predicting the training mean gives RMSE 0.0131. The best single model chosen on training (the "
           "neural network, 0.0130) is no better than that; ridge regression alone and CFA's choice (0.0125 each) are "
           "about 4% below it. So the verdict 'beat' is a win over a model without skill, not evidence that the returns "
           "can be forecast."])

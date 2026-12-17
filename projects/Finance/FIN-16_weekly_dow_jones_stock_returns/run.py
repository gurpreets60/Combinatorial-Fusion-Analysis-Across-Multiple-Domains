"""FIN-16: weekly Dow Jones stock returns (2011). The 30 Dow Jones stocks, 25 weeks: each week's prices, volume, price and
volume changes and dividend timing; predict next week's percent change of each stock, then pick the stock with the
largest predicted change each week. The paper's split: the first quarter (12 weeks, 360 rows) for training, the second
(13 weeks, 390 rows) for testing.
Measure: RMSE (percentage points); MAE also reported; and the paper's measure, the mean weekly return of the stock picked
each week, for every model and for CFA's choice.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-16_weekly_dow_jones_stock_returns/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.core import refuse
from cfa.run import rewrite

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/312/dow+jones+index.zip", "FIN-16"))
df = pd.read_csv(d / "dow_jones_index.data")
for c in ("open", "high", "low", "close"):
    df[c] = df[c].str.replace("$", "", regex=False).astype(float)
test = np.where(df["quarter"] == 2)[0]
weeks = df["date"].to_numpy()[test]
y = df["percent_change_next_weeks_price"].to_numpy()
X = df.drop(columns=["quarter", "date", "next_weeks_open", "next_weeks_close", "percent_change_next_weeks_price"])   # next week's prices give the answer away

R = run_project(
    "FIN-16", "Weekly Dow Jones stock returns", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",),
    test_index=test, split_label="The paper's split, the first quarter of 2011 for training and the second for testing",
    paper="Brown M.S., Pelosi M.J., Dirska H. (2013). Dynamic-radius species-conserving genetic algorithm for the financial "
          "forecasting of Dow Jones index stocks. Machine Learning and Data Mining in Pattern Recognition (MLDM 2013), "
          "Lecture Notes in Computer Science 7988, 27-41",
    published={"Brown et al. 2013: a genetic algorithm picks each week's stock; no open copy of its returns could be checked": "not checked"},
    notes=["Next week's open and close prices are left out: they contain the answer.",
           "The stock is a category (30 levels, one-hot); the first week of each stock has no previous-week volume, which "
           "is filled with the training median.",
           "The paper is behind Springer's paywall.",
           "No model has skill here: on training every model is within 0.4% of the no-skill RMSE, and on the test part "
           "none is below predicting the training mean (2.838). The weekly picks (from -0.43% to +0.56% a week, against "
           "+0.19% for holding all 30 stocks) are therefore noise, CFA's included."])

# the paper's measure: each test week, buy the stock with the largest predicted change; the mean realised change
z = np.load(HERE / "arrays.npz")
SA, SB, yB = z["SA"], z["SB"], z["yB"]
def picked(s):
    return float(np.mean([yB[weeks == w][np.argmax(np.asarray(s)[weeks == w])] for w in pd.unique(weeks)]))
rows = {f"mean weekly change of the stock picked by our {m} (%)": round(picked(SB[:, j]), 3) for j, m in enumerate(R["names"])}
rows["... picked by the best single model (chosen on training) (%)"] = round(picked(refuse(SA, SB, R, "best_single")[1]), 3)
rows["... picked by CFA's choice (chosen on training) (%)"] = round(picked(refuse(SA, SB, R, "cfa")[1]), 3)
rows["... all 30 stocks, equal weights (no model) (%)"] = round(float(np.mean([yB[weeks == w].mean() for w in pd.unique(weeks)])), 3)
rows["... the best stock each week (hindsight) (%)"] = round(float(np.mean([yB[weeks == w].max() for w in pd.unique(weeks)])), 3)
R["reproduced"] = rows
rewrite(R, HERE)
print("\n".join(f"{k}: {v}" for k, v in rows.items()))

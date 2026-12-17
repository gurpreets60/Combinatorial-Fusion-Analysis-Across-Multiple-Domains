"""SOC-05: online news popularity (Mashable, January 2013 - January 2015). 39,644 articles, 58 inputs (counts of words,
links, images and videos, keyword statistics, shares of linked Mashable articles, weekday, channel, LDA topic weights,
subjectivity and sentiment of the text and title); predict whether the article gets at least 1,400 shares (popular).
Split: time-ordered, the newest 20% of articles for testing (the paper used rolling windows in time order).
Measure: accuracy, as in the paper; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SOC-05_online_news_popularity_mashable/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, rolling

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/332/online+news+popularity.zip", "SOC-05"))
df = pd.read_csv(d / "OnlineNewsPopularity" / "OnlineNewsPopularity.csv", skipinitialspace=True)
df.columns = df.columns.str.strip()
df = df.sort_values("timedelta", ascending=False, kind="stable").reset_index(drop=True)   # oldest first
y = (df.pop("shares") >= 1400).astype(int).to_numpy()
X = df.drop(columns=["url", "timedelta"])        # the address and the article's age when the data were collected
test = np.arange(int(round(0.8 * len(y))), len(y))

rep = rolling(X, y, "binary", "rf", ["accuracy", "auc"], test_size=0.2, window=10000, step=1000)
run_project(
    "SOC-05", "Online news popularity (Mashable)", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), test_index=test,
    split_label="Time-ordered: the oldest 80% of articles for training, the newest 20% for testing",
    paper="Fernandes K., Vinagre P., Cortez P. (2015). A proactive intelligent decision support system for predicting the "
          "popularity of online news. Progress in Artificial Intelligence (EPIA 2015), Lecture Notes in Computer Science "
          "9273, 535-546",
    published={"Fernandes et al. 2015 (as summarised in the data set's notes): random forest, rolling windows, accuracy": 0.67,
               "... AUC": 0.73},
    reproduced={"our random forest, rolling windows (fit on the 10,000 articles before each block of 1,000, over the newest 20%)": fmt(rep)},
    notes=["Time-ordered split, so no extra splits."])

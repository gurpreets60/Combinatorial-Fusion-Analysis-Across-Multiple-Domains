"""ENV-04: forest-fire burned area (Montesinho park, Portugal, 2000-2003). 517 fires, 12 inputs (map position, month,
weekday, the fire-weather indices FFMC, DMC, DC and ISI, temperature, humidity, wind, rain); predict the burned area,
on the log scale ln(area + 1) as in the paper. 47.8% of the fires burned less than 0.01 ha (area 0).
Measure: MAE on the log scale; RMSE also reported. The paper's MAD is in hectares after transforming back: see the
reproduction line.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENV-04_forest_fire_burned_area_portugal/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import KFold

from cfa import fetch, run_project, unzip
from cfa.reproduce import _fit_score

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/162/forest+fires.zip", "ENV-04"))
df = pd.read_csv(d / "forestfires.csv")
area = df.pop("area").to_numpy()
y = np.log1p(area)

# their set-up: SVM on temp, RH, wind and rain, ln(area + 1), back-transformed, 10-fold cross-validation x 30 runs
W = df[["temp", "RH", "wind", "rain"]]
mad_svr, mad_mean, mad_median = [], [], []
for s in range(30):
    for tr, te in KFold(10, shuffle=True, random_state=s).split(W):
        p, _ = _fit_score("svr", "regression", W.iloc[tr], y[tr], W.iloc[te], 2, s)
        mad_svr.append(np.abs(np.expm1(p) - area[te]).mean())
        mad_mean.append(np.abs(area[tr].mean() - area[te]).mean())
        mad_median.append(np.abs(np.median(area[tr]) - area[te]).mean())
run_project(
    "ENV-04", "Forest-fire burned area (Portugal)", df, y, "regression", "mae", HERE, phase=2, extra=("rmse",),
    paper="Cortez P., Morais A. (2007). A data mining approach to predict forest fires using meteorological data. "
          "Proceedings of the 13th Portuguese Conference on Artificial Intelligence (EPIA 2007), 512-523",
    published={"Cortez & Morais 2007 (as summarised in the data set's description): Gaussian SVM on temp, RH, wind and "
               "rain, 10-fold cross-validation x 30 runs, MAD in hectares": 12.71},
    reproduced={"our SVR on the same 4 inputs, the same set-up: MAD in hectares": f"{np.mean(mad_svr):.2f} (sd {np.std(mad_svr, ddof=1):.2f})",
                "the training mean of the area, the same set-up: MAD in hectares": f"{np.mean(mad_mean):.2f} (sd {np.std(mad_mean, ddof=1):.2f})",
                "the training median of the area (no model at all), the same set-up: MAD in hectares": f"{np.mean(mad_median):.2f} (sd {np.std(mad_median, ddof=1):.2f})"},
    notes=["Errors in the CFA run are in ln(area + 1) units; a few large fires dominate errors in hectares.",
           "The paper's baseline is the mean; the median, which needs no model at all, is the fairer no-skill level for an "
           "absolute error and is shown beside it.",
           "517 rows: small, so extra splits are planned; they run only when CFA is possible on the main split."])

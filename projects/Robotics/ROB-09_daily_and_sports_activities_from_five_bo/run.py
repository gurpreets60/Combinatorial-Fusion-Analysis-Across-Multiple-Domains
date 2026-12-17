"""ROB-09: which of 19 daily and sports activities a 5-second window shows (UCI 256, Daily and Sports Activities).
8 people, 60 windows of each activity each (9,120 windows), 25 samples a second; five sensor units (torso, right arm, left
arm, right leg, left leg), each with a three-axis accelerometer, gyroscope and magnetometer: nine signals per unit.

Features as in Altun, Barshan & Tuncel (2010): for each signal the minimum, maximum, mean, skewness and kurtosis, the five
largest magnitudes of the DFT and their frequencies, and 11 samples of the autocorrelation (lags 0, 5, ..., 50, the first being
the variance): 26 per signal, 234 per unit, 1,170 in all. (The paper then keeps 30 principal components; here every model
gets all 1,170.)

Two designs on the same splits (cfa/views.py): pooled (five models on all 1,170 inputs) and views (one model per sensor unit,
the best of five on the training part; CFA fuses the five units). A person's windows are kept on one side of every split, as
in the papers' leave-one-subject-out, so the test part holds people never seen in training.
Run: .venv/bin/python -I projects/Robotics/ROB-09_daily_and_sports_activities_from_five_bo/run.py"""
import os
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
os.environ["CFA_XGB_GPU"] = "1"           # XGBoost on the GPU, same settings: 19 classes x 500 trees take about 110 s a fit on the CPU
UNITS = {"T": "torso", "RA": "right arm", "LA": "left arm", "RL": "right leg", "LL": "left leg"}
SIGNALS = [f"{a}{s}" for s in ("acc", "gyro", "mag") for a in "xyz"]
ACTIVITIES = ["sitting", "standing", "lying on back", "lying on right side", "ascending stairs", "descending stairs", "standing in an elevator",
              "moving around in an elevator", "walking in a parking lot", "walking on a treadmill (flat)", "walking on a treadmill (inclined)",
              "running on a treadmill", "exercising on a stepper", "exercising on a cross trainer", "cycling (horizontal)", "cycling (vertical)",
              "rowing", "jumping", "playing basketball"]


def load():
    """Windows (9120, 125, 45), activity (0-18) and person (1-8), read once from the zip and kept as an array."""
    store = fetch("https://archive.ics.uci.edu/static/public/256/daily+and+sports+activities.zip", "ROB-09", "dsa.zip").with_name("windows.npz")
    if not store.exists():
        W, act, who = [], [], []
        with zipfile.ZipFile(store.with_name("dsa.zip")) as z:
            for n in sorted(m for m in z.namelist() if m.endswith(".txt")):
                _, a, p, _ = n.split("/")
                W.append(np.loadtxt(z.open(n), delimiter=","))
                act.append(int(a[1:]) - 1)
                who.append(int(p[1:]))
        np.savez_compressed(store, W=np.stack(W), act=np.array(act), who=np.array(who))
    z = np.load(store)
    return z["W"], z["act"], z["who"]


def features(W):
    """(n, 125, 45) windows -> (n, 45, 26): min, max, mean, skewness, kurtosis, five DFT peaks, their frequencies, 11 lags."""
    T = W.shape[1]
    m = W.mean(1)
    c = W - m[:, None]
    sd = np.maximum(np.sqrt((c ** 2).mean(1)), 1e-12)
    F = np.abs(np.fft.rfft(W, axis=1))[:, 1:]                      # without k = 0 (the mean)
    top = np.argsort(-F, axis=1, kind="stable")[:, :5]
    peaks, freq = np.take_along_axis(F, top, 1), (top + 1) * 25.0 / T
    ac = np.stack([(c[:, :T - d] * c[:, d:]).sum(1) / (T - d) for d in range(0, 51, 5)], 1)   # unbiased autocorrelation
    stats = np.stack([W.min(1), W.max(1), m, (c ** 3).mean(1) / sd ** 3, (c ** 4).mean(1) / sd ** 4], 1)
    return np.concatenate([stats, peaks, freq, ac], 1).transpose(0, 2, 1)


NAMES = ["min", "max", "mean", "skewness", "kurtosis"] + [f"peak{i}" for i in range(1, 6)] + [f"freq{i}" for i in range(1, 6)] + [f"ac{d}" for d in range(0, 51, 5)]
W, y, person = load()
Fx = features(W)
Xv = {u: pd.DataFrame(Fx[:, 9 * i:9 * i + 9].reshape(len(y), -1), columns=[f"{s}_{n}" for s in SIGNALS for n in NAMES]) for i, u in enumerate(UNITS)}
print({u: x.shape for u, x in Xv.items()}, np.bincount(y).min(), np.bincount(person))

PUB = {"Altun et al. 2010, leave one person out: SVM": 0.876, "... k nearest neighbours (k = 7)": 0.869, "... least squares": 0.853,
       "... dynamic time warping (DTW2)": 0.852, "... Bayesian decision": 0.758, "... neural network": 0.743,
       "Barshan & Yuksek 2014, leave one person out, all five units: neural network (WEKA)": 0.910, "... SVM (WEKA)": 0.899,
       "... naive Bayes (WEKA)": 0.892, "... random forest (WEKA)": 0.868,
       "... one unit only, best of their classifiers: torso (SVM)": 0.703, "... right arm (SVM)": 0.676, "... left arm (SVM)": 0.655,
       "... right leg (SVM)": 0.834, "... left leg (SVM)": 0.841}
two_designs("ROB-09", "Activity from five body-worn sensor units", Xv, y, "multiclass", "accuracy", HERE, labels=UNITS, groups=person,
            class_names=ACTIVITIES, extra=("macro_f1",),
            paper="Altun K., Barshan B., Tuncel O. (2010). Comparative study on classifying human activities with miniature inertial and magnetic "
                  "sensors. Pattern Recognition 43(10), 3605-3620; and Barshan B., Yuksek M.C. (2014). Recognizing daily and sports activities in "
                  "two open source machine learning environments using body-worn sensor units. The Computer Journal 57(11), 1649-1667",
            published=PUB,
            split_label="People kept whole: the test part holds one or two of the eight people, never seen in training",
            notes=["The papers' leave-one-person-out results are the mean of eight folds (seven people to train, one to test); ours are one split "
                   "with one or two people held out, and ten more such splits. Both measure accuracy on people never seen in training.",
                   "The papers keep 30 principal components of the 1,170 features (fitted on all windows); every model here gets all 1,170 "
                   "(pooled) or a unit's 234 (views), scaled on the training part only.",
                   "XGBoost ran on the GPU here (the same settings; the panel uses the GPU above 20,000 training rows, where it is faster)."])

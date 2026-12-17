"""ROB-08: building and floor from Wi-Fi fingerprints (UJIIndoorLoc, Universitat Jaume I). The strength of 520 Wi-Fi
access points; predict which of 13 building-floors a phone is on. Official split: 19,937 training fingerprints, 1,111
validation fingerprints taken four months later by other users (used as the test part).
Measure: accuracy, the building-floor hit rate.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Robotics/ROB-08_building_and_floor_from_wi_fi_fingerprin/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/310/ujiindoorloc.zip", "ROB-08")) / "UJIndoorLoc"
a, b = pd.read_csv(d / "trainingData.csv"), pd.read_csv(d / "validationData.csv")
df = pd.concat([a, b], ignore_index=True)
waps = [c for c in df.columns if c.startswith("WAP")]
X = df[waps].replace(100, -110)                           # 100 = not heard: weaker than any signal heard (-104 dBm)
code = (df["BUILDINGID"] * 10 + df["FLOOR"]).to_numpy()
present = np.unique(code)
y = np.searchsorted(present, code)
test = np.arange(len(a), len(df))

# their baseline: 1-nearest neighbour, Euclidean distance, on the official split
A = torch.tensor(X.iloc[:len(a)].to_numpy(np.float32)); B = torch.tensor(X.iloc[len(a):].to_numpy(np.float32))
nn1 = float((y[:len(a)][torch.cdist(B, A).argmin(1).numpy()] == y[len(a):]).mean())
run_project(
    "ROB-08", "Building and floor from Wi-Fi fingerprints (UJIIndoorLoc)", X, y, "multiclass", "accuracy", HERE, phase=2,
    test_index=test, split_label="The data set's official split (19,937 training fingerprints, 1,111 validation fingerprints as the test part)",
    class_names=[f"building {c // 10}, floor {c % 10}" for c in present],
    paper="Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. "
          "(2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor "
          "localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)",
    published={"Torres-Sospedra et al. 2014: 1-nearest neighbour, building and floor both right, on the validation set "
               "(as cited by later papers; the original could not be checked)": 0.8992},
    reproduced={"our 1-nearest neighbour (Euclidean) on the official split: building-floor hit rate": f"{nn1:.4f}"},
    notes=["A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.",
           "The folds inside the training part are random, so the same spots appear in several folds; the official test "
           "part is new users months later.",
           "Official split, so no extra splits."])

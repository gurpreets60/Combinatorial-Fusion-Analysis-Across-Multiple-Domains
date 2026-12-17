"""MS-07: indoor position in steps (UJIIndoorLoc, Universitat Jaume I: the strength of 520 Wi-Fi access points).
  Step 1: building (3)
  Step 2: floor (0-4), with step 1's class scores as inputs
  Step 3: longitude in metres, with the scores of steps 1 and 2
  Step 4: latitude in metres, with the scores of steps 1 and 2
Measures: building and floor hit rates (accuracy); mean absolute error in metres for each coordinate. End to end: the mean
position error in metres (distance between the predicted and the true point), for the chain passing CFA's choice on and
the chain passing the best single model on, with a paired bootstrap of the difference.
Official split: 19,937 training fingerprints, 1,111 validation fingerprints taken four months later by other users (the
test part); so no extra splits. Chain design: cfa/chain.py. Compare with ROB-08 (building and floor as one answer).
Run: .venv/bin/python -I projects/Robotics/MS-07_indoor_position_building_floor_then_coor/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
import torch

from cfa import fetch, unzip
from cfa.chain import run_chain

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/310/ujiindoorloc.zip", "ROB-08")) / "UJIndoorLoc"
a, b = pd.read_csv(d / "trainingData.csv"), pd.read_csv(d / "validationData.csv")
df = pd.concat([a, b], ignore_index=True)
X = df[[c for c in df.columns if c.startswith("WAP")]].replace(100, -110)   # 100 = not heard: below any signal heard
building, floor = df["BUILDINGID"].to_numpy(), df["FLOOR"].to_numpy()
lon, lat = df["LONGITUDE"].to_numpy(), df["LATITUDE"].to_numpy()
test = np.arange(len(a), len(df))
# their baseline: 1-nearest neighbour (Euclidean) on the official split, the nearest training fingerprint's place
A = torch.tensor(X.iloc[:len(a)].to_numpy(np.float32))
B = torch.tensor(X.iloc[len(a):].to_numpy(np.float32))
nn = torch.cdist(B, A).argmin(1).numpy()
nn_err = np.hypot(lon[nn] - lon[test], lat[nn] - lat[test])
nn_row = {"building": float((building[nn] == building[test]).mean()), "floor": float((floor[nn] == floor[test]).mean()),
          "both": float(((building[nn] == building[test]) & (floor[nn] == floor[test])).mean()),
          "mean_m": float(nn_err.mean()), "median_m": float(np.median(nn_err))}


def position(runs, seeds):
    """Hit rates and the position error of each chain on the test part; paired bootstrap of the mean error difference."""
    out, err = {}, {}
    for pick in ("cfa", "best_single"):
        Rs = runs[seeds[0]][pick][0]
        p = lambda R: R["_preds"]["cfa" if pick == "cfa" and "cfa" in R["picks"] else "best_single"]
        hb, hf = p(Rs[0]) == Rs[0]["_yB"], p(Rs[1]) == Rs[1]["_yB"]
        err[pick] = np.hypot(p(Rs[2]) - Rs[2]["_yB"], p(Rs[3]) - Rs[3]["_yB"])
        out[pick] = {"building": float(hb.mean()), "floor": float(hf.mean()), "both": float((hb & hf).mean()),
                     "mean_m": float(err[pick].mean()), "median_m": float(np.median(err[pick]))}
    W = np.random.default_rng(0).integers(0, len(err["cfa"]), (1000, len(err["cfa"])))
    d = err["best_single"][W].mean(1) - err["cfa"][W].mean(1)     # + = the CFA chain closer to the true point
    ci = [float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))]
    verdict = "the CFA chain closer" if ci[0] > 0 else "the CFA chain farther" if ci[1] < 0 else "no gain shown"
    out.update({"nearest_neighbour": nn_row, "diff_mean_m_ci": ci, "verdict": verdict})
    row = lambda name, r: (f"| {name} | {r['building']:.4f} | {r['floor']:.4f} | {r['both']:.4f} | {r['mean_m']:.2f} | "
                           f"{r['median_m']:.2f} |")
    lines = ["| On the test part (1,111 fingerprints) | Building hit rate | Floor hit rate | Both right | Mean position error (m) | Median (m) |",
             "|---|---|---|---|---|---|",
             row("CFA's choice at every step", out["cfa"]), row("best single model at every step", out["best_single"]),
             row("1-nearest neighbour (the paper's baseline, our run)", nn_row), "",
             f"Mean position error, single chain minus CFA chain (+ = the CFA chain closer), 95% bootstrap interval "
             f"[{ci[0]:+.2f}, {ci[1]:+.2f}] m: **{verdict}**."]
    return "End to end: position error in metres", lines, out


steps = [
    {"name": "1_building", "title": "building", "y": building, "task": "multiclass", "metric": "accuracy",
     "class_names": ["building 0", "building 1", "building 2"]},
    {"name": "2_floor", "title": "floor", "y": floor, "task": "multiclass", "metric": "accuracy",
     "class_names": [f"floor {f}" for f in range(5)]},
    {"name": "3_longitude", "title": "longitude (m)", "y": lon, "task": "regression", "metric": "mae",
     "uses": ["1_building", "2_floor"]},
    {"name": "4_latitude", "title": "latitude (m)", "y": lat, "task": "regression", "metric": "mae",
     "uses": ["1_building", "2_floor"]},
]
run_chain("MS-07", "Indoor position: building, floor, then coordinates (UJIIndoorLoc)", X, steps, HERE, test_index=test,
          split_label="The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four "
                      "months later by other users, as the test part); the same test part in every step",
          more=position,
          paper="Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. "
                "(2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor "
                "localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)",
          notes=["A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.",
                 f"1-nearest neighbour on the official split (our run of the paper's baseline): building {nn_row['building']:.4f}, "
                 f"floor {nn_row['floor']:.4f}, both {nn_row['both']:.4f}, mean position error {nn_row['mean_m']:.2f} m. "
                 "ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).",
                 "Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.",
                 "Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other)."])

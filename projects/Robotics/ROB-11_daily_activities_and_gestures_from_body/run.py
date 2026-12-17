"""ROB-11: modes of locomotion and gestures from body-worn sensors (Opportunity, UCI 226), on the challenge's own split.

Training: subject 1's five daily-living runs and drill run; subjects 2 and 3's first three daily-living runs and drill runs.
Test: subjects 2 and 3's fourth and fifth daily-living runs (the challenge's test runs, as in Ordonez & Roggen 2016).
The challenge's 113 on-body channels at 30 Hz: 12 three-axis accelerometers, the motion jacket's 5 inertial units
(accelerometer, gyroscope, magnetometer) and the 2 inertial units on the shoes (16 channels each). Missing samples are
interpolated within each run (then 0). Windows of 15 samples (0.5 s) every 8 samples (about 0.25 s), each labelled by its
last sample, as in Ordonez & Roggen; per channel the mean, standard deviation, minimum and maximum (the features of the
challenge entry UP). Two tasks, each with the Null class: locomotion (stand, walk, sit, lie or Null) and gestures (17 or Null).
Views: the 12 accelerometers, the jacket's 5 inertial units, the 2 shoe units. Training folds keep each run whole (windows
overlap); the bootstrap draws whole minutes of the test runs.
Run: .venv/bin/python -I projects/Robotics/ROB-11_daily_activities_and_gestures_from_body/run.py"""
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
ACC = {f"acc_{n}": [c, c + 1, c + 2] for n, c in zip(["RKN^", "HIP", "LUA^", "RUA_", "LH", "BACK", "RKN_", "RWR", "RUA^", "LUA_", "LWR", "RH"],
                                                       range(2, 38, 3))}
IMU = {f"imu_{n}": list(range(c, c + 9)) for n, c in zip(["BACK", "RUA", "RLA", "LUA", "LLA"], (38, 51, 64, 77, 90))}
SHOE = {"shoe_L": list(range(103, 119)), "shoe_R": list(range(119, 135))}
VIEWS = {"accelerometers": ACC, "jacket": IMU, "shoes": SHOE}
LOCO = {0: "Null", 1: "stand", 2: "walk", 4: "sit", 5: "lie"}
GEST = {0: "Null", 406516: "open door 1", 406517: "open door 2", 404516: "close door 1", 404517: "close door 2", 406520: "open fridge",
        404520: "close fridge", 406505: "open dishwasher", 404505: "close dishwasher", 406519: "open drawer 1", 404519: "close drawer 1",
        406511: "open drawer 2", 404511: "close drawer 2", 406508: "open drawer 3", 404508: "close drawer 3", 408512: "clean table",
        407521: "drink from cup", 405506: "toggle switch"}
W, STEP, MINUTE = 15, 8, 1800
TRAIN = [f"S1-ADL{i}" for i in range(1, 6)] + ["S1-Drill"] + [f"S{s}-{r}" for s in (2, 3) for r in ("ADL1", "ADL2", "ADL3", "Drill")]
TEST = [f"S{s}-ADL{i}" for s in (2, 3) for i in (4, 5)]


def load():
    store = HERE.parents[2] / "data" / "ROB-11" / "windows.npz"
    if store.exists():
        z = np.load(store, allow_pickle=False)
        return z["F"], z["loco"], z["gest"], z["run"], z["minute"]
    cols = [c for v in VIEWS.values() for u in v.values() for c in u]
    z = zipfile.ZipFile(fetch("https://archive.ics.uci.edu/static/public/226/opportunity+activity+recognition.zip", "ROB-11", "opportunity.zip"))
    F, loco, gest, run, minute = [], [], [], [], []
    for r in TRAIN + TEST:
        d = pd.read_csv(z.open(f"OpportunityUCIDataset/dataset/{r}.dat"), sep=" ", header=None)
        x = d[[c - 1 for c in cols]].astype(float).interpolate(limit_direction="both").fillna(0.0).to_numpy(np.float32)
        last = np.arange(W - 1, len(d), STEP)
        win = np.stack([x[e - W + 1:e + 1] for e in last])                 # (windows, 15, 113)
        F.append(np.concatenate([win.mean(1), win.std(1), win.min(1), win.max(1)], 1))
        loco.append(d[243].to_numpy()[last]), gest.append(d[249].to_numpy()[last])
        run += [r] * len(last)
        minute.append(last // MINUTE)
    F, loco, gest, run, minute = np.concatenate(F), np.concatenate(loco), np.concatenate(gest), np.array(run), np.concatenate(minute)
    np.savez_compressed(store, F=F, loco=loco, gest=gest, run=run, minute=minute)
    return F, loco, gest, run, minute


F, loco, gest, run, minute = load()
cols = [c for v in VIEWS.values() for u in v.values() for c in u]
where = {c: i for i, c in enumerate(cols)}
Xv = {}
for view, units in VIEWS.items():
    names = [(f"{u}_{c}", where[c]) for u, cs in units.items() for c in cs]
    Xv[view] = pd.DataFrame(np.concatenate([F[:, [len(cols) * s + j for _, j in names]] for s in range(4)], 1),
                            columns=[f"{n}_{s}" for s in ("mean", "std", "min", "max") for n, _ in names])
test_index = np.flatnonzero(np.isin(run, TEST))
cluster = np.char.add(np.char.add(run, "_"), minute.astype(str))
print({v: x.shape for v, x in Xv.items()}, f"{len(run):,} windows, {len(test_index):,} in the test runs")

COMMON = dict(labels={"accelerometers": "12 three-axis accelerometers", "jacket": "the motion jacket's 5 inertial units",
                      "shoes": "the 2 inertial units on the shoes"},
              groups=run, test_index=test_index, cluster=cluster, extra=("macro_f1",),
              paper="Chavarriaga R., Sagha H., Calatroni A., Digumarti S.T., Troster G., Millan J.d.R., Roggen D. (2013). The Opportunity challenge: "
                    "a benchmark database for on-body sensor-based activity recognition. Pattern Recognition Letters 34(15), 2033-2042; results "
                    "as tabulated by Ordonez F.J., Roggen D. (2016). Deep convolutional and LSTM recurrent neural networks for multimodal "
                    "wearable activity recognition. Sensors 16(1), 115, Table 4",
              split_label="The challenge's split: subjects 2 and 3's fourth and fifth daily-living runs are the test part",
              notes=["The published numbers are weighted F1 with the Null class, from Ordonez & Roggen (2016, Table 4): the challenge's "
                     "entries and two deep networks on the raw 0.5-s windows of all 113 channels. Ours are the same split, windows and "
                     "channels, with four summary features per channel.",
                     "The challenge scored every sample; Ordonez & Roggen and this run score every window (labelled by its last sample)."])
TASKS = {"locomotion": (loco, LOCO, {"Opportunity challenge: 3-NN": 0.85, "... 1-NN": 0.84, "... QDA": 0.68, "... SStar (SVM)": 0.64,
                                     "... CStar (kNN and SVM fused)": 0.63, "... MU": 0.62, "... NStar (1-NN)": 0.61, "... UP": 0.60,
                                     "... LDA": 0.59, "... NCC": 0.54, "... NU (C4.5)": 0.53,
                                     "Ordonez & Roggen 2016: baseline CNN": 0.878, "... DeepConvLSTM": 0.895}),
         "gestures": (gest, GEST, {"Opportunity challenge: CStar (kNN and SVM fused)": 0.88, "... 1-NN": 0.87, "... SStar (SVM)": 0.86,
                                   "... 3-NN": 0.85, "... NStar (1-NN)": 0.84, "... LDA": 0.69, "... UP": 0.64, "... QDA": 0.53, "... NCC": 0.51,
                                   "Yang et al. 2015: CNN": 0.851, "Ordonez & Roggen 2016: baseline CNN": 0.883, "... DeepConvLSTM": 0.915})}
for task, (lab, names, pub) in TASKS.items():
    codes = sorted(names)
    y = np.searchsorted(codes, lab)
    print(task, np.bincount(y))
    two_designs("ROB-11", f"Opportunity {task} (with Null) from on-body sensors", Xv, y, "multiclass", "weighted_f1", HERE / task,
                class_names=[names[c] for c in codes], published=pub, **COMMON)

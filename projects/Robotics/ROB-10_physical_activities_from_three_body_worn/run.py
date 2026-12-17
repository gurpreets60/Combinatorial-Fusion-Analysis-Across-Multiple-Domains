"""ROB-10: which of the 12 protocol activities a 5.12-second window shows (PAMAP2, UCI 231), from three inertial units (wrist,
chest, ankle; 100 Hz) and a heart-rate monitor (about 9 Hz), 9 people.

Windows and features as in Reiss & Stricker (2012) and Reiss's thesis (2014, Section 4.2): the +-16 g accelerometers only;
missing samples interpolated; 10 s cut from the start and end of every labelled activity; windows of 512 samples shifted by
100 (1 s). Per unit, for each axis and for the magnitude of the three: mean, median, standard deviation, peak of the absolute
value, absolute integral, energy, spectral entropy, dominant frequency and the power ratio of the 0-2.75 Hz and 0-5 Hz bands
(36), and the correlation of each pair of axes (3): 39 per unit. Heart rate: the mean and the gradient (last minus first) of
the window. (The thesis adds 16 features that combine units and two heart-rate features normalised by the person's age; they
are left out, so that every feature belongs to one sensor.)
Two designs on the same splits (cfa/views.py): pooled (five models on all 119 inputs) and views (one model per sensor, the
best of five on the training part; CFA fuses the four). A person's windows stay on one side of every split.
Run: .venv/bin/python -I projects/Robotics/ROB-10_physical_activities_from_three_body_worn/run.py"""
import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
ACTS = {1: "lying", 2: "sitting", 3: "standing", 4: "walking", 5: "running", 6: "cycling", 7: "Nordic walking", 12: "ascending stairs",
        13: "descending stairs", 16: "vacuum cleaning", 17: "ironing", 24: "rope jumping"}
UNITS = {"hand": 4, "chest": 21, "ankle": 38}                         # first column of each unit's +-16 g accelerometer
N, STEP, CUT = 512, 100, 1000


def load():
    store = HERE.parents[2] / "data" / "ROB-10" / "windows.npz"
    if store.exists():
        z = np.load(store)
        return z["A"], z["H"], z["y"], z["who"]
    outer = zipfile.ZipFile(fetch("https://archive.ics.uci.edu/static/public/231/pamap2+physical+activity+monitoring.zip", "ROB-10", "pamap2.zip"))
    inner = zipfile.ZipFile(io.BytesIO(outer.read("PAMAP2_Dataset.zip")))
    A, H, y, who = [], [], [], []
    for name in sorted(n for n in inner.namelist() if "/Protocol/subject" in n and n.endswith(".dat")):
        d = pd.read_csv(inner.open(name), sep=" ", header=None).interpolate(limit_direction="both")
        lab = d[1].to_numpy()
        acc = d[[c + i for c in UNITS.values() for i in range(3)]].to_numpy(float)   # (t, 9)
        hr = d[2].to_numpy(float)
        edges = np.flatnonzero(np.diff(lab) != 0) + 1
        for a, b in zip(np.r_[0, edges], np.r_[edges, len(lab)]):
            if lab[a] not in ACTS:
                continue
            for s in range(a + CUT, b - CUT - N + 1, STEP):
                A.append(acc[s:s + N]), H.append(hr[s:s + N]), y.append(lab[a]), who.append(int(name[-7:-4]))
    A, H, y, who = np.stack(A).astype(np.float32), np.stack(H).astype(np.float32), np.array(y), np.array(who)
    np.savez_compressed(store, A=A, H=H, y=y, who=who)
    return A, H, y, who


def unit_features(a):
    """(n, 512, 3) accelerations of one unit -> (n, 39)."""
    s = np.concatenate([a, np.linalg.norm(a, axis=2, keepdims=True)], 2)          # x, y, z, magnitude
    psd = np.abs(np.fft.rfft(s, axis=1)) ** 2 / N
    p = psd / np.maximum(psd.sum(1, keepdims=True), 1e-12)
    f = np.fft.rfftfreq(N, 1 / 100)
    cols = [s.mean(1), np.median(s, 1), s.std(1, ddof=1), np.abs(s).max(1), np.abs(s).sum(1), (psd ** 2).sum(1),
            -(p * np.log(np.maximum(p, 1e-12))).sum(1), f[psd.argmax(1)],
            psd[:, f <= 2.75].sum(1) / np.maximum(psd[:, f <= 5].sum(1), 1e-12)]
    c = a - a.mean(1, keepdims=True)
    sd = np.sqrt((c ** 2).sum(1))
    corr = [(c[:, :, i] * c[:, :, j]).sum(1) / np.maximum(sd[:, i] * sd[:, j], 1e-12) for i, j in ((0, 1), (0, 2), (1, 2))]
    return np.concatenate([np.concatenate(cols, 1), np.stack(corr, 1)], 1)


A, H, act, person = load()
codes = sorted(ACTS)
y = np.searchsorted(codes, act)
names = [f"{k}_{ax}" for k in ("mean", "median", "std", "peak", "absint", "energy", "entropy", "domfreq", "powratio") for ax in ("x", "y", "z", "mag")]
names += ["corr_xy", "corr_xz", "corr_yz"]
Xv = {u: pd.DataFrame(unit_features(A[:, :, 3 * i:3 * i + 3].astype(float)), columns=names) for i, u in enumerate(UNITS)}
Xv["heart"] = pd.DataFrame({"hr_mean": H.mean(1), "hr_gradient": H[:, -1] - H[:, 0]})
print({u: x.shape for u, x in Xv.items()}, "windows per activity:", np.bincount(y), "per person:", np.bincount(person)[101:])
PUB = {"Reiss 2014 (thesis, Table 4.9), all 12 activities, leave one person out: kNN (k = 7)": 0.8924, "... boosted C4.5": 0.8796,
       "... bagging C4.5": 0.8554, "... naive Bayes": 0.8365, "... C4.5 decision tree": 0.8244,
       "... F-measure, kNN": 0.9110, "... F-measure, boosted C4.5": 0.8928}
two_designs("ROB-10", "Activity from three body-worn inertial units and a heart-rate monitor", Xv, y, "multiclass", "accuracy", HERE,
            labels={"hand": "wrist IMU", "chest": "chest IMU", "ankle": "ankle IMU", "heart": "heart-rate monitor"}, groups=person,
            class_names=[ACTS[c] for c in codes], extra=("macro_f1",),
            paper="Reiss A., Stricker D. (2012). Introducing a new benchmarked dataset for activity monitoring. 16th International Symposium on "
                  "Wearable Computers, 108-109; benchmark tables in Reiss A. (2014), Personalized mobile physical activity monitoring for "
                  "everyday life, PhD thesis, TU Kaiserslautern",
            published=PUB,
            split_label="People kept whole: the test part holds one or two of the nine people, never seen in training",
            notes=["The benchmark's leave-one-person-out results are the mean of nine folds (eight people to train, one to test); ours are one "
                   "split with people held out, and ten more such splits. Both measure accuracy on people never seen in training.",
                   "Features follow the thesis without its 16 features that combine units and its two age-normalised heart-rate features, so "
                   "that each feature belongs to one sensor (119 inputs instead of 137)."])

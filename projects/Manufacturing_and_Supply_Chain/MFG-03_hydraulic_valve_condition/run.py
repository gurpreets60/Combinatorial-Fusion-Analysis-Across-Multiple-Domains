"""MFG-03: hydraulic valve condition. A hydraulic test rig repeated 2,205 constant load cycles of 60 seconds while the
condition of four components was varied; 17 sensors (six pressures and the motor power at 100 Hz, two volume flows at 10 Hz,
four temperatures, vibration, efficiency, cooling efficiency and cooling power at 1 Hz) were recorded through every cycle.
Predict the switching condition of the main valve: optimal (100%), small lag (90%), severe lag (80%), close to total
failure (73%). Each cycle is summarised by six statistics per sensor; the conditions were set in blocks of about ten
consecutive cycles, so whole blocks are kept on one side of every split.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-03_hydraulic_valve_condition/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/447/condition+monitoring+of+hydraulic+systems.zip", "MFG-03"))
SENSORS = ["PS1", "PS2", "PS3", "PS4", "PS5", "PS6", "EPS1", "FS1", "FS2", "TS1", "TS2", "TS3", "TS4", "VS1", "SE", "CE", "CP"]

cols = {}
for s in SENSORS:                                                  # one sensor at a time: the 100 Hz files are 2,205 x 6,000
    V = pd.read_csv(d / f"{s}.txt", sep="\t", header=None).to_numpy(np.float32)
    fifth = V.shape[1] // 5
    cols[f"{s}_mean"], cols[f"{s}_sd"] = V.mean(1), V.std(1)
    cols[f"{s}_min"], cols[f"{s}_max"] = V.min(1), V.max(1)
    cols[f"{s}_median"] = np.median(V, 1)
    cols[f"{s}_drift"] = V[:, -fifth:].mean(1) - V[:, :fifth].mean(1)   # end of the cycle minus its start
X = pd.DataFrame(cols)

profile = np.loadtxt(d / "profile.txt")
valve = profile[:, 1]
levels = [100.0, 90.0, 80.0, 73.0]
classes = ["optimal (100%)", "small lag (90%)", "severe lag (80%)", "close to failure (73%)"]
y = np.array([levels.index(v) for v in valve])
blocks = np.cumsum(np.r_[0, (valve[1:] != valve[:-1]).astype(int)])   # runs of cycles with the same valve condition

run_project(
    "MFG-03", "Hydraulic valve condition", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes, groups=blocks,
    paper="Helwig N., Pignanelli E., Schutze A. (2015). Condition monitoring of a complex hydraulic system using "
          "multivariate statistics. 2015 IEEE International Instrumentation and Measurement Technology Conference "
          "(I2MTC), 210-215, paper PPS1-39",
    published={"Helwig et al. 2015, their feature extraction and classifiers, accuracy on the valve condition "
               "(the data's own documentation records 'perfect classification achieved' for the cooler and the valve)": 1.0},
    notes=["The valve is one of the two easy targets of this rig: the paper reports perfect classification of it, so there "
           "is no headroom above 1.0 for a combination to find. The hard target of the same rig is the accumulator "
           "(9.6% error in this paper, 0.35% in Schneider et al. 2017); it is part of MS-05, which predicts all four "
           "components and the stability flag.",
           f"The conditions were set in blocks of about ten consecutive cycles: {blocks.max() + 1} blocks of constant valve "
           f"condition. Neighbouring cycles of one block are nearly identical, so a split that cut through a block would "
           f"leak; whole blocks are drawn instead, here and in the bootstrap and the ten extra splits.",
           "Each cycle is summarised by the mean, standard deviation, minimum, maximum, median and within-cycle drift "
           "(the last fifth minus the first fifth) of each of the 17 sensors: 102 inputs. The paper extracts its features "
           "differently, by Pearson correlation with the target, which is a choice made on labels; ours are fixed in "
           "advance and the same for every target.",
           "The other conditions of the rig (cooler, pump leakage, accumulator, stability) are not inputs here: they are "
           "other targets of the same experiment."])

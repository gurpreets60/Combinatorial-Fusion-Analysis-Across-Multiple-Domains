"""ROB-06: human activity recognition with a smartphone (Genoa). 30 volunteers wore a phone on the waist; 10,299
windows of 2.56 s, 561 features from the accelerometer and gyroscope; predict walking, walking upstairs, walking
downstairs, sitting, standing or lying. Official split by person: 21 people (7,352 windows) for training, 9 people
(2,947) for testing; the folds inside the training part are by person too.
Measure: accuracy, as in Anguita et al. (2013); macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Robotics/ROB-06_human_activity_recognition_smartphone/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, official

HERE = Path(__file__).resolve().parent
d = unzip(unzip(fetch("https://archive.ics.uci.edu/static/public/240/human+activity+recognition+using+smartphones.zip", "ROB-06"))
          / "UCI HAR Dataset.zip") / "UCI HAR Dataset"


def part(p):
    X = pd.read_csv(d / p / f"X_{p}.txt", sep=r"\s+", header=None)
    y = np.loadtxt(d / p / f"y_{p}.txt", dtype=int) - 1
    who = np.loadtxt(d / p / f"subject_{p}.txt", dtype=int)
    return X, y, who


(Xa, ya, wa), (Xb, yb, wb) = part("train"), part("test")
X = pd.concat([Xa, Xb], ignore_index=True)
X.columns = [f"f{i + 1}" for i in range(X.shape[1])]       # the names in features.txt repeat, so numbers are used
y, who = np.concatenate([ya, yb]), np.concatenate([wa, wb])
test = np.arange(len(ya), len(y))
classes = ["walking", "walking upstairs", "walking downstairs", "sitting", "standing", "lying"]

rep = official(X, y, "multiclass", "svm", ["accuracy"], test)
run_project(
    "ROB-06", "Human activity recognition (smartphone)", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    groups=who, test_index=test, split_label="The data set's official split by person (21 people for training, 9 for testing)",
    class_names=classes,
    paper="Anguita D., Ghio A., Oneto L., Parra X., Reyes-Ortiz J.L. (2013). A public domain dataset for human activity "
          "recognition using smartphones. ESANN 2013, 437-442",
    published={"Anguita et al. 2013: multiclass SVM, official test people, accuracy": 0.96},
    reproduced={"our SVM (RBF kernel) on the official split": fmt(rep)},
    notes=["The test people never appear in training, and the 5 folds inside the training part keep each person in one "
           "fold.",
           "Official split, so no extra splits."])

"""MED-23: cardiac arrhythmia (Ankara). 452 patients, 279 inputs (age, sex, height, weight and 275 measures from the
12-lead ECG: wave widths, intervals, axes, amplitudes); predict the cardiologist's class: normal (245) or one of 12 kinds
of arrhythmia present in the file (from 50 down to 2 patients).
Measure: accuracy, as in Güvenir et al. (1997); macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-23_cardiac_arrhythmia/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from sklearn.impute import SimpleImputer
from sklearn.model_selection import StratifiedKFold
from sklearn.naive_bayes import CategoricalNB
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import KBinsDiscretizer

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/5/arrhythmia.zip", "MED-23"))
df = pd.read_csv(d / "arrhythmia.data", header=None, na_values="?")
names = {1: "normal", 2: "ischemic changes", 3: "old anterior infarction", 4: "old inferior infarction",
         5: "sinus tachycardia", 6: "sinus bradycardia", 7: "ventricular premature contraction",
         8: "supraventricular premature contraction", 9: "left bundle branch block", 10: "right bundle branch block",
         14: "left ventricular hypertrophy", 15: "atrial fibrillation or flutter", 16: "others"}
code = df.pop(279).to_numpy()
present = np.unique(code)
y = np.searchsorted(present, code)
X = df.drop(columns=13)                     # the J angle: missing for 376 of 452
X.columns = [f"f{c + 1}" for c in X.columns]

rep = {m: kfold(X, y, "multiclass", m, ["accuracy"], folds=10) for m in ("nb", "knn")}


def binned_nb(bins=10):
    """Naive Bayes on inputs cut into equal-width bins (cuts fitted on each training fold), the same 10 folds as kfold."""
    acc = []
    for tr, te in StratifiedKFold(10, shuffle=True, random_state=0).split(X, y):
        m = make_pipeline(SimpleImputer(strategy="median"), KBinsDiscretizer(bins, encode="ordinal", strategy="uniform"),
                          CategoricalNB(min_categories=bins)).fit(X.iloc[tr], y[tr])
        acc.append(float((m.predict(X.iloc[te]) == y[te]).mean()))
    return f"accuracy {np.mean(acc):.4f} (sd {np.std(acc, ddof=1):.4f})"


reproduced = {f"our {m}, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()}
reproduced["our naive Bayes on inputs cut into 10 equal-width bins, the same folds"] = binned_nb()
run_project(
    "MED-23", "Cardiac arrhythmia", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=[names[c] for c in present],
    paper="Güvenir H.A., Acar B., Demiröz G., Çekin A. (1997). A supervised machine learning algorithm for arrhythmia "
          "analysis. Computers in Cardiology 1997, 433-436",
    published={"Güvenir et al. 1997: VFI5, 10-fold cross-validation, accuracy": 0.62,
               "... naive Bayes": 0.50, "... nearest neighbour": 0.53},
    reproduced=reproduced,
    notes=["Classes 11-13 (atrioventricular blocks) have no patients in the file; 13 classes remain, three with 5 or fewer "
           "patients, so some test parts lack a class.",
           "The J angle (missing for 376 patients) is left out; the few other missing values get the training median.",
           "Our nb is Gaussian naive Bayes. It fails here (0.13, below the 0.54 share of normal patients): 53 to 138 of the "
           "278 inputs are constant within each class, so their fitted spread is near zero and one differing value rules a "
           "class out. Naive Bayes on binned inputs avoids this. Which form the paper used could not be checked.",
           "452 rows: small, so 10 extra splits."])

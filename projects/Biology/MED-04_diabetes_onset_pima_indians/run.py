"""MED-04: diabetes onset (Pima Indians). 768 women, 8 clinical inputs; predict a positive diabetes test.
Measure: accuracy, as in Xu et al. (2026), the paper whose model selection we use. AUC and MCC also reported.
Run: .venv/bin/python -I projects/Biology/MED-04_diabetes_onset_pima_indians/run.py   (add --quick to skip the repeated splits)"""
import sys
from pathlib import Path

import numpy as np

from cfa import run_project
from cfa.data import openml

HERE = Path(__file__).resolve().parent
df, target = openml(37, "MED-04")                      # OpenML 37 = the UCI Pima Indians diabetes data
y = (df.pop(target) == "tested_positive").astype(int).to_numpy()
for c in ["plas", "pres", "skin", "insu", "mass"]:    # glucose, blood pressure, skin fold, insulin, BMI: 0 means not measured
    df[c] = df[c].replace(0, np.nan)

quick = "--quick" in sys.argv
run_project(
    "MED-04", "Diabetes onset (Pima Indians)", df, y, "binary", "accuracy", HERE, extra=("auc", "mcc"),
    paper="Xu et al. (2026), Diversity-aware ensemble of quantum-classical models via combinatorial fusion, arXiv:2610.13808 (Tables II, IV)",
    published={"Xu et al. 2026: best single model (AdaBoost, SVM RBF or StrongEnt), found on their 15% test part": 0.7845,
               "Xu et al. 2026: best combination (AdaBoost + StrongEnt + BasicEnt; ASC or WSCP), found on the test part": 0.8448,
               "Azzahra et al. 2025: SMOTE + XGBoost (cited by Xu et al.)": 0.7460,
               "Sheoran et al. 2025: SMOTE + quantum SVM (cited by Xu et al.)": 0.7550,
               "Rahutomo et al. 2025: logistic regression (cited by Xu et al.)": 0.7773},
    repeats=0 if quick else None, xu_repeats=0 if quick else 20,
    notes=["Zeros in glucose (5 women), blood pressure (35), skin fold (227), insulin (374) and BMI (11) are physically impossible "
           "and mark values not measured; they are set to missing and filled with the training median inside each fold. "
           "Xu et al. say they fill missing values with the mean; they do not say whether they treat these zeros as missing.",
           "Accuracy needs a cut on the fused score: it is the cut that maximises accuracy on the training part (out of fold); "
           "in the replica of Xu et al.'s protocol, on their validation part.",
           "Xu et al. choose five models on a 15% validation part and report the best single model and the best combination "
           "as found on their 15% test part (116 women); our main protocol makes every choice on the training part."])

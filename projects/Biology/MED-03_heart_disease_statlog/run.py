"""MED-03: heart disease (Statlog). 270 patients, 13 clinical inputs; predict the presence of heart disease.
Measure: AUC, as in Xu et al. (2026), the paper whose model selection we use. Accuracy and MCC also reported.
Run: .venv/bin/python -I projects/Biology/MED-03_heart_disease_statlog/run.py          (add --quick to skip the repeated splits)"""
import sys
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
COLS = ["age", "sex", "chest_pain", "rest_bp", "cholesterol", "fasting_sugar", "rest_ecg", "max_hr", "angina",
        "st_depression", "st_slope", "vessels", "thal", "class"]
NOMINAL = ["chest_pain", "rest_ecg", "thal"]          # heart.doc: attributes 3, 7 and 13 are nominal (one column per level)

d = unzip(fetch("https://archive.ics.uci.edu/static/public/145/statlog+heart.zip", "MED-03"))
df = pd.read_csv(d / "heart.dat", sep=r"\s+", header=None, names=COLS)
df[NOMINAL] = df[NOMINAL].astype(int).astype(str)
y = (df.pop("class") == 2).astype(int).to_numpy()     # 2 = presence, 1 = absence

quick = "--quick" in sys.argv
run_project(
    "MED-03", "Heart disease (Statlog)", df, y, "binary", "auc", HERE, extra=("accuracy", "mcc"),
    paper="Xu et al. (2026), Diversity-aware ensemble of quantum-classical models via combinatorial fusion, arXiv:2610.13808 (Tables II, IV)",
    published={"Xu et al. 2026: best single model (TTN, a quantum circuit), found on their 15% test part": 0.9106,
               "Xu et al. 2026: best combination (AdaBoost + TTN + H RY cyc + QAOA; ASC or WSCP), found on the test part": 0.9444,
               "Qi et al. 2021: cost-sensitive ensemble (cited by Xu et al.)": 0.8799,
               "Mukherjee et al. 2017: SVM (cited by Xu et al.)": 0.8985,
               "Heidari et al. 2022: hybrid quantum network and random forest (cited by Xu et al.)": 0.9164},
    repeats=0 if quick else None, xu_repeats=0 if quick else 20,
    notes=["Xu et al. choose five models on a 15% validation part and report the best single model and the best combination "
           "as found on their 15% test part (about 41 patients); our main protocol makes every choice on the training part's "
           "out-of-fold scores and tests once. The section on their protocol repeats it with our ten classical models.",
           "Nominal inputs (chest pain type, resting ECG, thal) are one-hot encoded; Xu et al. ordinal-encode categories.",
           "Their pool has 29 models, 20 of them quantum circuits; ours has ten classical models."])

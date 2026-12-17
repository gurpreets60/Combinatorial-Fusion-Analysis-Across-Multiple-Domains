"""MS-02: heart disease across four hospitals (Cleveland Clinic; Hungarian Institute of Cardiology, Budapest; University
Hospitals Zurich and Basel; V.A. Medical Center, Long Beach). Inputs: age, sex, chest-pain type, resting blood pressure,
cholesterol, fasting blood sugar, resting ECG, maximum heart rate, exercise angina, ST depression and slope; predict
angiographic heart disease (more than 50% narrowing of a major vessel).
Design (as Detrano et al. 1989): every model is trained and every CFA choice is made on Cleveland (303 patients); the
other hospitals are each scored once: Budapest (294), Switzerland (123), Long Beach (200).
Left out: the number of vessels seen by fluoroscopy and the thallium test, missing for 65-99% of patients outside
Cleveland. Cholesterol 0 (every Swiss patient) means not measured.
Measure: AUC per hospital (shares of disease differ a lot: 36% in Budapest, 94% in Switzerland, 75% in Long Beach).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MS-02_heart_disease_across_four_hospitals/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/45/heart+disease.zip", "MS-02"))
cols = ["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"]


def read(f):
    t = pd.read_csv(d / f, header=None, names=cols, na_values="?")
    t["chol"] = t["chol"].replace(0, np.nan)
    t["cp"] = t["cp"].map({1: "typical angina", 2: "atypical angina", 3: "non-anginal pain", 4: "no pain"})
    return t.drop(columns=["ca", "thal"])


home = read("processed.cleveland.data")
paper = ("Detrano R., Janosi A., Steinbrunn W., Pfisterer M., Schmid J.J., Sandhu S., Guppy K.H., Lee S., Froelicher V. "
         "(1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. "
         "The American Journal of Cardiology 64(5), 304-310")
for name, f, place in (("budapest", "processed.hungarian.data", "Budapest"), ("switzerland", "processed.switzerland.data", "Zurich and Basel"),
                       ("long_beach", "processed.va.data", "Long Beach VA")):
    away = read(f)
    df = pd.concat([home, away], ignore_index=True)
    y = (df.pop("num") > 0).astype(int).to_numpy()
    test = np.arange(len(home), len(df))
    run_project(
        "MS-02", f"Heart disease: trained in Cleveland, tested in {place}", df, y, "binary", "auc", HERE / name, phase=2,
        test_index=test, split_label=f"Train on Cleveland (303 patients), test once on {place} ({len(away)})", paper=paper,
        published={"Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked": "not checked"},
        notes=["Missing values at the other hospitals get Cleveland's median (fitted on Cleveland only).",
               "Fixed test sets, so no extra splits."])
index(HERE, "MS-02 Heart disease: trained in Cleveland, tested in three other hospitals")

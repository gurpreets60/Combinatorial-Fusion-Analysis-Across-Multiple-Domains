"""MED-05: diabetes from a health survey (CDC BRFSS 2015). 253,680 telephone-survey answers, 21 inputs (blood pressure,
cholesterol, BMI, smoking, stroke, heart disease, activity, diet, alcohol, health care, general, mental and physical
health, walking difficulty, sex, age, education, income); predict diabetes or prediabetes (35,346).
Measure: AUC, as in Xie et al. (2019).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-05_diabetes_from_a_health_survey_brfss/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/891/data.csv", "MED-05", "data.csv"))
y = df.pop("Diabetes_binary").to_numpy()
X = df.drop(columns="ID")

run_project(
    "MED-05", "Diabetes from a health survey (BRFSS)", X, y, "binary", "auc", HERE, phase=2,
    paper="Xie Z., Nikolayeva O., Luo J., Li D. (2019). Building risk prediction models for type 2 diabetes using machine "
          "learning techniques. Preventing Chronic Disease 16, E130",
    published={"Xie et al. 2019 (abstract): six models on BRFSS 2014 (138,146 people), AUC from": 0.7182, "... to": 0.7949},
    notes=["Approximate comparison: Xie et al. used the 2014 survey and type 2 diabetes only; this file is the 2015 survey "
           "with diabetes and prediabetes together, and fewer inputs.",
           "253,680 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

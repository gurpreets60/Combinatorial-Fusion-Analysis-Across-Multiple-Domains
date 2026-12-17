"""MED-12: cervical-cancer biopsy result (Caracas). 858 women, 32 risk factors and history items (age, sexual partners,
pregnancies, smoking, contraception, sexually transmitted diseases, earlier diagnoses); predict a positive biopsy (55).
The three other screening tests (Hinselmann, Schiller, cytology) are left out: like the biopsy they are outcomes.
Measure: AUC; average precision also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-12_cervical_cancer_biopsy_result/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/383/cervical+cancer+risk+factors.zip", "MED-12"))
df = pd.read_csv(d / "risk_factors_cervical_cancer.csv", na_values="?")
y = df.pop("Biopsy").to_numpy()
X = df.drop(columns=["Hinselmann", "Schiller", "Citology"])

run_project(
    "MED-12", "Cervical-cancer biopsy result", X, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Fernandes K., Cardoso J.S., Fernandes J. (2017). Transfer learning with partial observability applied to cervical "
          "cancer screening. Pattern Recognition and Image Analysis (IbPRIA 2017), Lecture Notes in Computer Science 10255, 243-250",
    published={"Fernandes et al. 2017: AUC for each of the four screening outcomes; no open copy of its numbers could be checked": "not checked"},
    notes=["12% of the values are missing (women declined some questions); two columns (time since the first and the last "
           "STD diagnosis) are 92% missing. Numbers get the training median.",
           "55 positive biopsies: small, so 10 extra splits."])

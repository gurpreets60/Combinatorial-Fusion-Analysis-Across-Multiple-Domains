"""MED-09: paediatric appendicitis diagnosis (Regensburg). 780 children admitted with abdominal pain, 52 inputs (age, sex,
body size, symptoms, clinical scores, blood and urine tests, ultrasound findings); predict appendicitis (463).
Measure: AUC (AUROC); average precision (AUPR) also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-09_paediatric_appendicitis_diagnosis/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/938/data.csv", "MED-09", "data.csv"), sep=None, engine="python")
df = df[df["Diagnosis"].notna()].reset_index(drop=True)
y = (df.pop("Diagnosis") == "appendicitis").astype(int).to_numpy()
X = df.drop(columns=["Length_of_Stay", "Management", "Severity", "Diagnosis_Presumptive",    # known only later, or other answers
                    "US_Number"])                                                           # an image id

run_project(
    "MED-09", "Paediatric appendicitis diagnosis", X, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., "
          "Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable "
          "ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042",
    published={"Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC": 0.80,
               "... AUPR": 0.92},
    notes=["The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), "
           "including the ultrasound findings written down by the clinicians, so the numbers are related, not the same experiment.",
           "Left out: length of stay, management and severity (known only later or other answers) and the presumptive "
           "diagnosis (the clinician's own guess).",
           "The ultrasound image number is left out: it is an id, yet it carries the order of recruitment (99% of the "
           "last 100 children in the file have appendicitis, 44% of the first 100). With it, XGBoost's 5-fold AUC was "
           "0.992; without it 0.984 (logistic regression 0.966 either way).",
           "Many inputs are missing for some children (ultrasound findings especially): numbers get the training median, "
           "categories a 'missing' level.",
           "780 rows: small, so 10 extra splits."])

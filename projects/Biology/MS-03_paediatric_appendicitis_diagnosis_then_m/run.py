"""MS-03: paediatric appendicitis in three linked steps (Regensburg, 780 children admitted with abdominal pain, 52 inputs:
age, sex, body size, symptoms, clinical scores, blood and urine tests, ultrasound findings).
  Step 1: appendicitis or not (463 of 780)
  Step 2: surgical or conservative management (297 surgical), with step 1's score as an input
  Step 3: complicated or uncomplicated (119 complicated), with the scores of steps 1 and 2
Each step: AUC (AUROC), with average precision (AUPR) also reported. Chain design: cfa/chain.py (one split; earlier scores
passed on out of fold; the chain also run passing the best single model on, for the end-to-end comparison).
Phase 2: five very different models, selection by the knee of cognitive diversity only. 780 rows: 10 extra splits.
Run: .venv/bin/python -I projects/Biology/MS-03_paediatric_appendicitis_diagnosis_then_m/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch
from cfa.chain import run_chain

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/938/data.csv", "MED-09", "data.csv"), sep=None, engine="python")
df = df[df["Diagnosis"].notna()].reset_index(drop=True)
diagnosis = (df["Diagnosis"] == "appendicitis").astype(int).to_numpy()
surgical = (df["Management"] != "conservative").astype(int).to_numpy()   # primary or secondary surgical, simultaneous appendectomy
complicated = (df["Severity"] == "complicated").astype(int).to_numpy()
X = df.drop(columns=["Diagnosis", "Management", "Severity", "Length_of_Stay",    # the answers, and what is known only later
                     "Diagnosis_Presumptive", "US_Number"])                       # the clinician's guess; an image id (MED-09)
paper = ("Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., "
         "Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-"
         "based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042")
steps = [
    {"name": "1_diagnosis", "title": "appendicitis or not", "y": diagnosis, "task": "binary", "metric": "auc", "extra": ("ap",),
     "published": {"Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC": 0.80,
                   "... AUPR": 0.92}},
    {"name": "2_management", "title": "surgical or conservative management", "y": surgical, "task": "binary", "metric": "auc",
     "extra": ("ap",), "published": {"Marcinkevičs et al. 2024: management, AUROC and AUPR (no open copy of the numbers checked)": "not checked"}},
    {"name": "3_severity", "title": "complicated or uncomplicated", "y": complicated, "task": "binary", "metric": "auc",
     "extra": ("ap",), "published": {"Marcinkevičs et al. 2024: severity, AUROC and AUPR (no open copy of the numbers checked)": "not checked"}},
]
run_chain("MS-03", "Paediatric appendicitis: diagnosis, then management, then severity", X, steps, HERE, paper=paper,
          notes=["Inputs as in MED-09 (52). Step 1 asks MED-09's question on the same random split (seed 0), but the training "
                 "items are kept in file order, so its folds, and its numbers, differ slightly from MED-09's own run.",
                 "Management: surgical = primary surgical (270), secondary surgical (26) or simultaneous appendectomy (1); "
                 "conservative 483. Severity: complicated 119 (all treated surgically); uncomplicated 661, which includes the "
                 "317 children without appendicitis, as in the paper.",
                 "The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 "
                 "children), so the numbers are related, not the same experiment.",
                 "Missing inputs: numbers get the training median, categories a 'missing' level."])

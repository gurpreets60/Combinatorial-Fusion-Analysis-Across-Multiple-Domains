"""MED-25: children's bone-marrow transplant survival (Wroclaw). 187 children given stem cells from an unrelated donor;
29 inputs known at the transplant (ages, sexes, blood groups and CMV status of donor and recipient, disease and risk
group, HLA match, stem-cell source, cell doses, body mass); predict death during follow-up (85 died).
Measure: AUC; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-25_children_s_bone_marrow_transplant_surviv/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/565/bone+marrow+transplant+children.zip", "MED-25"))
df = pd.DataFrame(arff.loadarff(d / "bone-marrow.arff")[0])
for c in df.columns:
    if df[c].dtype == object:
        df[c] = df[c].str.decode("utf-8").replace("?", np.nan)
y = df.pop("survival_status").astype(int).to_numpy()
after = ["survival_time", "Relapse", "aGvHDIIIIV", "extcGvHD", "ANCrecovery", "PLTrecovery", "time_to_aGvHD_III_IV"]
X = df.drop(columns=after)

run_project(
    "MED-25", "Children's bone-marrow transplant survival", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Sikora M., Wróbel Ł., Gudyś A. (2019). GuideR: a guided separate-and-conquer rule learning in classification, "
          "regression, and survival settings. Knowledge-Based Systems 173, 1-14",
    published={"Sikora et al. 2019 learn survival rules on these children; no single accuracy or AUC to compare": "not comparable"},
    notes=["Left out: the survival time (it gives the answer away) and six events after the transplant (relapse, acute "
           "and chronic graft-versus-host disease, neutrophil and platelet recovery). They would make this a look back, "
           "not a prediction at the transplant.",
           "Coded inputs (disease, blood groups, match grades) are treated as categories; missing ones get a 'missing' level.",
           "187 rows: small, so 10 extra splits."])

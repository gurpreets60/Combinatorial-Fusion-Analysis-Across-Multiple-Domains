"""MED-19: mammographic mass malignancy. 961 masses seen on full-field digital mammograms (Erlangen, 2003-2006): the
patient's age and the radiologist's description (shape, margin, density); predict malignancy (445) from biopsy or
follow-up. The BI-RADS assessment is left out: it is the radiologist's own verdict.
Measure: AUC, as in Elter et al. (2007); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-19_mammographic_mass_malignancy/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/161/mammographic+mass.zip", "MED-19"))
df = pd.read_csv(d / "mammographic_masses.data", header=None, na_values="?",
                 names=["birads", "age", "shape", "margin", "density", "severity"])
y = df.pop("severity").to_numpy()
X = df.drop(columns="birads")
for c in ("shape", "margin"):
    X[c] = X[c].map(lambda v: "missing" if pd.isna(v) else str(int(v)))     # codes without an order

run_project(
    "MED-19", "Mammographic mass malignancy", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Elter M., Schulz-Wendtland R., Wittenberg T. (2007). The prediction of breast cancer biopsy outcomes using two CAD "
          "approaches that both emphasize an intelligible decision process. Medical Physics 34(11), 4164-4172",
    published={"Elter et al. 2007 (abstract): case-based reasoning, AUC, on 2,100 DDSM masses": 0.89,
               "... decision tree, AUC": 0.87},
    notes=["The paper's AUCs come from 2,100 masses of the DDSM database; this file holds 961 masses from the authors' own "
           "clinic, so the numbers are related, not the same experiment.",
           "131 masses have a missing value: age and density get the training median, shape and margin a 'missing' level.",
           "961 rows: small, so 10 extra splits."])

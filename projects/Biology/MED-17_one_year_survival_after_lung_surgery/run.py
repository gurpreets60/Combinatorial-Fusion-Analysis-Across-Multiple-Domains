"""MED-17: one-year survival after lung surgery (Wroclaw, 2007-2011). 470 lung-cancer patients, 16 inputs before surgery
(diagnosis code, lung function FVC and FEV1, performance status, symptoms, tumour size, diabetes, heart attack, artery
disease, smoking, asthma, age); predict death within a year (70).
Measure: G-mean (the geometric mean of sensitivity and specificity), as in Zięba et al. (2014); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-17_one_year_survival_after_lung_surgery/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/277/thoracic+surgery+data.zip", "MED-17"))
df = pd.DataFrame(arff.loadarff(d / "ThoraricSurgery.arff")[0])
for c in df.columns:
    if df[c].dtype == object:
        df[c] = df[c].str.decode("utf-8")
y = (df.pop("Risk1Yr") == "T").astype(int).to_numpy()

run_project(
    "MED-17", "One-year survival after lung surgery", df, y, "binary", "gmean", HERE, phase=2, extra=("auc",),
    paper="Zięba M., Tomczak J.M., Lubicz M., Świątek J. (2014). Boosted SVM for extracting rules from imbalanced data in "
          "application to prediction of the post-operative life expectancy in the lung cancer patients. Applied Soft "
          "Computing 14, 99-108",
    published={"Zięba et al. 2014: boosted SVM, G-mean; no open copy of its numbers could be checked": "not checked"},
    notes=["The G-mean needs a cut: it is chosen on the training part's out-of-fold scores, as for every label measure.",
           "470 rows: small, so 10 extra splits."])

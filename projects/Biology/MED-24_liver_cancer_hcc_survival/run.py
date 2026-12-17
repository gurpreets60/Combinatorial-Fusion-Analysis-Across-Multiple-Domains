"""MED-24: liver-cancer (hepatocellular carcinoma) survival (Coimbra). 165 patients, 49 inputs at diagnosis (risk factors,
symptoms, performance status, blood tests, tumour nodules and size); predict death within one year (63 died).
Measure: accuracy; F1 for death also reported (the catalog's two measures).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-24_liver_cancer_hcc_survival/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/423/hcc+survival.zip", "MED-24"))
df = pd.read_csv(d / "hcc-survival" / "hcc-data.txt", header=None, na_values="?")
y = 1 - df.pop(49).to_numpy()                 # the file codes 1 = lives, 0 = dies; here 1 = died within a year
df.columns = [f"x{c + 1}" for c in df.columns]

run_project(
    "MED-24", "Liver-cancer (HCC) survival", df, y, "binary", "accuracy", HERE, phase=2, extra=("f1",),
    paper="Santos M.S., Abreu P.H., García-Laencina P.J., Simão A., Carvalho A. (2015). A new cluster-based oversampling "
          "method for improving survival prediction of hepatocellular carcinoma patients. Journal of Biomedical "
          "Informatics 58, 49-59",
    published={"Santos et al. 2015: accuracy and F-measure of their oversampling with a neural network; no open copy of "
               "the numbers could be checked": "not checked"},
    notes=["10% of the values are missing: numbers get the training median.",
           "The paper's oversampling (k-means plus SMOTE) is not used: every model here sees the real patients only.",
           "165 rows: small, so 10 extra splits."])

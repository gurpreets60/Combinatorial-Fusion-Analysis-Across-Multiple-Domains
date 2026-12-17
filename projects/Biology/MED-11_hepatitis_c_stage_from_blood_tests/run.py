"""MED-11: hepatitis C stage from blood tests (Hannover). 615 people, age, sex and 10 laboratory values (albumin, ALP, ALT,
AST, bilirubin, cholinesterase, cholesterol, creatinine, GGT, protein); predict the category: blood donor (533), suspect
blood donor (7), hepatitis (24), fibrosis (21) or cirrhosis (30).
Measure: macro F1 (very uneven classes); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-11_hepatitis_c_stage_from_blood_tests/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/571/hcv+data.zip", "MED-11"))
df = pd.read_csv(d / "hcvdat0.csv").drop(columns="Unnamed: 0")
classes = ["0=Blood Donor", "0s=suspect Blood Donor", "1=Hepatitis", "2=Fibrosis", "3=Cirrhosis"]
y = df.pop("Category").map({c: i for i, c in enumerate(classes)}).to_numpy()

run_project(
    "MED-11", "Hepatitis C stage from blood tests", df, y, "multiclass", "macro_f1", HERE, phase=2, extra=("accuracy",),
    class_names=[c.split("=")[1] for c in classes],
    paper="Hoffmann G., Bietenbeck A., Lichtinghagen R., Klawonn F. (2018). Using machine learning techniques to generate "
          "laboratory diagnostic pathways: a case study. Journal of Laboratory and Precision Medicine 3, 58",
    published={"Hoffmann et al. 2018 build decision trees as diagnostic pathways; no single accuracy to compare could be checked": "not checked"},
    notes=["31 laboratory values are missing: filled with the training median.",
           "Only 7 suspect blood donors: with an 80/20 split the test part has 1 or 2, so macro F1 moves a lot between splits.",
           "615 rows: small, so 10 extra splits."])

"""BIO-03: yeast protein localization. 1,484 proteins, 8 scores computed from the amino-acid sequence (signal sequences,
membrane spans, nuclear signals, ...); predict the protein's place in the cell (10 classes, from 463 cytosolic to 5 in the
endoplasmic-reticulum lumen).
Measure: accuracy, as in Horton & Nakai (1996); macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-03_yeast_protein_localization/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/110/yeast.zip", "BIO-03"))
df = pd.read_csv(d / "yeast.data", sep=r"\s+", header=None,
                 names=["name", "mcg", "gvh", "alm", "mit", "erl", "pox", "vac", "nuc", "site"]).drop(columns="name")
classes = df["site"].value_counts().index.tolist()          # largest first
y = df.pop("site").map({c: i for i, c in enumerate(classes)}).to_numpy()

rep = {m: kfold(df, y, "multiclass", m, ["accuracy"], folds=10) for m in ("lr", "knn")}     # their set-up: 10-fold CV
run_project(
    "BIO-03", "Yeast protein localization", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes,
    paper="Horton P., Nakai K. (1996). A probabilistic classification system for predicting the cellular localization sites "
          "of proteins. Proceedings of the 4th International Conference on Intelligent Systems for Molecular Biology (ISMB-96), "
          "109-115 (10-fold cross-validation)",
    published={"Horton & Nakai 1996, their probabilistic system, accuracy over 10 classes": 0.55},
    reproduced={f"our {m}, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["Five proteins are in the smallest class (endoplasmic-reticulum lumen); with 80/20 splits it has 4 in training "
           "and 1 in the test part, so macro F1 moves a lot between splits.",
           "1,484 rows: small, so 10 extra splits."])

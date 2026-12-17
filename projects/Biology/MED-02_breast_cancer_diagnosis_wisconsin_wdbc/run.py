"""MED-02: breast-cancer diagnosis (Wisconsin diagnostic, WDBC). 569 fine-needle aspirates, 30 features of the cell nuclei
(mean, standard error and worst of 10 measures such as radius, texture and smoothness); predict malignant (212) or benign.
Measure: accuracy, as in Street et al. (1993); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-02_breast_cancer_diagnosis_wisconsin_wdbc/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/17/breast+cancer+wisconsin+diagnostic.zip", "MED-02"))
df = pd.read_csv(d / "wdbc.data", header=None)
feats = ["radius", "texture", "perimeter", "area", "smoothness", "compactness", "concavity", "concave_points", "symmetry", "fractal_dim"]
df.columns = ["id", "diagnosis"] + [f"{s}_{f}" for s in ("mean", "se", "worst") for f in feats]
y = (df.pop("diagnosis") == "M").astype(int).to_numpy()
X = df.drop(columns="id")

# their set-up: one separating plane on worst area, worst smoothness and mean texture, 10-fold CV repeated
three = X[["worst_area", "worst_smoothness", "mean_texture"]]
rep3 = [kfold(three, y, "binary", "lr", ["accuracy"], folds=10, seed=s)["accuracy"]["mean"] for s in range(10)]
rep30 = kfold(X, y, "binary", "lr", ["accuracy", "auc"], folds=10)
run_project(
    "MED-02", "Breast-cancer diagnosis (Wisconsin, WDBC)", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Street W.N., Wolberg W.H., Mangasarian O.L. (1993). Nuclear feature extraction for breast tumor diagnosis. "
          "Proceedings of SPIE 1905, Biomedical Image Processing and Biomedical Visualization, 861-870",
    published={"Street et al. 1993 (abstract): one separating plane on three features, 10-fold cross-validation accuracy": 0.97,
               "the data set's notes: the same plane, repeated 10-fold cross-validation": 0.975},
    reproduced={"our logistic regression on the same three features, 10-fold CV repeated 10 times: accuracy": f"{np.mean(rep3):.4f} (sd over repeats {np.std(rep3, ddof=1):.4f})",
                "our logistic regression on all 30 features, 10-fold CV": fmt(rep30)},
    notes=["Their plane comes from a linear program (MSM-T); a logistic regression is the closest of our models.",
           "569 rows: small, so 10 extra splits."])

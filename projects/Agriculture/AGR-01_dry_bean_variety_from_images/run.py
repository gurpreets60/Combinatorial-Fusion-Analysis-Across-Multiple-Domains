"""AGR-01: dry-bean variety from images. 13,611 grains of 7 registered varieties (Turkey), 16 shape inputs measured from
images; predict the variety. The first multiclass project.
Measure: accuracy, as in Koklu & Ozkan (2020); macro F1 and MCC also reported.
Multiclass CFA follows the lab's earlier code (~/quantumstd1/cfa.py): a class's rank is its place within the grain, and the
rank-score function is built from each grain's top score.
Run: .venv/bin/python -I projects/Agriculture/AGR-01_dry_bean_variety_from_images/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/602/dry+bean+dataset.zip", "AGR-01"))
df = pd.read_excel(d / "DryBeanDataset" / "Dry_Bean_Dataset.xlsx")
classes = sorted(df["Class"].unique())
y = df.pop("Class").map({c: i for i, c in enumerate(classes)}).to_numpy()

rep = kfold(df, y, "multiclass", "svm", ["accuracy", "macro_f1"], folds=10)     # their set-up: 10-fold cross-validation
run_project(
    "AGR-01", "Dry-bean variety from images", df, y, "multiclass", "accuracy", HERE, extra=("macro_f1", "mcc"),
    class_names=classes,
    paper="Koklu M., Ozkan I.A. (2020). Multiclass classification of dry beans using computer vision and machine learning "
          "techniques. Computers and Electronics in Agriculture 174, 105507 (10-fold cross-validation)",
    published={"Koklu & Ozkan 2020, SVM (best of four), accuracy": 0.9313, "... decision tree": 0.9252, "... multilayer perceptron": 0.9173,
               "... k nearest neighbours": 0.8792},
    reproduced={"our SVM (RBF kernel), 10-fold cross-validation (their set-up)": fmt(rep)},
    notes=["The paper's four accuracies are quoted from its results summary (the publisher's page and later papers repeat them); "
           "the paper is behind a paywall.",
           "Multiclass CFA: score combinations average the class-probability matrices and take the top class; rank "
           "combinations average each model's ranking of the classes within the grain (Borda) and take the top class.",
           "13,611 rows: one split, no extra splits (the rule is at most 5,000 rows)."])

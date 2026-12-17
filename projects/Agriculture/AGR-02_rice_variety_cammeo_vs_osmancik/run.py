"""AGR-02: rice variety (Cammeo or Osmancik, Turkey). 3,810 grains photographed and measured by image processing, 7
inputs (area, perimeter, major and minor axis length, eccentricity, convex area, extent); predict the variety (1,630
Cammeo, 2,180 Osmancik).
Measure: accuracy, as in Cinar & Koklu (2019); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Agriculture/AGR-02_rice_variety_cammeo_vs_osmancik/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/545/rice+cammeo+and+osmancik.zip", "AGR-02"))
df = pd.DataFrame(arff.loadarff(d / "Rice_Cammeo_Osmancik.arff")[0])
y = (df.pop("Class").str.decode("utf-8") == "Cammeo").astype(int).to_numpy()

rep = {m: kfold(df, y, "binary", m, ["accuracy"], folds=10) for m in ("lr", "mlp", "svm", "knn")}
run_project(
    "AGR-02", "Rice variety (Cammeo vs Osmancik)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Cinar I., Koklu M. (2019). Classification of rice varieties using artificial intelligence methods. International "
          "Journal of Intelligent Systems and Applications in Engineering 7(3), 188-194",
    published={"Cinar & Koklu 2019 (abstract), 10-fold cross-validation, accuracy: logistic regression": 0.9302,
               "... multi-layer perceptron": 0.9286, "... SVM": 0.9283, "... decision tree": 0.9249,
               "... random forest": 0.9239, "... naive Bayes": 0.9171, "... k nearest neighbours": 0.8858},
    reproduced={f"our {m}, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["The published models are within 1.5 points of each other (except k-NN): a natural test for CFA.",
           "3,810 rows: small, so 10 extra splits."])

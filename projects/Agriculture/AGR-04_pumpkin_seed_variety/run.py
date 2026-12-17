"""AGR-04: pumpkin-seed variety (Urgup Sivrisi or Cercevelik, Turkey). 2,500 seeds photographed and measured by image
processing, 12 inputs (area, perimeter, major and minor axis length, convex area, equivalent diameter, eccentricity,
solidity, extent, roundness, aspect ratio, compactness); predict the variety (1,300 Cercevelik, 1,200 Urgup Sivrisi).
Measure: accuracy, as in Koklu et al. (2021); AUC also reported. The five published models are within 1.1 points.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Agriculture/AGR-04_pumpkin_seed_variety/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://www.muratkoklu.com/datasets/vtdhnd05.php", "AGR-04", "Pumpkin_Seeds_Dataset.zip"))
df = pd.DataFrame(arff.loadarff(d / "Pumpkin_Seeds_Dataset" / "Pumpkin_Seeds_Dataset.arff")[0])
y = (df.pop("Class").str.decode("utf-8") == "URGUP_SIVRISI").astype(int).to_numpy()

rep = {m: kfold(df, y, "binary", m, ["accuracy"], folds=10) for m in ("lr", "mlp", "svm", "knn")}
run_project(
    "AGR-04", "Pumpkin-seed variety", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Koklu M., Sarigil S., Ozbek O. (2021). The use of machine learning methods in classification of pumpkin seeds "
          "(Cucurbita pepo L.). Genetic Resources and Crop Evolution 68(7), 2713-2726",
    published={"Koklu et al. 2021 (abstract), 10-fold cross-validation, accuracy: logistic regression": 0.8792,
               "... multi-layer perceptron": 0.8852, "... SVM": 0.8864, "... random forest": 0.8756,
               "... k nearest neighbours": 0.8764},
    reproduced={f"our {m}, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["Data from the authors' site (muratkoklu.com/datasets), as the paper's citation note gives.",
           "2,500 rows: small, so 10 extra splits."])

"""AGR-03: raisin variety (Kecimen or Besni, Turkey). 900 raisins photographed and measured by image processing, 7
inputs (area, major and minor axis length, eccentricity, convex area, extent, perimeter); predict the variety (450
each).
Measure: accuracy, as in Cinar et al. (2020); AUC also reported. The three published models are within 1.3 points.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Agriculture/AGR-03_raisin_variety_kecimen_vs_besni/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(unzip(fetch("https://archive.ics.uci.edu/static/public/850/raisin.zip", "AGR-03")) / "Raisin_Dataset.zip")
df = pd.DataFrame(arff.loadarff(d / "Raisin_Dataset" / "Raisin_Dataset.arff")[0])
y = (df.pop("Class").str.decode("utf-8") == "Kecimen").astype(int).to_numpy()

rep = {m: kfold(df, y, "binary", m, ["accuracy"], folds=10) for m in ("lr", "mlp", "svm")}
run_project(
    "AGR-03", "Raisin variety (Kecimen vs Besni)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Cinar I., Koklu M., Tasdemir S. (2020). Classification of raisin grains using machine vision and artificial "
          "intelligence methods. Gazi Journal of Engineering Sciences 6(3), 200-209",
    published={"Cinar et al. 2020 (abstract), 10-fold cross-validation, accuracy: logistic regression": 0.8522,
               "... multi-layer perceptron": 0.8633, "... SVM": 0.8644},
    reproduced={f"our {m}, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["900 rows: small, so 10 extra splits."])

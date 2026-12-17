"""MED-10: glioma grade (TCGA). 839 patients, 23 inputs (sex, age at diagnosis, race, and whether each of the 20 most
often mutated genes is mutated); predict glioblastoma (GBM, 352) against lower-grade glioma (LGG).
Measure: accuracy, as in Tasci et al. (2022); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-10_glioma_grade_lgg_vs_gbm/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/759/glioma+grading+clinical+and+mutation+features+dataset.zip", "MED-10"))
df = pd.read_csv(d / "TCGA_InfoWithGrade.csv")
y = df.pop("Grade").to_numpy()
df["Race"] = df["Race"].astype(str)          # a code (0 white, 1 black, 2 asian, 3 american indian)

rep = {m: kfold(df, y, "binary", m, ["accuracy"], folds=10) for m in ("lr", "svm")}
run_project(
    "MED-10", "Glioma grade (LGG vs GBM)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Tasci E., Zhuge Y., Kaur H., Camphausen K., Krauze A.V. (2022). Hierarchical voting-based feature selection and "
          "ensemble learning model scheme for glioma grading with clinical and molecular characteristics. International "
          "Journal of Molecular Sciences 23(22), 14155",
    published={"Tasci et al. 2022 (abstract): their feature selection and ensemble, accuracy on TCGA": 0.87606},
    reproduced={f"our {m}, 10-fold cross-validation": fmt(r) for m, r in rep.items()},
    notes=["The paper's own validation details could not be checked here; 10-fold cross-validation is the common set-up "
           "for this data set.",
           "839 rows: small, so 10 extra splits."])

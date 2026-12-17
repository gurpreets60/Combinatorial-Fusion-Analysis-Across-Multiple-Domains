"""MED-20: breast cancer from routine blood tests (Coimbra). 116 women (64 with breast cancer), 9 inputs (age, BMI, glucose,
insulin, HOMA, leptin, adiponectin, resistin, MCP-1); predict breast cancer.
Measure: AUC, as in Patrício et al. (2018); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-20_breast_cancer_from_routine_blood_tests_c/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/451/breast+cancer+coimbra.zip", "MED-20"))
df = pd.read_csv(d / "dataR2.csv")
y = (df.pop("Classification") == 2).astype(int).to_numpy()

# their set-up: an SVM on glucose, resistin, age and BMI, Monte Carlo cross-validation (repeated random splits)
four = df[["Glucose", "Resistin", "Age", "BMI"]]
rep = holdout(four, y, "binary", "svm", ["auc"], n=200, test_size=0.2, stratify=True)
run_project(
    "MED-20", "Breast cancer from routine blood tests (Coimbra)", df, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Patrício M., Pereira J., Crisóstomo J., Matafome P., Gomes M., Seiça R., Caramelo F. (2018). Using resistin, "
          "glucose, age and BMI to predict the presence of breast cancer. BMC Cancer 18, 29",
    published={"Patrício et al. 2018 (abstract): SVM on glucose, resistin, age and BMI, Monte Carlo cross-validation, 95% CI of the AUC": "0.87 to 0.91",
               "... sensitivity / specificity": "82-88% / 85-90%"},
    reproduced={"our SVM on the same four inputs, 200 random 80/20 splits (their set-up): AUC": fmt(rep)},
    notes=["The abstract counts 166 participants; the UCI file has 116 of them.",
           "116 rows: small, so 10 extra splits."])

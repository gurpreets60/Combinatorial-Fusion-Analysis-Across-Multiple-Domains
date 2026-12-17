"""BIO-06: leukaemia type (Golub et al. 1999). 72 bone-marrow and blood samples, 7,129 inputs (Affymetrix expression
levels of 6,817 human genes plus controls); predict acute myeloid (AML) or acute lymphoblastic (ALL) leukaemia.
Split: the paper's own: 38 samples for training (27 ALL, 11 AML) and 34 independent samples for testing (20 ALL,
14 AML), rebuilt from the OpenML copy (whose first 38 rows are the training set).
Measure: accuracy (the paper counts test-set errors); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-06_leukaemia_type_all_vs_aml/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
lines = open(fetch("https://www.openml.org/data/v1/download/53987", "BIO-06", "leukemia.arff")).read().splitlines()
names = [l.split()[1] for l in lines if l.lower().startswith("@attribute")]
start = next(i for i, l in enumerate(lines) if l.strip().lower() == "@data") + 1
rows = [l.split(",") for l in lines[start:] if l.strip() and not l.startswith("%")]   # read by hand: the header lists 'ALL ' with a space
df = pd.DataFrame([r[:-1] for r in rows], columns=names[:-1]).astype(float)
y = np.array([r[-1].strip() == "AML" for r in rows]).astype(int)
test = np.arange(38, 72)

run_project(
    "BIO-06", "Leukaemia type (ALL vs AML)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), test_index=test,
    split_label="The paper's split: 38 training samples, 34 independent test samples",
    paper="Golub T.R., Slonim D.K., Tamayo P., Huard C., Gaasenbeek M., Mesirov J.P., et al. (1999). Molecular classification "
          "of cancer: class discovery and class prediction by gene expression monitoring. Science 286(5439), 531-537",
    published={"Golub et al. 1999: weighted vote of 50 genes on the 34 test samples: 29 called, all 29 right, 5 left uncertain": "29 of 34 called, 0 errors"},
    notes=["With 7,129 inputs and 38 training samples, every model sees far more inputs than samples.",
           "One test sample is 2.9 points of accuracy.",
           "Official split, so no extra splits."])

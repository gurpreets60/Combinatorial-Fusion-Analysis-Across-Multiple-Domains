"""CHM-03: ready biodegradability (QSAR; Japan's NITE data). 1,055 chemicals, 41 molecular descriptors (counts of atoms
and groups, topological and spectral indices, ...); predict whether the chemical is readily biodegradable (356) or not
(699).
Measure: balanced accuracy, as in Mansouri et al. (2013); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/CHM-03_ready_biodegradability_qsar/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip", "CHM-03"))
df = pd.read_csv(d / "biodeg.csv", sep=";", header=None)
y = (df.pop(41) == "RB").astype(int).to_numpy()
df.columns = [f"d{c + 1}" for c in df.columns]
same = df.groupby(list(df.columns), sort=False).ngroup().to_numpy()

run_project(
    "CHM-03", "Ready biodegradability (QSAR)", df, y, "binary", "balanced_accuracy", HERE, phase=2, extra=("auc",),
    groups=same,
    paper="Mansouri K., Ringsted T., Ballabio D., Todeschini R., Consonni V. (2013). Quantitative structure-activity "
          "relationship models for ready biodegradability of chemicals. Journal of Chemical Information and Modeling "
          "53(4), 867-878",
    published={"Mansouri et al. 2013: kNN, PLS-DA, SVM and consensus models on their own 837/218 split; no open copy of the numbers could be checked": "not checked"},
    notes=["The paper's split of the 1,055 chemicals is not in the file, so a random split is used.",
           "3 rows repeat the descriptors of another; copies stay on one side.",
           "1,055 rows: small, so 10 extra splits."])

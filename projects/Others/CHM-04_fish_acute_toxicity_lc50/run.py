"""CHM-04: fish acute toxicity (QSAR; fathead minnow). 908 chemicals, 6 molecular descriptors (information index CIC0,
spectral moment SM1_Dz(Z), Geary autocorrelation GATS1i, counts of =CH- and =C< groups, Moriguchi log P); predict the
LC50 at 96 hours, -log(mol/L).
133 rows repeat the descriptors of another: copies stay on one side of every split (as groups).
Measure: R2; RMSE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/CHM-04_fish_acute_toxicity_lc50/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip", "CHM-04"))
df = pd.read_csv(d / "qsar_fish_toxicity.csv", sep=";", header=None,
                 names=["CIC0", "SM1_Dz", "GATS1i", "NdsCH", "NdssC", "MLOGP", "LC50"])
y = df.pop("LC50").to_numpy()
same = df.groupby(list(df.columns), sort=False).ngroup().to_numpy()

rep = holdout(df, y, "regression", "knn", ["r2", "rmse"], n=20)
run_project(
    "CHM-04", "Fish acute toxicity (LC50)", df, y, "regression", "r2", HERE, phase=2, extra=("rmse",), groups=same,
    paper="Cassotti M., Ballabio D., Todeschini R., Consonni V. (2015). A similarity-based QSAR model for predicting acute "
          "toxicity towards the fathead minnow (Pimephales promelas). SAR and QSAR in Environmental Research 26(3), 217-243",
    published={"Cassotti et al. 2015: kNN on the six descriptors, 726 training and 182 test chemicals; no open copy of the numbers could be checked": "not checked"},
    reproduced={"our k-NN, 20 random 80/20 splits (copies on both sides)": fmt(rep)},
    notes=["908 rows: small, so 10 extra splits."])

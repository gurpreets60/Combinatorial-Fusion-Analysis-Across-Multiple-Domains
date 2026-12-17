"""MED-16: Parkinson's severity by telemonitoring. 5,875 home voice recordings of 42 people in early Parkinson's (six
months), age, sex, time since recruitment and 16 voice measures; predict the total UPDRS score (the clinicians' rating,
interpolated to each recording day). A person's recordings stay together: a split is by person.
Measure: MAE (UPDRS points), as in Tsanas et al. (2010); RMSE and R2 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-16_parkinson_s_severity_by_telemonitoring/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip", "MED-16"))
df = pd.read_csv(d / "parkinsons_updrs.data")
person = df["subject#"].to_numpy()
y = df.pop("total_UPDRS").to_numpy()
X = df.drop(columns=["subject#", "motor_UPDRS"])          # motor UPDRS is part of the total

# their set-up: the 16 voice measures only, recordings split at random (10-fold cross-validation)
voice = [c for c in X.columns if c not in ("age", "sex", "test_time")]
rep = {m: kfold(X[voice], y, "regression", m, ["mae"], folds=10, stratify=False) for m in ("tree", "xgb")}

run_project(
    "MED-16", "Parkinson's severity by telemonitoring", X, y, "regression", "mae", HERE, phase=2, extra=("rmse", "r2"),
    groups=person, repeats=10,
    paper="Tsanas A., Little M.A., McSharry P.E., Ramig L.O. (2010). Accurate telemonitoring of Parkinson's disease "
          "progression by noninvasive speech tests. IEEE Transactions on Biomedical Engineering 57(4), 884-893",
    published={"Tsanas et al. 2010 (abstract): about 7.5 UPDRS points from the clinicians' estimates": 7.5},
    reproduced={f"our {m} on the 16 voice measures, recordings split at random, 10-fold CV (their set-up): MAE": fmt(r) for m, r in rep.items()},
    notes=["Tsanas et al. split recordings at random (people appear on both sides); here each person is on one side only, a "
           "harder and more honest test, so a larger error is expected.",
           "42 people: few independent units, so 10 extra splits are run although the file has 5,875 rows."])

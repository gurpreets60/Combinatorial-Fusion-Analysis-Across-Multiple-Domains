"""MED-15: Parkinson's disease from the voice (Oxford). 195 recordings of sustained vowels from 31 people (23 with
Parkinson's), 22 voice measures (pitch, jitter, shimmer, noise ratios, RPDE, DFA, spread, PPE); predict Parkinson's.
A person's six or so recordings stay together: a split is by person.
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-15_parkinson_s_disease_from_the_voice/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/174/parkinsons.zip", "MED-15"))
df = pd.read_csv(d / "parkinsons.data")
person = df["name"].str.rsplit("_", n=1).str[0].to_numpy()
y = df.pop("status").to_numpy()
X = df.drop(columns="name")

run_project(
    "MED-15", "Parkinson's disease from the voice", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), groups=person,
    paper="Little M.A., McSharry P.E., Roberts S.J., Costello D.A.E., Moroz I.M. (2007). Exploiting nonlinear recurrence and "
          "fractal scaling properties for voice disorder detection. BioMedical Engineering OnLine 6, 23 (the RPDE and DFA "
          "measures used here)",
    published={"Little et al. 2007 introduce two of the voice measures on a different voice-disorder data set; the "
               "Parkinson's classification on this file (Little et al. 2009, IEEE TBME) could not be checked here": "not checked"},
    notes=["The recordings of one person are kept on one side of every split (31 people; the names give 32 ids, one person "
           "has two ids in the file). Splitting recordings at random lets a model recognise the person rather than the "
           "disease, which is how many reports reach accuracies near 100%.",
           "195 rows: small, so 10 extra splits."])

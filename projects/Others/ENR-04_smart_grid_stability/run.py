"""ENR-04: smart-grid stability (decentral smart-grid control, 10,000 simulated four-node grids). 12 inputs: reaction
times of the producer and three consumers, their power balances, and their price elasticities; predict whether the grid
is stable (3,620) or unstable (6,380).
Left out: 'stab', the largest real part of the stability equation's roots; its sign is the answer.
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENR-04_smart_grid_stability/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/471/electrical+grid+stability+simulated+data.zip", "ENR-04"))
df = pd.read_csv(d / "Data_for_UCI_named.csv")
y = (df.pop("stabf") == "stable").astype(int).to_numpy()
X = df.drop(columns="stab")

run_project(
    "ENR-04", "Smart-grid stability", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Arzamasov V., Bohm K., Jochem P. (2018). Towards concise models of grid stability. IEEE International Conference "
          "on Communications, Control, and Computing Technologies for Smart Grids (SmartGridComm 2018)",
    published={"Arzamasov et al. 2018 fit decision trees for insight; no open copy of their accuracies could be checked": "not checked"},
    notes=["The producer's power p1 is minus the sum of the consumers' (p2 + p3 + p4), so one input is redundant.",
           "10,000 rows: one split."])

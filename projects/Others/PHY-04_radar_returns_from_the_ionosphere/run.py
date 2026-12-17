"""PHY-04: radar returns from the ionosphere (Goose Bay, Labrador). 351 returns of a phased array of 16 antennas, 34
inputs (real and imaginary parts of 17 autocorrelation values; one is always 0 and is left out); predict whether the
return shows structure in the ionosphere (good, 225) or not (bad, 126).
Measure: accuracy, as in Xu et al. (2026), one of whose four benchmarks this is.
Phase 2: five very different models, selection by the knee of cognitive diversity only; Xu et al.'s protocol is also
replicated with our five models (10 random 70/15/15 splits).
Run: .venv/bin/python -I projects/Others/PHY-04_radar_returns_from_the_ionosphere/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/52/ionosphere.zip", "PHY-04"))
df = pd.read_csv(d / "ionosphere.data", header=None)
y = (df.pop(34) == "g").astype(int).to_numpy()
df = df.drop(columns=1)                          # always 0
df.columns = [f"a{c + 1}" for c in df.columns]

run_project(
    "PHY-04", "Radar returns from the ionosphere", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), xu_repeats=10,
    paper="Xu et al. (2026). Diversity-aware ensemble of quantum-classical models via combinatorial fusion. arXiv:2610.13808 "
          "(the data: Sigillito V.G., Wing S.P., Hutton L.V., Baker K.B. (1989), Johns Hopkins APL Technical Digest 10(3), 262-266)",
    published={"Xu et al. 2026: best single model (GBM or SVM RBF), one stratified 70/15/15 split, accuracy": 0.9434,
               "... best CFA combination (a quantum circuit + GBM + SVM RBF + AdaBoost, WSCDS)": 0.9811},
    notes=["Xu et al.'s pool has 29 classical models and quantum circuits; ours has five classical models, so their protocol "
           "below is replicated with ours. Their test part has 53 returns: one return is 1.9 points.",
           "351 rows: small, so 10 extra splits."])

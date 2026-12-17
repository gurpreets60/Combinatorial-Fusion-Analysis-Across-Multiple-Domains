"""PHY-02: gamma vs hadron showers (MAGIC Cherenkov telescope, Monte Carlo). 19,020 simulated camera images, 10 image
parameters (ellipse length and width, log total light, concentration of the two and the one brightest pixels,
asymmetry, third moments along both axes, angle to the camera centre, distance from the centre); predict whether the
shower came from a gamma ray (12,332) or a hadron (6,688).
Measure: AUC; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/PHY-02_gamma_vs_hadron_showers_magic_telescope/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/159/magic+gamma+telescope.zip", "PHY-02"))
df = pd.read_csv(d / "magic04.data", header=None,
                 names=["fLength", "fWidth", "fSize", "fConc", "fConc1", "fAsym", "fM3Long", "fM3Trans", "fAlpha", "fDist", "cls"])
y = (df.pop("cls") == "g").astype(int).to_numpy()

run_project(
    "PHY-02", "Gamma vs hadron showers (MAGIC telescope)", df, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Bock R.K., Chilingarian A., Gaug M., Hakl F., Hengstebeck T., Jirina M., et al. (2004). Methods for "
          "multidimensional event classification: a case study using images from a Cherenkov gamma-ray telescope. "
          "Nuclear Instruments and Methods in Physics Research A 516(2-3), 511-528",
    published={"Bock et al. 2004: hadron acceptance at fixed gamma acceptance for many classifiers; no open copy of the numbers could be checked": "not checked"},
    notes=["19,020 rows: one split."])

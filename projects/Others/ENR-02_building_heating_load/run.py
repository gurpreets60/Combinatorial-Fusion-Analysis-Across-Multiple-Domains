"""ENR-02: building heating and cooling load (768 simulated houses, Ecotect). 8 inputs (relative compactness, surface,
wall and roof areas, height, orientation, glazing area and its distribution); predict the heating load and, separately,
the cooling load (kWh/m2), as in the paper.
Measure: MAE; RMSE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENR-02_building_heating_load/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/242/energy+efficiency.zip", "ENR-02"))
df = pd.read_excel(d / "ENB2012_data.xlsx")
df.columns = ["compactness", "surface_area", "wall_area", "roof_area", "height", "orientation", "glazing_area",
              "glazing_distribution", "heating", "cooling"]
X = df.drop(columns=["heating", "cooling"])
paper = ("Tsanas A., Xifara A. (2012). Accurate quantitative estimation of energy performance of residential buildings "
         "using statistical machine learning tools. Energy and Buildings 49, 560-567")
for target in ("heating", "cooling"):
    run_project(
        "ENR-02", f"Building {target} load", X, df[target].to_numpy(), "regression", "mae", HERE / target, phase=2,
        extra=("rmse",), paper=paper,
        published={"Tsanas & Xifara 2012: random forests and iteratively reweighted least squares, 10-fold cross-validation; no open copy of the numbers could be checked": "not checked"},
        notes=["The 768 houses are 12 shapes x 4 orientations x 16 glazing set-ups. Orientation barely changes the load, so a "
               "test house usually has a near twin (the same house turned) in training, as in the paper's random folds.",
               "768 rows: small, so 10 extra splits."])
index(HERE, "ENR-02 Building heating and cooling load")

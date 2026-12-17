"""ENV-05: Algerian forest fires (Bejaia and Sidi Bel-Abbes regions, June-September 2012). 244 days, inputs: noon
temperature, humidity, wind and rain, the fire-weather indices FFMC, DMC, DC, ISI, BUI and FWI, region and month; predict
whether there was a fire (138 days) or not (106).
Measure: accuracy; AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENV-05_algerian_forest_fires/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/547/algerian+forest+fires+dataset.zip", "ENV-05"))
rows, region = [], None
for line in open(d / "Algerian_forest_fires_dataset_UPDATE.csv"):
    if "Region" in line:
        region = "Bejaia" if "Bejaia" in line else "Sidi Bel-Abbes"
    elif line[:1].isdigit():
        f = [v.strip() for v in line.replace("14.6 9", "14.6,9").split(",")]   # one row has two values run together
        rows.append(f + [region])
cols = ["day", "month", "year", "Temperature", "RH", "Ws", "Rain", "FFMC", "DMC", "DC", "ISI", "BUI", "FWI", "Classes", "region"]
df = pd.DataFrame(rows, columns=cols)
y = (df.pop("Classes") == "fire").astype(int).to_numpy()
X = df.drop(columns=["day", "year"]).astype({c: float for c in cols[3:13]})
X["month"] = X["month"].astype(int)

run_project(
    "ENV-05", "Algerian forest fires", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    paper="Abid F., Izeboudjen N. (2020). Predicting forest fire in Algeria using data mining techniques: case study of the "
          "decision tree algorithm. Advances in Intelligent Systems and Computing 1105, 363-370",
    published={"Abid & Izeboudjen 2020: decision-tree accuracy; no open copy of the numbers could be checked": "not checked"},
    notes=["One row (14 July 2012, Sidi Bel-Abbes) has DC and ISI run together ('14.6 9') in the file: read as DC 14.6, ISI 9.",
           "244 rows: small, so 10 extra splits."])

"""SWE-01: defective software modules (NASA Metrics Data Program, cleaned D'' versions of Shepperd et al. 2013). 12
projects, each run separately: 125 to 7,782 modules, 21 to 39 static code measures (lines of code and comments, McCabe
complexity, Halstead counts and estimates, ...); predict whether the module had at least one reported defect.
(KC4 is empty in the cleaned set and is left out.)
Measure: AUC; MCC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SWE-01_defective_software_modules_nasa_mdp/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://ndownloader.figshare.com/files/10937978", "SWE-01", "MDP.zip")) / "MDP" / "D''"
paper = ("Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. "
         "IEEE Transactions on Software Engineering 39(9), 1208-1215")
for name in ("MC2", "KC3", "MW1", "CM1", "PC1", "PC2", "PC3", "KC1", "PC4", "PC5", "MC1", "JM1"):
    df = pd.DataFrame(arff.loadarff(d / f"{name}.arff")[0])
    label = df.columns[-1]
    y = (df.pop(label).str.decode("utf-8") == "Y").astype(int).to_numpy()
    run_project(
        "SWE-01", f"Defective software modules (NASA {name})", df, y, "binary", "auc", HERE / name, phase=2, extra=("mcc",),
        paper=paper,
        published={"Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own": "not comparable"},
        notes=[f"{len(y):,} modules, {int(y.sum())} defective; small data sets get 10 extra splits, as everywhere.",
               "With so few defective modules in some projects, the test part holds only a handful of them: wide intervals."])
index(HERE, "SWE-01 Defective software modules (NASA MDP, cleaned D''): 12 projects")

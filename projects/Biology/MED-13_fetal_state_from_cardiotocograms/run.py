"""MED-13: fetal state from cardiotocograms (Porto). 2,126 recordings, 21 features of the fetal heart rate and uterine
contractions measured by SisPorto (baseline, accelerations, movements, contractions, decelerations, variability, histogram);
predict the obstetricians' consensus: normal (1,655), suspect (295) or pathologic (176).
Measure: macro F1 (uneven classes); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-13_fetal_state_from_cardiotocograms/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/193/cardiotocography.zip", "MED-13"))
raw = pd.read_excel(d / "CTG.xls", sheet_name="Raw Data").dropna(subset=["NSP"]).reset_index(drop=True)
feats = ["LB", "AC", "FM", "UC", "ASTV", "MSTV", "ALTV", "MLTV", "DL", "DS", "DP", "Width", "Min", "Max", "Nmax", "Nzeros",
         "Mode", "Mean", "Median", "Variance", "Tendency"]
classes = ["normal", "suspect", "pathologic"]
y = raw["NSP"].astype(int).to_numpy() - 1

run_project(
    "MED-13", "Fetal state from cardiotocograms", raw[feats], y, "multiclass", "macro_f1", HERE, phase=2, extra=("accuracy",),
    class_names=classes,
    paper="Ayres de Campos D., Bernardes J., Garrido A., Marques de Sá J., Pereira-Leite L. (2000). SisPorto 2.0: a program "
          "for automated analysis of cardiotocograms. Journal of Maternal-Fetal Medicine 9(5), 311-318",
    published={"Ayres de Campos et al. 2000: the program's alerts predicted poor neonatal outcome in a preliminary study of 85 "
               "tracings (sensitivity 100%, specificity 99%); a different question from this data set's 3-class label": "not comparable"},
    notes=["The 21 inputs are the ones UCI lists; the expert's baseline (LBE), the repeated-deceleration count (always 0) and "
           "the 10-class pattern label are left out.",
           "176 pathologic: small by the rarest-class rule, so 10 extra splits."])

"""BIO-15: three kinds of molecular measurement of the same tissue, each a view: gene activity (mRNA), DNA methylation and small
RNAs (miRNA).
  ROSMAP   351 people: Alzheimer's disease or not
  BRCA     875 breast tumours: which of five subtypes
Two designs on the paper's own training and test part: all inputs together (five models), or one scoring system per view.
Paper: Wang et al. (2021), MOGONET, Nature Communications 12, 3445: a graph network per view and a network that joins them.
Run: .venv/bin/python -I projects/Biology/BIO-15_*/run.py [rosmap|brca]"""
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
VIEWS = {"mRNA": 1, "methylation": 2, "miRNA": 3}
#          task, measure, further measures, {paper's numbers: accuracy, mean of five random 70/30 splits}
SETS = {"rosmap": ("Alzheimer's disease from three omics types (ROSMAP)", "binary", ("auc", "f1"),
                   {"MOGONET": 0.815, "MOGONET with plain networks per view": 0.804, "SVM, all inputs": 0.770, "XGBoost, all inputs": 0.760, "neural network, all inputs": 0.755,
                    "nearest neighbours, all inputs": 0.657, "MOGONET, AUC": 0.874}),
        "brca": ("Breast-cancer subtype from three omics types (BRCA)", "multiclass", ("macro_f1",),
                 {"MOGONET": 0.829, "MOGONET with plain networks per view": 0.805, "XGBoost, all inputs": 0.781, "neural network, all inputs": 0.754, "nearest neighbours, all inputs": 0.742,
                  "SVM, all inputs": 0.729, "MOGONET, macro F1": 0.774})}


def read(s, f):
    p = fetch(f"https://raw.githubusercontent.com/txWang/MOGONET/main/{s.upper()}/{f}.csv", "BIO-15", f"{s.upper()}_{f}.csv")
    return pd.read_csv(p, header=None)


for s in sys.argv[1:] or SETS:
    title, task, extra, pub = SETS[s]
    Xv = {v: pd.concat([read(s, f"{i}_tr"), read(s, f"{i}_te")], ignore_index=True).add_prefix("x") for v, i in VIEWS.items()}
    ytr, yte = (read(s, f"labels_{p}")[0].astype(int).to_numpy() for p in ("tr", "te"))
    y = np.r_[ytr, yte]
    print(s, {v: x.shape for v, x in Xv.items()}, np.bincount(y))
    two_designs("BIO-15", title, Xv, y, task, "accuracy", HERE / s, test_index=np.arange(len(ytr), len(y)), repeats=10, test_size=0.3, extra=extra,
                split_label="The authors' own training and test part (70% and 30%)", why_splits="ten random 70/30 splits beside the authors' one",
                paper="Wang T. et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. Nature Communications 12, 3445",
                published={f"Wang et al., {m} (mean of five random 70/30 splits)": v for m, v in pub.items()},
                notes=["The authors chose the inputs (by analysis of variance) on their own training part. In the ten random splits that choice has therefore "
                       "seen some of the test rows, which flatters every model a little."]
                + (["XGBoost ran on the GPU for this data set (the same settings; on the CPU one split took nine minutes)."] if os.environ.get("CFA_XGB_GPU") == "1" else []))

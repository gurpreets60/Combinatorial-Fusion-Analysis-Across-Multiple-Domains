"""CYB-07: phishing websites. 11,055 websites, 30 features of the address, the page source and the domain (each coded
-1 legitimate, 0 suspicious, 1 phishy); predict whether the website is phishing.
Measure: accuracy (the paper reports error rates); AUC and F1 also reported.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-07_phishing_websites/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/327/phishing+websites.zip", "CYB-07"))
raw, _ = arff.loadarff(d / "Training Dataset.arff")
df = pd.DataFrame(raw).apply(lambda c: c.str.decode("utf-8").astype(int))
y = (df.pop("Result") == -1).astype(int).to_numpy()     # the UCI coding: -1 = phishing, 1 = legitimate

rep = kfold(df, y, "binary", "tree", ["accuracy"], folds=10)
run_project(
    "CYB-07", "Phishing websites", df, y, "binary", "accuracy", HERE, extra=("auc", "f1"),
    paper="Mohammad R.M., Thabtah F., McCluskey L. (2014). Intelligent rule-based phishing websites classification. "
          "IET Information Security 8(3), 153-160 (accepted manuscript: eprints.hud.ac.uk/id/eprint/17994)",
    published={"Mohammad et al. 2014, C4.5 (best of four rule learners), average error rate over feature groups, on their "
               "earlier 2,500 websites": "5.76% (accuracy 94.24%)",
               "Mohammad et al. 2014, CBA on their nine chosen features, error rate": "4.75% (accuracy 95.25%)"},
    reproduced={"our decision tree (as C4.5), 10-fold cross-validation, UCI release": fmt(rep)},
    notes=["The paper's experiments use the authors' first collection of 2,500 websites; the UCI data set (11,055 websites, 30 "
           "features) is their later, larger release, so the numbers are close in kind but not the same experiment.",
           "Which UCI code means phishing: -1 (the data set's documentation: Result -1 = phishing, 1 = legitimate). The answer "
           "does not change accuracy or AUC.",
           "11,055 rows: one split, no extra splits (the rule is at most 5,000 rows)."])

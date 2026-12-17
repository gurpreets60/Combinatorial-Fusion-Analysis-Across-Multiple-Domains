"""FIN-06: Taiwanese company bankruptcy. 6,819 listed firms (Taiwan Economic Journal, 1999-2009), 95 financial ratios;
predict bankruptcy (220 bankrupt, 3.2%).
Measure: AUC; average precision and balanced accuracy (the mean of the two class accuracies, which is what the paper's
"average accuracy" is on its balanced sample) also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-06_taiwanese_company_bankruptcy/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/572/taiwanese+bankruptcy+prediction.zip", "FIN-06"))
df = pd.read_csv(d / "data.csv")
df.columns = [c.strip() for c in df.columns]
y = df.pop("Bankrupt?").to_numpy()

# their set-up: a matched sample (every bankrupt firm and as many non-bankrupt ones), 10-fold cross-validation, ratios only
rng = np.random.default_rng(0)
keep = np.sort(np.r_[np.where(y == 1)[0], rng.choice(np.where(y == 0)[0], int(y.sum()), replace=False)])
rep = {m: kfold(df.iloc[keep].reset_index(drop=True), y[keep], "binary", m, ["accuracy"], folds=10) for m in ("svm", "knn", "mlp")}
run_project(
    "FIN-06", "Taiwanese company bankruptcy", df, y, "binary", "auc", HERE, phase=2, extra=("ap", "balanced_accuracy"),
    paper="Liang D., Lu C.-C., Tsai C.-F., Shih G.-A. (2016). Financial ratios and corporate governance indicators in "
          "bankruptcy prediction: a comprehensive study. European Journal of Operational Research 252(2), 561-572 "
          "(239 bankrupt and 239 matched non-bankrupt firms, 10-fold cross-validation; Table 5, financial ratios only)",
    published={"Liang et al. 2016, SVM, average accuracy, financial ratios only": 0.791, "... k nearest neighbours": 0.765,
               "... CART": 0.784, "... multilayer perceptron": 0.761, "... naive Bayes": 0.686},
    reproduced={f"our {m}, matched sample of 220 + 220 firms, 10-fold cross-validation (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["The UCI file has 220 bankrupt firms where the paper had 239, and only the financial ratios (the paper also "
           "used corporate-governance indicators); the paper's best numbers with those indicators (about 81%) are not "
           "comparable here.",
           "The main runs use all 6,819 firms, as the data set comes; the matched sample is used only to reproduce the "
           "paper's number.",
           "The paper's non-bankrupt firms were chosen to match the bankrupt ones (similar size, same industry), which makes "
           "them harder to tell apart; the file does not say which firms those were, so ours are drawn at random. That "
           "likely explains our higher accuracy on the matched sample (SVM 87.5% against 79.1%).",
           "220 bankrupt firms: small by the rarest-class rule, so 10 extra splits."])

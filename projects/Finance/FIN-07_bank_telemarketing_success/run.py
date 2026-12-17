"""FIN-07: bank telemarketing success. 41,188 phone contacts of a Portuguese bank's term-deposit campaigns (May 2008 to
November 2010, in time order), 19 inputs (client, contact, campaign and economic context); predict whether the client
subscribes (4,640 yes, 11.3%). The call's duration is left out: it is only known after the call.
Measure: AUC, as in Moro et al. (2014); average precision also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-07_bank_telemarketing_success/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import ordered, rolling

HERE = Path(__file__).resolve().parent
d = unzip(unzip(fetch("https://archive.ics.uci.edu/static/public/222/bank+marketing.zip", "FIN-07")) / "bank-additional.zip")
df = pd.read_csv(d / "bank-additional" / "bank-additional-full.csv", sep=";").drop(columns="duration")
y = (df.pop("y") == "yes").astype(int).to_numpy()

# their set-up, as far as this file allows: test on the most recent contacts (here the last 20% of the file)
p = y[int(round(len(y) * 0.8)):].mean()
once = {m: ordered(df, y, "binary", m, ["auc"])["auc"]["mean"] for m in ("mlp", "lr")}
roll = {m: rolling(df, y, "binary", m, ["auc"], window=20000, step=500)["auc"]["mean"] for m in ("mlp", "lr")}
alift = lambda auc: p / 2 + (1 - p) * auc       # area under the cumulative LIFT (gains) curve, from AUC and the yes share
run_project(
    "FIN-07", "Bank telemarketing success", df, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Moro S., Cortez P., Rita P. (2014). A data-driven approach to predict the success of bank telemarketing. Decision "
          "Support Systems 62, 22-31 (post-print: repositorio.iscte-iul.pt/bitstream/10071/9499/5/dss_v3.pdf)",
    published={"Moro et al. 2014, neural network (best of four), AUC, on the 1,293 most recent contacts (July 2012 to June 2013)": 0.8,
               "... ALIFT (area of the cumulative LIFT curve)": 0.7},
    reproduced={**{f"our {m}, rolling windows (their set-up: the previous 20,000 contacts, refitted every 500 here, "
                   f"every 10 in the paper), last 20% of the file (yes share {p:.3f}): AUC, ALIFT": f"{a:.4f}, {alift(a):.4f}"
                   for m, a in roll.items()},
                **{f"our {m}, fitted once on the first 80% of the file, last 20%: AUC, ALIFT": f"{a:.4f}, {alift(a):.4f}"
                   for m, a in once.items()}},
    notes=["The paper used 150 features cut to 22 and contacts up to June 2013; the UCI file is the authors' public "
           "subset (19 inputs here, contacts up to November 2010), so the paper's test contacts are not in it. The "
           "reproduction keeps the paper's idea, testing on the most recent contacts, but not its data.",
           "ALIFT is computed from AUC: the area under the gains curve is p/2 + (1 - p) AUC, where p is the yes share of "
           "the test contacts. The paper's AUC 0.8 and ALIFT 0.7 fit that formula with p = 1/3, close to the 31% yes share "
           "of this file's last fifth.",
           "Fitted once, the neural network meets interest and employment rates it never saw (the economy changed fast "
           "in 2010) and falls apart on the most recent contacts; refitted on a rolling window, as in the paper, it "
           "recovers. The paper refitted every 10 contacts; every 500 here keeps the run short.",
           "'pdays' = 999 means not contacted before; it is kept as a number (trees split it off; the others see a large value).",
           "The main runs use a random stratified split, as in every project."])

"""FIN-10: caravan insurance buyers (CoIL Challenge 2000). An insurer's customers: 85 inputs (43 socio-demographic
attributes of the customer's postcode area, 42 counts and amounts of the customer's other policies); predict who owns a
caravan policy. The challenge's own split: 5,822 training customers (348 owners), 4,000 test customers (238 owners).
Measure: AUC; average precision also reported; and the challenge's measure, owners found among the 800 top-scored test
customers, for every model and for CFA's choice.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-10_caravan_insurance_buyers_coil_2000/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.core import refuse
from cfa.run import rewrite

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/125/insurance+company+benchmark+coil+2000.zip", "FIN-10"))
train = pd.read_csv(d / "ticdata2000.txt", sep="\t", header=None)
test = pd.read_csv(d / "ticeval2000.txt", sep="\t", header=None)
test[85] = pd.read_csv(d / "tictgts2000.txt", header=None)[0]
df = pd.concat([train, test], ignore_index=True)
df.columns = [f"V{i}" for i in range(1, 87)]
y = df.pop("V86").to_numpy()
df[["V1", "V5"]] = df[["V1", "V5"]].astype(str)     # customer subtype (41 codes) and main type (10 codes) are categories

R = run_project(
    "FIN-10", "Caravan insurance buyers (CoIL 2000)", df, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    test_index=np.arange(len(train), len(df)),
    paper="van der Putten P., van Someren M. (2004). A bias-variance analysis of a real world learning problem: the CoIL "
          "Challenge 2000. Machine Learning 57, 177-195; the challenge's numbers from the organisers' report (van der Putten "
          "P., de Ruiter M., van Someren M., CoIL Challenge 2000 Tasks and Results, liacs.leidenuniv.nl/~puttenpwhvander/library/cc2000)",
    published={"CoIL 2000: owners among the 800 top-scored test customers, winner (Elkan, naive Bayes)": 121,
               "... the organisers' benchmarks: linear model / neural network / naive Bayes / k nearest neighbours": "118 / 105 / 102 / 94",
               "... random selection": 42, "... the most possible (all owners in the test part)": 238},
    notes=["The challenge's split is used (test_index): the test part is the 4,000 evaluation customers, so no extra splits.",
           "Customer subtype and main type are codes, one-hot encoded; every other input is a coded level, kept as a number.",
           "The owners-in-the-top-800 count was not used for any choice: models and CFA's combination were chosen by AUC "
           "on the training part's out-of-fold scores, and the test part was scored once. The challenge's 43 entrants "
           "saw only the training part too."])

# the challenge's measure: owners among the 800 top-scored test customers
z = np.load(HERE / "arrays.npz")
SA, SB, yB = z["SA"], z["SB"], z["yB"]
def top800(s, k=800):
    """Owners among the k top-scored; if items tie at the k-th place, the range over every way of breaking the tie."""
    s = np.asarray(s)
    cut = np.sort(s)[::-1][k - 1]
    above, tied = s > cut, s == cut
    need, base, pos = k - int(above.sum()), int(yB[above].sum()), int(yB[tied].sum())
    lo, hi = base + max(0, need - (int(tied.sum()) - pos)), base + min(need, pos)
    return lo if lo == hi else f"{lo} to {hi} (items tie at the 800th place)"
rows = {f"owners in the top 800, our {m} (fitted on the challenge's training part)": top800(SB[:, j]) for j, m in enumerate(R["names"])}
rows["owners in the top 800, best single model (chosen on training)"] = top800(refuse(SA, SB, R, "best_single")[1])
rows["owners in the top 800, CFA's choice (chosen on training)"] = top800(refuse(SA, SB, R, "cfa")[1])
R["reproduced"] = rows
rewrite(R, HERE)
print("\n".join(f"{k}: {v}" for k, v in rows.items()))

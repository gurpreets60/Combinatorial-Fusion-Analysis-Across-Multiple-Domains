"""MAT-06: the Hodge number h^(1,1) of a complete intersection Calabi-Yau threefold from its configuration matrix. The
classic list of 7,890 CICY threefolds: each is given by a matrix whose rows are projective spaces and whose columns are
defining polynomials, and the question is its first Hodge number. Published networks read the matrix itself; the matrix
also carries simple quantities (how many projective spaces, the degree of each polynomial) that are known to do much of
the work on their own.
Two designs on the same splits (cfa/views.py): the five models on everything pooled, and one model per kind of
description (the matrix, its size, the row degrees, the column degrees) fused by CFA.
Measure: accuracy (the Hodge number exactly right), as in the papers; macro F1 also reported.
Run: .venv/bin/python -I projects/Mathematics/MAT-06_hodge_number_h11_of_calabi_yau_threefold/run.py"""
import re
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.reproduce import fmt, holdout
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
ROWS, COLS = 12, 15                                     # the largest configuration matrix in the list
txt = fetch("https://www-thphys.physics.ox.ac.uk/projects/CalabiYau/cicylist/cicylist.txt", "MAT-06").read_text()

mats, meta = [], []
for r in (r for r in txt.split("Num    :") if r.strip()):
    g = lambda k: int(re.search(rf"{k}\s*:\s*(-?\d+)", r).group(1))
    rows = [[int(x) for x in m.split(",")] for m in re.findall(r"\{([0-9,\s]+)\}", r.split("Redun")[1])[1:]]
    mats.append(np.array(rows))
    meta.append((g("NumPs"), g("NumPol"), g("H11"), g("H21")))
meta = pd.DataFrame(meta, columns=["n_spaces", "n_polynomials", "h11", "h21"])
n_all = len(meta)

# the 22 manifolds whose Hodge numbers are not recorded (h11 = h21 = 0) are left out, and so are the Hodge numbers seen
# fewer than 25 times, which cannot be scored out of fold
keep = meta["h11"] > 0
counts = meta.loc[keep, "h11"].value_counts()
keep &= meta["h11"].isin(counts[counts >= 25].index)
mats = [m for m, k in zip(mats, keep) if k]
meta = meta[keep].reset_index(drop=True)
levels = sorted(meta["h11"].unique())
y = meta["h11"].map({h: i for i, h in enumerate(levels)}).to_numpy()
classes = [f"h11 = {h}" for h in levels]


def pad(m):
    """The matrix itself, padded with zeros to 12 x 15 and read row by row, as the published networks read it."""
    out = np.zeros((ROWS, COLS))
    out[:m.shape[0], :m.shape[1]] = m
    return out.ravel()


def degrees(m, axis, k):
    """The sorted row (or column) sums, padded: the dimension of each projective space, or the degree of each polynomial."""
    s = np.sort(m.sum(axis))[::-1]
    return np.r_[s, np.zeros(k - len(s))]


M = np.array([pad(m) for m in mats])
Xv = {"matrix": pd.DataFrame(M).add_prefix("a"),
      "size": pd.DataFrame({"n_spaces": meta["n_spaces"], "n_polynomials": meta["n_polynomials"],
                            "total_degree": [m.sum() for m in mats], "zeros": [(m == 0).sum() for m in mats],
                            "largest_entry": [m.max() for m in mats]}),
      "row_degrees": pd.DataFrame([degrees(m, 1, ROWS) for m in mats]).add_prefix("r"),
      "column_degrees": pd.DataFrame([degrees(m, 0, COLS) for m in mats]).add_prefix("c")}

X_all = pd.concat([v.add_prefix(f"{k}_") for k, v in Xv.items()], axis=1)
rep = {f"our mlp, {int((1 - s) * 100)}% of the list to train (their set-up), 5 random splits: accuracy, macro F1":
       fmt(holdout(X_all, y, "multiclass", "mlp", ["accuracy", "macro_f1"], n=5, test_size=s, stratify=True))
       for s in (0.7, 0.3)}

two_designs(
    "MAT-06", "Hodge number h11 of Calabi-Yau threefolds (CICY)", Xv, y, "multiclass", "accuracy", HERE,
    extra=("macro_f1",), class_names=classes,
    labels={"matrix": "the configuration matrix itself, padded with zeros to 12 by 15",
            "size": "how big it is: how many projective spaces and polynomials, the total degree, how many zeros",
            "row_degrees": "the sorted row sums: the dimension of each projective space plus one",
            "column_degrees": "the sorted column sums: the degree of each defining polynomial"},
    paper="Erbin H., Finotello R. (2021). Machine learning for complete intersection Calabi-Yau manifolds: a "
          "methodological study. Physical Review D 103, 126014; the list and the task are from Bull K., He Y.-H., "
          "Jejjala V., Mishra C. (2018). Machine learning CICY threefolds. Physics Letters B 785, 65-72",
    published={"Erbin & Finotello 2021, inception-like network, 70% of the list to train": 0.99,
               "Erbin & Finotello 2021, inception-like network, 30% of the list to train": 0.97},
    reproduced=rep,
    notes=[f"{n_all:,} manifolds in the list; the 22 whose Hodge numbers are not recorded and the "
           f"{n_all - 22 - len(meta)} whose Hodge number is seen fewer than 25 times (h11 of 1, 14, 15, 16 or 19) are "
           f"left out, which leaves {len(meta):,} manifolds and {len(levels)} values of h11, about 1% of the list set "
           f"aside.",
           "The published numbers come from training on 30% and on 70% of the list; both are reproduced above with our "
           "neural network on all four descriptions pooled, so the paper's figure and ours are on the same footing "
           "before CFA is brought in.",
           "h^(1,1) equals the number of projective spaces for 62% of the list, so the size view alone is a strong "
           "scoring system; this is why the published work treats the matrix itself as the interesting input.",
           "The rows and columns of a configuration matrix can be permuted without changing the manifold, so the "
           "padded matrix holds one arbitrary ordering of each; the row and column degree views are sorted, and so do "
           "not depend on the ordering."])

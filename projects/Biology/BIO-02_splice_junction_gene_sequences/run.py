"""BIO-02: splice-junction gene sequences (primate DNA). 3,190 windows of 60 bases; predict whether the window's centre
is an exon-intron boundary (EI, donor), an intron-exon boundary (IE, acceptor) or neither.
Measure: accuracy; macro F1 also reported. Each of the 60 positions is a category (A, C, G, T; a few ambiguity codes).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-02_splice_junction_gene_sequences/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import StratifiedKFold

from cfa import fetch, run_project, unzip
from cfa.models import Prep, make

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/69/molecular+biology+splice+junction+gene+sequences.zip", "BIO-02"))
raw = pd.read_csv(d / "splice.data", header=None, skipinitialspace=True)
classes = ["EI", "IE", "N"]
y = raw[0].map({c: i for i, c in enumerate(classes)}).to_numpy()
X = pd.DataFrame([list(s.strip()) for s in raw[2]], columns=[f"p{i:02d}" for i in range(-30, 30)])

# their set-up: 1,000 random examples, 10-fold cross-validation, error rate within each class
def per_class_error(name, n=1000, seed=0):
    rng = np.random.default_rng(seed)
    keep = rng.choice(len(y), n, replace=False)
    Xs, ys, pred = X.iloc[keep].reset_index(drop=True), y[keep], np.zeros(n, int)
    for tr, te in StratifiedKFold(10, shuffle=True, random_state=seed).split(Xs, ys):
        p = Prep().fit(Xs.iloc[tr])
        pred[te] = make(name, "multiclass", len(tr), 3, seed).fit(p.transform(Xs.iloc[tr]), ys[tr]).scores(p.transform(Xs.iloc[te])).argmax(1)
    return ", ".join(f"{c} {100 * np.mean(pred[ys == i] != i):.2f}" for i, c in [(2, "neither"), (0, "EI"), (1, "IE")])

rep = {m: per_class_error(m) for m in ("mlp", "knn")}
run_project(
    "BIO-02", "Splice-junction gene sequences", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes,
    paper="Noordewier M.O., Towell G.G., Shavlik J.W. (1991). Training knowledge-based neural networks to recognize genes in "
          "DNA sequences. Advances in Neural Information Processing Systems 3, 530-536; the error table is in the data set's "
          "splice.names (10-fold cross-validation on 1,000 random examples)",
    published={"KBANN, error % within each class: neither, EI, IE": "4.62, 7.56, 8.47",
               "backpropagation network": "5.29, 5.74, 10.75", "nearest neighbour": "31.11, 11.65, 9.09"},
    reproduced={f"our {m}, error % within each class (their set-up)": v for m, v in rep.items()},
    notes=["Each base position is one-hot encoded (A, C, G, T; ambiguity codes are rarer than 1% and dropped).",
           "3,190 rows: small, so 10 extra splits."])

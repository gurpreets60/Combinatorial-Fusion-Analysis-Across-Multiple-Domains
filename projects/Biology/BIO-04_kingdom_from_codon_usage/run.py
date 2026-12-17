"""BIO-04: kingdom from codon usage. 12,964 genomes from the CUTG database, the frequency of each of the 64 codons; predict
the kingdom: archaea, bacteria, eukaryote, bacteriophage or virus (as in Khomtchouk 2020: nuclear, mitochondrial and
chloroplast genomes only, plasmids left out, the six eukaryote groups merged).
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-04_kingdom_from_codon_usage/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/577/codon+usage.zip", "BIO-04"))
df = pd.read_csv(d / "codon_usage.csv", low_memory=False)
df = df[df["DNAtype"].isin([0, 1, 2]) & (df["Kingdom"] != "plm")]
codons = df.columns[5:]
df[codons] = df[codons].apply(pd.to_numeric, errors="coerce")
df = df.dropna(subset=codons).reset_index(drop=True)             # 2 rows with text in a codon column
kingdom = {"arc": "archaea", "bct": "bacteria", "phg": "bacteriophage", "vrl": "virus"}
classes = ["archaea", "bacteria", "eukaryote", "bacteriophage", "virus"]
y = df["Kingdom"].map(lambda k: kingdom.get(k, "eukaryote")).map({c: i for i, c in enumerate(classes)}).to_numpy()
X = df[codons]

rep = {m: kfold(X, y, "multiclass", m, ["accuracy", "macro_f1"], folds=5) for m in ("knn", "rf")}   # their set-up: 5-fold CV
run_project(
    "BIO-04", "Kingdom from codon usage", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes,
    paper="Khomtchouk B.B. (2020). Codon usage bias levels predict taxonomic identity and genetic composition. bioRxiv "
          "2020.10.26.356295 (5-fold cross-validation on an 80% training part)",
    published={"Khomtchouk 2020, 1-nearest neighbour (best of five), accuracy": 0.9660, "... its macro F1": 0.9293,
               "Khomtchouk 2020, random forest, accuracy": 0.9298, "... its macro F1": 0.8611},
    reproduced={f"our {m}, 5-fold cross-validation (their set-up, all rows)": fmt(r) for m, r in rep.items()},
    notes=["The paper's best nearest-neighbour model uses 1 neighbour; ours uses 15 (weighted by distance), as in every project.",
           "Two genomes with text in a codon column are left out (12,962 remain; the paper reports 12,964).",
           "126 archaea: small by the rarest-class rule, so 10 extra splits."])

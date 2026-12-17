"""BIO-07: liver cirrhosis from the gut microbiome. 232 stool metagenomes (118 cirrhosis patients, 114 controls) from Qin
et al.'s Chinese cohort, as curated by the MetAML meta-analysis; predict cirrhosis from the relative abundance of bacterial
species. Species abundances only, as in the paper's main analysis.
Measure: AUC, as in Pasolli et al. (2016); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-07_liver_cirrhosis_from_the_gut_microbiome/run.py"""
import bz2
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
f = fetch("https://github.com/SegataLab/metaml/raw/master/data/abundance.txt.bz2", "BIO-07")
with bz2.open(f, "rt") as fh:
    rows = [ln.rstrip("\n").split("\t") for ln in fh]
tab = {r[0]: r[1:] for r in rows}
study = np.array(tab["dataset_name"])
keep = np.flatnonzero(study == "Quin_gut_liver_cirrhosis")
disease = np.array(tab["disease"])[keep]
y = (disease == "cirrhosis").astype(int)

# species-level abundances only (|s__ and not strain level |t__), as in the paper's species analysis
taxa = [r[0] for r in rows if r[0].startswith("k__") and "|s__" in r[0] and "|t__" not in r[0]]
names = [t.split("|s__")[-1] for t in taxa]
X = pd.DataFrame({n: np.array(tab[t], float)[keep] for n, t in zip(names, taxa)})
X = X.loc[:, X.std() > 0]

rep = {m: fmt(kfold(X, y, "binary", m, ["auc", "accuracy"], folds=10)) for m in ("rf", "svm")}
run_project(
    "BIO-07", "Liver cirrhosis from the gut microbiome", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Pasolli E., Truong D.T., Malik F., Waldron L., Segata N. (2016). Machine learning meta-analysis of large "
          "metagenomic datasets: tools and biological insights. PLoS Computational Biology 12(7), e1004977 (open access)",
    published={"Pasolli et al. 2016, best classifier (random forest or SVM) on species abundance, AUC "
               "(95% CI 0.909-0.981)": 0.945},
    reproduced={f"our {m}, 10-fold cross-validation (their set-up, all 232 samples): AUC, accuracy": r
                for m, r in rep.items()},
    notes=[f"{X.shape[1]:,} species vary across these samples, from {len(taxa):,} in the curated table; there are 232 "
           f"samples, so the table is about {X.shape[1] // len(X)} times wider than it is tall. Nothing is selected "
           f"beforehand.",
           "The paper's number comes from stratified cross-validation with support vector machines and random forests, "
           "its best classifier of the two; our reproduction repeats that set-up with our own versions of those two "
           "models, and the project's own number comes from one 80/20 split with ten more splits.",
           "Cirrhosis is the most predictable of the six diseases in the meta-analysis (AUC 0.945, against 0.873 for "
           "colorectal cancer and 0.890 for inflammatory bowel disease), so the headroom above the best single model "
           "here is small.",
           "The samples were collected in two stages of the original study; the paper shows that a model trained on one "
           "stage carries over to the other. The stage is not used here, so a random split can put the same stage on "
           "both sides, which is the paper's own cross-validation setting.",
           "232 samples with the rarest class at 114: small by the rule, so ten extra splits."])

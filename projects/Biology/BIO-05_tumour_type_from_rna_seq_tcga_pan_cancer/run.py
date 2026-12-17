"""BIO-05: tumour type from RNA-seq (TCGA pan-cancer). 801 tumour samples, the expression of 20,531 genes measured by
Illumina HiSeq; predict which of five cancers the sample comes from: breast (BRCA), kidney clear-cell (KIRC), colon
adenocarcinoma (COAD), lung adenocarcinoma (LUAD), prostate adenocarcinoma (PRAD).
Measure: accuracy; macro F1 also reported. Far more genes than samples, so this is the widest table in the catalogue.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-05_tumour_type_from_rna_seq_tcga_pan_cancer/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, untar, unzip

HERE = Path(__file__).resolve().parent
d = untar(unzip(fetch("https://archive.ics.uci.edu/static/public/401/gene+expression+cancer+rna+seq.zip", "BIO-05"))
          / "TCGA-PANCAN-HiSeq-801x20531.tar.gz") / "TCGA-PANCAN-HiSeq-801x20531"
X = pd.read_csv(d / "data.csv", index_col=0)
lab = pd.read_csv(d / "labels.csv", index_col=0)
classes = ["BRCA", "KIRC", "COAD", "LUAD", "PRAD"]
y = lab.loc[X.index, "Class"].map({c: i for i, c in enumerate(classes)}).to_numpy()
X = X.loc[:, X.std() > 0].reset_index(drop=True)                  # genes that never vary carry nothing

run_project(
    "BIO-05", "Tumour type from RNA-seq (TCGA pan-cancer)", X, y, "multiclass", "accuracy", HERE, phase=2,
    extra=("macro_f1",), class_names=classes, repeats=0,
    paper="Weinstein J.N. et al. (The Cancer Genome Atlas Research Network) (2013). The Cancer Genome Atlas Pan-Cancer "
          "analysis project. Nature Genetics 45, 1113-1120",
    published={},
    notes=["The paper describes the Pan-Cancer project and the data this extract comes from; it reports no classification "
           "accuracy, so ours is the first predictive number here.",
           f"{X.shape[1]:,} of the 20,531 genes vary across the samples and are kept; there are {len(X)} samples, so there "
           f"are about {X.shape[1] // len(X)} times more inputs than samples. Nothing is selected beforehand: every model "
           f"sees every gene, and the preprocessing (median, clipping, standardising) is fitted on the training part only.",
           "The five tumour types are easy to tell apart from expression, so every model scores near the ceiling and there "
           "is little room for a combination to gain; the run is kept for the record of a very wide table.",
           "Class sizes: BRCA 300, KIRC 146, LUAD 141, PRAD 136, COAD 78.",
           "The small-data rule would ask for ten more splits, and they are not run here: with 20,531 genes and 801 "
           "samples one split already costs about twenty minutes, and eleven would cost a working day for a task where "
           "every model is at the ceiling. This is the one project where that rule is set aside, and the reason is "
           "written here rather than left to be inferred."])

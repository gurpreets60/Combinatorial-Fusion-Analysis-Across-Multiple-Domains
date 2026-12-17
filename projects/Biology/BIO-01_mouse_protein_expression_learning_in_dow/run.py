"""BIO-01: mouse protein expression (learning in a Down syndrome model). 72 mice (control or trisomic; memantine or saline;
shocked before or after the context, so learning or not), 15 measurements each of 77 cortex proteins: 1,080 rows; predict
the mouse's class (8 = genotype x treatment x behaviour). The 15 measurements of a mouse stay together: a split is by mouse.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-01_mouse_protein_expression_learning_in_dow/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/342/mice+protein+expression.zip", "BIO-01"))
df = pd.read_excel(d / "Data_Cortex_Nuclear.xls")
classes = sorted(df["class"].unique())
y = df["class"].map({c: i for i, c in enumerate(classes)}).to_numpy()
mouse = df["MouseID"].str.split("_").str[0].to_numpy()
X = df.drop(columns=["MouseID", "Genotype", "Treatment", "Behavior", "class"])   # the last four are the answer

run_project(
    "BIO-01", "Mouse protein expression (Down syndrome model)", X, y, "multiclass", "accuracy", HERE, phase=2,
    extra=("macro_f1",), groups=mouse, class_names=classes,
    paper="Higuera C., Gardiner K.J., Cios K.J. (2015). Self-organizing feature maps identify proteins critical to learning in "
          "a mouse model of Down syndrome. PLOS ONE 10(6), e0129126",
    published={"Higuera et al. 2015 cluster the mice without labels (self-organizing maps); the paper reports no classifier's accuracy": "none given"},
    notes=["Each mouse's 15 measurements are technical repeats, so splits and folds keep a mouse whole (72 mice: about 58 "
           "for training and 14 for testing, with every class on both sides where possible). A random split of rows would "
           "test on mice the models already saw and overstate accuracy.",
           "1.6% of the protein values are missing: filled with the training median."])

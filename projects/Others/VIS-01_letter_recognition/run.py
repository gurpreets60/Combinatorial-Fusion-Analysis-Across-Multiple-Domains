"""VIS-01: letter recognition (Frey & Slate). 20,000 images of the 26 capital letters in 20 fonts, randomly distorted,
16 inputs (box position and size, number of on pixels, mean and variance of x and y, correlations, edge counts);
predict the letter.
Split: the first 16,000 for training and the last 4,000 for testing, as in the paper.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/VIS-01_letter_recognition/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/59/letter+recognition.zip", "VIS-01"))
df = pd.read_csv(d / "letter-recognition.data", header=None,
                 names=["letter", "x_box", "y_box", "width", "high", "onpix", "x_bar", "y_bar", "x2bar", "y2bar", "xybar",
                        "x2ybr", "xy2br", "x_ege", "xegvy", "y_ege", "yegvx"])
letters = sorted(df["letter"].unique())
y = df.pop("letter").map({c: i for i, c in enumerate(letters)}).to_numpy()
test = np.arange(16000, 20000)

run_project(
    "VIS-01", "Letter recognition", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",), test_index=test,
    split_label="The paper's split: the first 16,000 for training, the last 4,000 for testing", class_names=letters,
    paper="Frey P.W., Slate D.J. (1991). Letter recognition using Holland-style adaptive classifiers. Machine Learning 6(2), "
          "161-182",
    published={"Frey & Slate 1991 (as summarised in the data set's notes): best accuracy, Holland-style adaptive classifiers": "a little over 0.80"},
    notes=["Official split, so no extra splits."])

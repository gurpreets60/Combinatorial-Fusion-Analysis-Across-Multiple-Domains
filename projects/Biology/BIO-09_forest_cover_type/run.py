"""BIO-09: forest cover type. 581,012 cells of 30 m in four wilderness areas of the Roosevelt National Forest, Colorado,
each with ten cartographic measurements (elevation, aspect, slope, distances to water, roads and fire points, hillshade at
three times of day) and the wilderness area and soil type as indicators; predict which of seven tree species dominates.
The official split is used: the first 15,120 cells (2,160 of each species) choose, the remaining 565,892 test.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-09_forest_cover_type/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, official

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/31/covertype.zip", "BIO-09"))
cols = (["elevation", "aspect", "slope", "horizontal_distance_to_hydrology", "vertical_distance_to_hydrology",
         "horizontal_distance_to_roadways", "hillshade_9am", "hillshade_noon", "hillshade_3pm",
         "horizontal_distance_to_fire_points"]
        + [f"wilderness_area_{i}" for i in range(1, 5)] + [f"soil_type_{i}" for i in range(1, 41)] + ["cover_type"])
df = pd.read_csv(d / "covtype.data.gz", header=None, names=cols)
classes = ["spruce/fir", "lodgepole pine", "ponderosa pine", "cottonwood/willow", "aspen", "douglas-fir", "krummholz"]
y = df.pop("cover_type").to_numpy() - 1
test = np.arange(15120, len(df))                                  # the official test cells; the first 15,120 train and validate

rep = {m: fmt(official(df, y, "multiclass", m, ["accuracy", "macro_f1"], test)) for m in ("mlp", "lda")}
run_project(
    "BIO-09", "Forest cover type", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The official split: the first 15,120 cells (2,160 of each species) choose, the last 565,892 test",
    paper="Blackard J.A., Dean D.J. (1999). Comparative accuracies of artificial neural networks and discriminant analysis "
          "in predicting forest cover types from cartographic variables. Computers and Electronics in Agriculture 24, 131-151",
    published={"Blackard & Dean 1999, neural network, accuracy on the 565,892 test cells": 0.7058,
               "Blackard & Dean 1999, linear discriminant analysis, the same cells": 0.5838},
    reproduced={f"our {m}, the official split (their set-up): accuracy, macro F1": r for m, r in rep.items()},
    notes=["The training part is balanced by design (2,160 cells of each species) while the test part is not "
           "(lodgepole pine 48.8%, spruce/fir 36.5%, cottonwood/willow 0.5%), which is the published protocol; a "
           "classifier that always answered lodgepole pine would score 0.488 there.",
           "The paper's neural network had one hidden layer of 120 units trained on the same 11,340 cells with 3,780 "
           "held out for stopping; ours uses the whole 15,120 with its own internal validation split, as in every "
           "project, so it sees 3,780 cells more.",
           "The wilderness area and soil type arrive as 44 indicator columns and are kept that way."])

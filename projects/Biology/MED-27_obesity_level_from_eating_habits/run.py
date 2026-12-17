"""MED-27: obesity level from eating habits (Mexico, Peru, Colombia). 2,111 records (23% from a web survey, 77% made
synthetically with SMOTE by the data's authors), 16 inputs (sex, age, height, weight, family history, eating habits,
water, physical activity, screen time, alcohol, transport); predict one of seven levels from insufficient weight to
obesity type III.
Measure: accuracy; macro F1 also reported.
The levels are cut from the body-mass index, weight / height^2. Two versions are run:
  with_height_weight: all 16 inputs, as in the papers;
  habits_only: height and weight left out, so the label must come from habits and condition.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-27_obesity_level_from_eating_habits/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition.zip", "MED-27"))
df = pd.read_csv(d / "ObesityDataSet_raw_and_data_sinthetic.csv")
classes = ["Insufficient_Weight", "Normal_Weight", "Overweight_Level_I", "Overweight_Level_II", "Obesity_Type_I",
           "Obesity_Type_II", "Obesity_Type_III"]
y = df.pop("NObeyesdad").map({c: i for i, c in enumerate(classes)}).to_numpy()
paper = ("De-La-Hoz-Correa E., Mendoza-Palechor F.E., De-La-Hoz-Manotas A., Morales-Ortega R.C., Sánchez Hernández B.A. "
         "(2019). Obesity level estimation software based on decision trees. Journal of Computer Science 15(1), 67-77 "
         "(the data: Palechor F.M., de la Hoz Manotas A. (2019), Data in Brief 25, 104344)")

for name, X, title in [("with_height_weight", df, "Obesity level (all inputs)"),
                       ("habits_only", df.drop(columns=["Height", "Weight"]), "Obesity level (habits and condition only)")]:
    rep = kfold(X, y, "multiclass", "tree", ["accuracy"], folds=10)
    run_project(
        "MED-27", title, X, y, "multiclass", "accuracy", HERE / name, phase=2, extra=("macro_f1",),
        class_names=[c.replace("_", " ").lower() for c in classes], paper=paper,
        published={"De-La-Hoz-Correa et al. 2019 (abstract): decision tree (J48), all inputs, precision": 0.974}
                  if name == "with_height_weight" else {"no published number for this version": "-"},
        reproduced={"our decision tree, 10-fold cross-validation: accuracy": fmt(rep)},
        notes=["Weka reports precision; accuracy is given here.",
               "77% of the records are synthetic (SMOTE): many lie between two real records, so a random split puts close "
               "relatives on both sides and flatters every model.",
               "With height and weight the label is almost a formula of two inputs; without them it is a real prediction.",
               "2,111 rows: small, so 10 extra splits."])
index(HERE, "MED-27 Obesity level from eating habits: with and without height and weight")

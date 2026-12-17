"""ROB-01: wall-following robot navigation (SCITOS G5). 5,456 time steps of a robot going round a room clockwise,
24 ultrasound distances around the robot; predict the move: forward (2,205), slight right (826), sharp right (2,097) or
slight left (328).
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Robotics/ROB-01_wall_following_robot_navigation/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/194/wall+following+robot+navigation+data.zip", "ROB-01"))
df = pd.read_csv(d / "sensor_readings_24.data", header=None)
classes = ["Move-Forward", "Slight-Right-Turn", "Sharp-Right-Turn", "Slight-Left-Turn"]
y = df.pop(24).map({c: i for i, c in enumerate(classes)}).to_numpy()
df.columns = [f"us{i + 1}" for i in range(24)]

run_project(
    "ROB-01", "Wall-following robot navigation", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=[c.replace("-", " ").lower() for c in classes],
    paper="Freire A.L., Barreto G.A., Veloso M., Varela A.T. (2009). Short-term memory mechanisms in neural network "
          "learning of robot navigation tasks: a case study. 6th Latin American Robotics Symposium (LARS 2009)",
    published={"Freire et al. 2009: four neural networks; no open copy of the numbers could be checked": "not checked"},
    notes=["The rows are consecutive readings (about 9 per second), so a random split puts near-identical neighbours on "
           "both sides; every model looks better than on a new run of the robot. The comparison of CFA with the best "
           "single model uses the same split, so it stays fair.",
           "328 slight-left turns: small by the rarest-class rule, so 10 extra splits."])

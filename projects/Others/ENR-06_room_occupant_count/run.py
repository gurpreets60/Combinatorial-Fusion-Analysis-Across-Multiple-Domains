"""ENR-06: room occupant count (IIIT Hyderabad, December 2017 and January 2018). 10,129 readings every 30 seconds from
seven sensor nodes: temperature, light and sound at four desks, CO2 and its slope, two motion sensors; predict how many
people are in the room (0-3).
Neighbouring readings are near copies, so each hour of recording stays on one side of every split (as a group); a
random split, as the paper's numbers suggest, is shown in the reproduction line.
Measure: macro F1 (8,228 empty readings, 459-748 for each count); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENR-06_room_occupant_count/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip", "ENR-06"))
df = pd.read_csv(d / "Occupancy_Estimation.csv")
hour = (df["Date"] + " " + df["Time"].str[:2]).factorize()[0]
y = df.pop("Room_Occupancy_Count").to_numpy()
X = df.drop(columns=["Date", "Time"])

rep = holdout(X, y, "multiclass", "rf", ["accuracy", "macro_f1"], n=5, stratify=True)
run_project(
    "ENR-06", "Room occupant count", X, y, "multiclass", "macro_f1", HERE, phase=2, extra=("accuracy",), groups=hour,
    class_names=["empty", "one", "two", "three"],
    paper="Singh A.P., Jain V., Chaudhari S., Kraemer F.A., Werner S., Garg V. (2018). Machine learning-based occupancy "
          "estimation using multivariate sensor nodes. IEEE Globecom Workshops (GC Wkshps 2018)",
    published={"Singh et al. 2018 (abstract): best accuracy": 0.984, "... best F1": 0.953},
    reproduced={"our random forest, 5 random 80/20 splits of readings (neighbours on both sides)": fmt(rep)},
    notes=["People were in the room on three of the seven days only, so whole days cannot be held out; hours can.",
           "The rarest count has 459 readings: small by the rarest-class rule, so 10 extra splits."])

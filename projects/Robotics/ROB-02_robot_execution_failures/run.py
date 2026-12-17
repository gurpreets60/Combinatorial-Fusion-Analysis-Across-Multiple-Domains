"""ROB-02: robot execution failures (five learning problems, LP1-LP5). Each item is a failure seen by a force-torque
sensor: 15 readings of 3 forces and 3 torques (90 inputs) right after the failure was detected. Predict the kind:
LP1 failures in approach to grasp (88 items, 4 kinds), LP2 failures in transfer of a part (47, 5), LP3 position of the
part after a transfer failure (47, 4), LP4 failures in approach to ungrasp (117, 3), LP5 failures in motion with a part
(164, 5).
Measure: accuracy.
Phase 2: five very different models, selection by the knee of cognitive diversity only; one sub-folder per problem.
Run: .venv/bin/python -I projects/Robotics/ROB-02_robot_execution_failures/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip", "ROB-02"))
about = {1: "failures in approach to grasp position", 2: "failures in transfer of a part", 3: "position of part after a transfer failure",
         4: "failures in approach to ungrasp position", 5: "failures in motion with part"}


def read(path):
    """A label line, then 15 lines of Fx Fy Fz Tx Ty Tz."""
    labels, rows, cur = [], [], []
    for line in open(path):
        t = line.split()
        if not t:
            continue
        if t[0].lstrip("-").isdigit():
            cur += [int(v) for v in t]
        else:
            if cur:
                rows.append(cur)
            labels.append(t[0])
            cur = []
    rows.append(cur)
    cols = [f"{q}_{s}" for s in range(1, 16) for q in ("Fx", "Fy", "Fz", "Tx", "Ty", "Tz")]
    return pd.DataFrame(np.array(rows), columns=cols), labels


for lp in range(1, 6):
    X, labels = read(d / f"lp{lp}.data")
    classes = sorted(set(labels), key=labels.index)
    y = np.array([classes.index(l) for l in labels])
    run_project(
        "ROB-02", f"Robot execution failures, LP{lp}: {about[lp]}", X, y, "multiclass", "accuracy", HERE / f"LP{lp}",
        phase=2, class_names=[c.replace("_", " ") for c in classes],
        paper="Lopes L.S., Camarinha-Matos L.M. (1998). Feature transformation strategies for a robot learning problem. "
              "In Liu H., Motoda H. (eds), Feature Extraction, Construction and Selection, Springer, 375-391",
        published={"Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked": "not checked"},
        notes=[f"{len(y)} items: tiny, so the test part has about {round(len(y) * 0.2)} items and one split says little; "
               "10 extra splits."])
index(HERE, "ROB-02: robot execution failures, five learning problems")

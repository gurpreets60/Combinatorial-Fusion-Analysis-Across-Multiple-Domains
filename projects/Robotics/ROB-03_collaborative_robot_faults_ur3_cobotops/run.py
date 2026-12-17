"""ROB-03: collaborative-robot faults (UR3 CobotOps). 7,409 time steps of a UR3 arm: current, temperature and speed of
its six joints and the tool current. Two questions, one sub-folder each:
  protective_stop: did the robot make a protective stop (278 of 7,355 steps with a label)?
  grip_lost: did the gripper lose its part (243 of 7,409)?
Measure: F1 for the fault (rare: under 4% of steps); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Robotics/ROB-03_collaborative_robot_faults_ur3_cobotops/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/963/ur3+cobotops.zip", "ROB-03"))
df = pd.read_excel(d / "dataset_02052023.xlsx")
inputs = [c for c in df.columns if c.startswith(("Current", "Temperature", "Speed", "Tool"))]

for target, name in [("Robot_ProtectiveStop", "protective_stop"), ("grip_lost", "grip_lost")]:
    sub = df[df[target].notna()].reset_index(drop=True)
    y = sub[target].astype(int).to_numpy()
    run_project(
        "ROB-03", f"Collaborative-robot faults: {name.replace('_', ' ')}", sub[inputs], y, "binary", "f1", HERE / name,
        phase=2, extra=("accuracy",),
        paper="Tyrovolas M., Aliev K., Antonelli D., Stylios C. (2024). Leveraging information flow-based fuzzy cognitive "
              "maps for interpretable fault diagnosis in industrial robotics. IFIP Advances in Information and "
              "Communication Technology (APMS 2024)",
        published={"Tyrovolas et al. 2024: fuzzy cognitive maps; no open copy of the numbers could be checked": "not checked"},
        notes=["Inputs: the 19 joint and tool measurements; the row number, time stamp and cycle number are left out.",
               "The steps are a time series, so a random split puts neighbouring steps on both sides; CFA and the best "
               "single model share the split, so the comparison stays fair.",
               f"{int(y.sum())} faults: small by the rarest-class rule, so 10 extra splits."])
index(HERE, "ROB-03: collaborative-robot faults (UR3 CobotOps), two questions")

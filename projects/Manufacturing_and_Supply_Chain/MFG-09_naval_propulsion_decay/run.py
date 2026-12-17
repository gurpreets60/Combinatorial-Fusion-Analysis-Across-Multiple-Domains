"""MFG-09: naval propulsion decay (a simulated frigate's gas-turbine plant). 11,934 steady states, 16 measures (lever
position, speed, shaft torque, turbine and generator revolutions, propeller torques, temperatures and pressures across
the compressor and turbine, injection control, fuel flow); predict the compressor's decay coefficient (0.95-1.00), written in thousandths (950-1000) so that the errors show at
four decimals.
Measure: MAE (in thousandths of the coefficient); R2 also reported. Near the ceiling for tree models.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MFG-09_naval_propulsion_decay/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/316/condition+based+maintenance+of+naval+propulsion+plants.zip", "MFG-09"))
df = pd.read_csv(d / "UCI CBM Dataset" / "data.txt", sep=r"\s+", header=None)
df.columns = ["lever", "speed", "gt_torque", "gt_rpm", "gg_rpm", "prop_torque_s", "prop_torque_p", "t48", "t1", "t2",
              "p48", "p1", "p2", "p_exh", "tic", "fuel_flow", "compressor_decay", "turbine_decay"]
y = df.pop("compressor_decay").to_numpy() * 1000        # in thousandths: 950-1000
X = df.drop(columns="turbine_decay")              # the other target

run_project(
    "MFG-09", "Naval propulsion decay (compressor)", X, y, "regression", "mae", HERE, phase=2, extra=("r2",),
    paper="Coraddu A., Oneto L., Ghio A., Savio S., Anguita D., Figari M. (2016). Machine learning approaches for improving "
          "condition-based maintenance of naval propulsion plants. Proceedings of the IMechE, Part M: Journal of "
          "Engineering for the Maritime Environment 230(1), 136-153",
    published={"Coraddu et al. 2016: errors of several learners; no open copy of the numbers could be checked": "not checked"},
    notes=["The decay coefficient is written in thousandths (950-1000): an MAE of 0.5 is 0.0005 of the coefficient. "
           "The models are unaffected (targets are standardised where a model needs it).",
           "The turbine's decay coefficient, the data set's second target, is left out of the inputs.",
           "Two inputs (compressor inlet temperature and pressure) are constant in the simulation.",
           "11,934 rows: one split."])

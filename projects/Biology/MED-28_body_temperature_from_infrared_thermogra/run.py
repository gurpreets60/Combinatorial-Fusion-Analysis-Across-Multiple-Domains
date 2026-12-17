"""MED-28: body temperature from infrared thermography (University of Maryland, 2016-2018). 1,020 people, the facial
temperatures from a FLIR camera (forehead, inner canthi, mouth, whole face; maxima and averages), sex, age group,
ethnicity, room temperature, humidity and distance; predict the oral temperature (thermometer in monitor mode, °C).
Measure: RMSE (°C), the paper's root-mean-square difference; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-28_body_temperature_from_infrared_thermogra/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project
from cfa.reproduce import fmt, holdout

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/925/data.csv", "MED-28", "data.csv"))
y = df.pop("aveOralM").to_numpy()
X = df.drop(columns=["SubjectID", "aveOralF"])        # fast-mode oral reading: another reading of the answer

# their set-up: a line from one facial temperature to the oral one, 60% of the people to fit it, 40% to test
rep = holdout(X[["T_Max1"]], y, "regression", "ridge", ["rmse"], n=100, test_size=0.4)
run_project(
    "MED-28", "Body temperature from infrared thermography", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",),
    paper="Wang Q., Zhou Y., Ghassemi P., McBride D., Casamento J.P., Pfefer T.J. (2022). Infrared thermography for "
          "measuring elevated body temperature: clinical accuracy, calibration, and evaluation. Sensors 22(1), 215",
    published={"Wang et al. 2022, Table 5 (this camera, IRT-1): oral temperature from the whole-face maximum, ordinary "
               "least squares, root-mean-square difference on 40% of the people (°C)": 0.33,
               "... their best, segmented linear regression": 0.29},
    reproduced={"our line on the whole-face maximum (T_Max1), 100 random 60/40 splits (their set-up): RMSE": fmt(rep)},
    notes=["The paper averages several rounds of images per person and does not say in the text we read which oral "
           "thermometer mode it used as the reference; monitor mode is used here.",
           "1,020 rows: small, so 10 extra splits."])

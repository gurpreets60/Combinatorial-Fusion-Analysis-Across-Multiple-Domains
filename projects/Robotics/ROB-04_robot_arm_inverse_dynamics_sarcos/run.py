"""ROB-04: robot-arm inverse dynamics (SARCOS anthropomorphic arm, seven joints). 48,933 samples of the position,
velocity and acceleration of each joint (21 inputs); predict the torque of joint 1. Official split: 44,484 training,
4,449 test samples.
Measure: RMSE; R2 also reported. The papers' standardized MSE (MSE divided by the variance of the test targets) is
1 - R2 here.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Robotics/ROB-04_robot_arm_inverse_dynamics_sarcos/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat
from sklearn.linear_model import LinearRegression

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
tr = loadmat(fetch("http://gaussianprocess.org/gpml/data/sarcos_inv.mat", "ROB-04", "sarcos_inv.mat"))["sarcos_inv"]
te = loadmat(fetch("http://gaussianprocess.org/gpml/data/sarcos_inv_test.mat", "ROB-04", "sarcos_inv_test.mat"))["sarcos_inv_test"]
cols = [f"{q}{j}" for q in ("pos", "vel", "acc") for j in range(1, 8)]
X = pd.DataFrame(np.vstack([tr[:, :21], te[:, :21]]), columns=cols)
y = np.concatenate([tr[:, 21], te[:, 21]])
test = np.arange(len(tr), len(y))

# their baseline: a linear regression on the official split, standardized MSE
lin = LinearRegression().fit(tr[:, :21], tr[:, 21])
smse = float(np.mean((lin.predict(te[:, :21]) - te[:, 21]) ** 2) / np.var(te[:, 21]))
run_project(
    "ROB-04", "Robot-arm inverse dynamics (SARCOS)", X, y, "regression", "rmse", HERE, phase=2, extra=("r2",),
    test_index=test, split_label="The data set's official split (44,484 training, 4,449 test samples)",
    paper="Vijayakumar S., D'Souza A., Schaal S. (2005). Incremental online learning in high dimensions. Neural Computation "
          "17(12), 2602-2634; results as tabulated by Rasmussen C.E., Williams C.K.I. (2006), Gaussian Processes for "
          "Machine Learning, MIT Press, Table 2.1",
    published={"Rasmussen & Williams 2006, Table 2.1, standardized MSE: linear regression": 0.075,
               "... rigid-body dynamics model": 0.104, "... LWPR (Vijayakumar et al.)": 0.040, "... Gaussian process": 0.011},
    reproduced={"our ordinary least squares on the official split: standardized MSE": f"{smse:.4f}"},
    notes=["Standardized MSE = 1 - R2 on the test part; the R2 run below gives the comparison with the table.",
           "44,484 training rows: the SVR is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

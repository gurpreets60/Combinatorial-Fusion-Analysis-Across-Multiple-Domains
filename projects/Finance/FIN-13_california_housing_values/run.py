"""FIN-13: California housing values (1990 census). 20,640 block groups, 8 inputs (median income, median house age, rooms,
bedrooms, population, households, latitude, longitude); predict the log of the median house value, as Pace & Barry did.
Measure: RMSE of log value; R2 and MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-13_california_housing_values/run.py"""
from pathlib import Path

import numpy as np

from cfa import run_project
from cfa.data import openml

HERE = Path(__file__).resolve().parent
df, target = openml(537, "FIN-13")
y = np.log(df.pop(target).to_numpy())

run_project(
    "FIN-13", "California housing values", df, y, "regression", "rmse", HERE, phase=2, extra=("r2", "mae"),
    paper="Pace R.K., Barry R. (1997). Sparse spatial autoregressions. Statistics & Probability Letters 33(3), 291-297",
    published={"Pace & Barry 1997: a spatial autoregression of log value on income, age, rooms, bedrooms, population and "
               "households, against least squares; no open copy of its numbers could be checked": "not checked"},
    notes=["Values are capped at 500,001 dollars in the census file (992 block groups); they are kept as they are.",
           "The paper's model uses the neighbours' values (a spatial lag); ours use only each block group's own inputs, "
           "latitude and longitude included.",
           "20,640 rows: above 10,000 rows the SVR is replaced by a kernel approximation (Nystroem, 1,000 components) with ridge regression."])

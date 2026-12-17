"""FIN-14: Ames house prices (Iowa, 2006-2010). 2,930 residential sales, 79 inputs (23 nominal, 23 ordinal, 14 discrete,
20 continuous in the paper's count); predict the log of the sale price. The paper's advice is followed: the 5 houses above
4,000 square feet of living area are left out (2,925 remain).
Measure: RMSE of log price; R2 and MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-14_ames_house_prices/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://jse.amstat.org/v19n3/decock/AmesHousing.txt", "FIN-14", "AmesHousing.txt"), sep="\t")
df = df[df["Gr Liv Area"] <= 4000].drop(columns=["Order", "PID"]).reset_index(drop=True)
y = np.log(df.pop("SalePrice").to_numpy())
df["MS SubClass"] = df["MS SubClass"].astype(str)        # a dwelling-type code, not a quantity

run_project(
    "FIN-14", "Ames house prices", df, y, "regression", "rmse", HERE, phase=2, extra=("r2", "mae"),
    paper="De Cock D. (2011). Ames, Iowa: alternative to the Boston housing data as an end of semester regression project. "
          "Journal of Statistics Education 19(3)",
    published={"De Cock 2011: a teaching data set; the paper reports no model's error to compare with": "none given"},
    notes=["The paper recommends removing the five houses above 4,000 square feet (three partial sales and two unusual "
           "sales); they are removed here.",
           "Text columns (zoning, neighbourhood, quality grades and the like) are one-hot encoded for levels seen in at "
           "least 1% of the training rows; missing values in them mean 'none' (no alley, no pool, ...) and become their "
           "own level.",
           "2,925 rows: small, so 10 extra splits."])

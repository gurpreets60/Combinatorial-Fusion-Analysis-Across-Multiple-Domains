"""SOC-02: violent crime rate of US communities (1990 census, 1990 LEMAS police survey, 1995 FBI crime report). 1,994
communities, 122 inputs, each scaled to 0-1 by the data's authors (population, household size, age and race mix,
income, poverty, education, employment, family structure, immigration, housing, rent, police numbers and budget, ...);
predict violent crimes per 100,000 people (also scaled to 0-1).
Left out: state, county and community codes, the name, and the authors' fold number.
Measure: RMSE; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SOC-02_violent_crime_rate_of_us_communities/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/183/communities+and+crime.zip", "SOC-02"))
names = [l.split()[1] for l in open(d / "communities.names", encoding="latin-1") if l.startswith("@attribute")]
df = pd.read_csv(d / "communities.data", header=None, names=names, na_values="?")
y = df.pop("ViolentCrimesPerPop").to_numpy()
X = df.drop(columns=["state", "county", "community", "communityname", "fold"])

run_project(
    "SOC-02", "Violent crime rate of US communities", X, y, "regression", "rmse", HERE, phase=2, extra=("mae",),
    paper="Redmond M., Baveja A. (2002). A data-driven software tool for enabling cooperative information sharing among "
          "police departments. European Journal of Operational Research 141(3), 660-678",
    published={"Redmond & Baveja 2002 build a case-based tool to find similar communities; no prediction error to compare": "not comparable"},
    notes=["The 22 police-survey inputs are missing for 1,675 communities (84%); they get the training median.",
           "1,994 rows: small, so 10 extra splits."])

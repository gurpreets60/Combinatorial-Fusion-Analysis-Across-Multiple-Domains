"""EDU-01: secondary-school final grade in mathematics (two Portuguese schools, 2005-2006). 395 students, 30 inputs
(school, sex, age, home address type, family size and status, parents' education and jobs, reason for the school,
guardian, travel and study time, past failures, school and family support, paid classes, activities, nursery, wish for
higher education, internet, romance, family relations, free time, going out, alcohol use, health, absences); predict
the final grade G3 (0-20).
Two versions, as in the paper's input set-ups A and C: with the two earlier period grades G1 and G2, and without them.
Measure: RMSE; MAE also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/EDU-01_secondary_school_final_grade_portugal/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(unzip(fetch("https://archive.ics.uci.edu/static/public/320/student+performance.zip", "EDU-01")) / "student.zip")
df = pd.read_csv(d / "student-mat.csv", sep=";")
y = df.pop("G3").to_numpy().astype(float)
paper = ("Cortez P., Silva A. (2008). Using data mining to predict secondary school student performance. Proceedings of "
         "the 5th Future Business Technology Conference (FUBUTEC 2008), 5-12")
for name, X in (("with_G1_G2", df), ("without_grades", df.drop(columns=["G1", "G2"]))):
    run_project(
        "EDU-01", f"Final mathematics grade ({name.replace('_', ' ')})", X, y, "regression", "rmse", HERE / name, phase=2,
        extra=("mae",), paper=paper,
        published={"Cortez & Silva 2008: RMSE of random forests and others for set-ups A-C; the paper's server did not answer, so the numbers were not checked": "not checked"},
        notes=["38 students have G3 = 0 (they dropped out or missed the exam); kept, as in the paper.",
               "395 rows: small, so 10 extra splits."])
index(HERE, "EDU-01 Final mathematics grade: with and without the earlier grades")

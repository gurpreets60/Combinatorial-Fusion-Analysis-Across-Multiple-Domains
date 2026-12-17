"""ENR-05: office occupancy (Mons, Belgium, February 2015). One-minute readings of temperature, humidity, light, CO2 and
humidity ratio, plus seconds since midnight and weekday or weekend; predict whether the office is occupied.
Split: the official training set (8,143 minutes, 4-10 February) and the two official test sets, run separately:
test 1 (2,665 minutes, 2-4 February, door mostly closed) and test 2 (9,752 minutes, 11-18 February, door mostly open).
Measure: accuracy, as in the paper; MCC also reported. Near the ceiling.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/ENR-05_office_occupancy_detection/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, official
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip", "ENR-05"))


def read(f):
    t = pd.read_csv(d / f)
    when = pd.to_datetime(t.pop("date"))
    t["NSM"] = when.dt.hour * 3600 + when.dt.minute * 60 + when.dt.second
    t["weekend"] = (when.dt.weekday >= 5).astype(int)
    return t


train = read("datatraining.txt")
pub = {"test1": {"LDA": 0.979, "random forest": 0.9553}, "test2": {"LDA": 0.9933, "random forest": 0.9806}}
for name, f in (("test1", "datatest.txt"), ("test2", "datatest2.txt")):
    df = pd.concat([train, read(f)], ignore_index=True)
    y = df.pop("Occupancy").to_numpy()
    test = np.arange(len(train), len(df))
    rep = {m: official(df, y, "binary", m, ["accuracy"], test) for m in ("lda", "rf")}
    run_project(
        "ENR-05", f"Office occupancy detection ({name.replace('test', 'test set ')})", df, y, "binary", "accuracy",
        HERE / name, phase=2, extra=("mcc",), test_index=test,
        split_label=f"The official training set and {name.replace('test', 'test set ')}",
        paper="Candanedo L.M., Feldheim V. (2016). Accurate occupancy detection of an office room from light, temperature, "
              "humidity and CO2 measurements using statistical learning models. Energy and Buildings 112, 28-39",
        published={f"Candanedo & Feldheim 2016, {name.replace('test', 'test set ')}, all inputs with time of day and weekday, "
                   f"from the comments in the authors' published code: {m}": v for m, v in pub[name].items()},
        reproduced={f"our {m}, the official split": fmt(r) for m, r in rep.items()},
        notes=["Source of the published numbers: 'Model Development.R' in github.com/LuisM78/Occupancy-detection-data.",
               "Official split, so no extra splits."])
index(HERE, "ENR-05 Office occupancy detection: two official test sets")

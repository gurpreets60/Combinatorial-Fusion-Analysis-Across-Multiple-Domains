"""TEL-02: room from Wi-Fi signal strength (an office, recorded with a smartphone). 2,000 readings, 7 inputs (the
strength in dBm of the signal from each of seven routers); predict which of four rooms the phone is in (500 each).
Measure: accuracy; macro F1 also reported. Near the ceiling.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/TEL-02_room_from_wi_fi_signal_strength/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/422/wireless+indoor+localization.zip", "TEL-02"))
df = pd.read_csv(d / "wifi_localization.txt", sep="\t", header=None, names=[f"router{i}" for i in range(1, 8)] + ["room"])
y = df.pop("room").to_numpy() - 1

run_project(
    "TEL-02", "Room from Wi-Fi signal strength", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=["room 1", "room 2", "room 3", "room 4"],
    paper="Rohra J.G., Perumal B., Narayanan S.J., Thakur P., Bhatt R.B. (2017). User localization in an indoor environment "
          "using fuzzy hybrid of particle swarm optimization & gravitational search algorithm with neural networks. "
          "Advances in Intelligent Systems and Computing 546, 286-295",
    published={"Rohra et al. 2017: accuracy of their hybrid neural network; no open copy of the numbers could be checked": "not checked"},
    notes=["2,000 rows: small, so 10 extra splits."])

"""RET-03: hotel booking cancellation (a resort hotel and a city hotel in Portugal, arrivals July 2015 - August 2017).
119,390 bookings, 28 inputs known at booking (hotel, lead time, arrival date, nights, guests, meal, country, market segment,
channel, repeat guest, earlier cancellations, room type, changes, deposit, agent, company, waiting list, customer type,
daily rate, parking, special requests); predict cancellation (37%).
Left out: the reservation status and its date (they state the answer) and the room type assigned at check-in.
Measure: AUC; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Retail/RET-03_hotel_booking_cancellation/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv",
                       "RET-03", "hotels.csv"))
y = df.pop("is_canceled").to_numpy()
X = df.drop(columns=["reservation_status", "reservation_status_date", "assigned_room_type"])
for c in ("agent", "company"):
    X[c] = X[c].astype(str)                        # ids, not amounts

run_project(
    "RET-03", "Hotel booking cancellation", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",),
    paper="Antonio N., de Almeida A., Nunes L. (2019). Hotel booking demand datasets. Data in Brief 22, 41-49; and Antonio N., "
          "de Almeida A., Nunes L. (2017). Predicting hotel booking cancellations to decrease uncertainty and increase "
          "revenue. Tourism & Management Studies 13(2), 25-39",
    published={"Antonio et al. 2017 (abstract): accuracy above 90%, but on four other resort hotels' own records, not this file": "not comparable"},
    notes=["The file is the TidyTuesday copy of the Data in Brief data (both hotels in one table).",
           "Agent and company are ids: categories (the 30 commonest kept).",
           "Booking changes count changes up to arrival or cancellation, so they are only partly known at booking; kept, as "
           "in most uses of this file.",
           "119,390 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

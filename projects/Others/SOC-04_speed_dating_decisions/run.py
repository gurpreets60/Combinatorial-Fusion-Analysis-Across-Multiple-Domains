"""SOC-04: speed-dating matches (Columbia University experiment, 2002-2004). 8,378 four-minute dates in 21 events (each
date seen from both sides), inputs: both people's sign-up survey (age, race, field, goals, how often they date and go
out, career, 17 interests, expectations, the weight they give and the scores they expect for six attributes:
attractive, sincere, intelligent, fun, ambitious, shared interests), and both people's scorecard ratings of each other
from the date (the six attributes, how much they liked the other, the chance the other says yes, met before); predict a
match (both said yes; 1,380).
Left out: the two yes/no decisions (a match is both of them), and the surveys filled in after the event.
Every event stays on one side of every split (as a group), so test dates are with people never seen in training.
Measure: AUC; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/SOC-04_speed_dating_decisions/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("http://www.stat.columbia.edu/~gelman/arm/examples/speed.dating/Speed%20Dating%20Data.csv",
                       "SOC-04", "Speed Dating Data.csv"), encoding="latin-1")
y = df["match"].to_numpy()
event = df["wave"].to_numpy()
later = [c for c in df.columns if c.endswith(("_s", "_2", "_3"))] + ["satis_2", "length", "numdat_2", "you_call", "them_cal",
                                                                     "date_3", "numdat_3", "num_in_3"]
drop = ["iid", "id", "idg", "wave", "partner", "pid", "match", "dec", "dec_o", "match_es", "positin1", "field", "undergra",
        "mn_sat", "tuition", "from", "zipcode", "income", "career"]
X = df.drop(columns=[c for c in set(drop + later) if c in df.columns])
for c in ("race", "race_o", "field_cd", "career_c", "goal", "date", "go_out"):
    X[c] = X[c].astype("Int64").astype(str)       # codes, not amounts (missing becomes '<NA>')

run_project(
    "SOC-04", "Speed-dating matches", X, y, "binary", "auc", HERE, phase=2, extra=("accuracy",), groups=event,
    paper="Fisman R., Iyengar S.S., Kamenica E., Simonson I. (2006). Gender differences in mate selection: evidence from a "
          "speed dating experiment. The Quarterly Journal of Economics 121(2), 673-697",
    published={"Fisman et al. 2006 estimate what drives each decision (regressions); no prediction score to compare": "not comparable"},
    notes=["The data: the original file as posted with Gelman & Hill's book examples (stat.columbia.edu).",
           "The ratings are written on the same scorecard as the yes/no decision, so this predicts a match from what both "
           "people thought during the date, not before it.",
           "8,378 rows and 1,380 matches: above both small-data limits, so one split."])

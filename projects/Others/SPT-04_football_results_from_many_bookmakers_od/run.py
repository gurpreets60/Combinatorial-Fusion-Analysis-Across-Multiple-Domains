"""SPT-04: home win, draw or away win? Football-Data.co.uk: results and odds of six bookmakers for every match of 22 European
leagues, seasons 2012/13 to 2022/23. Each bookmaker is one scoring system (nothing is trained): the probabilities are the
inverse odds, scaled to sum to one.
Time order: the first nine seasons to choose, 2021/22 and 2022/23 to test. Measure: the ranked probability score (a forecast
pays for probability put far from what happened); lower is better.
Paper: Strumbelj (2014), International Journal of Forecasting 30, 934-943: which probabilities from odds forecast best.
Run: .venv/bin/python -I projects/Others/SPT-04_*/run.py"""
import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa import metrics as M

HERE = Path(__file__).resolve().parent
BOOKS = {"B365": "Bet365", "BW": "Bet&Win", "IW": "Interwetten", "PS": "Pinnacle", "VC": "VC Bet", "WH": "William Hill"}
rows = []
for s in ["1213", "1314", "1415", "1516", "1617", "1718", "1819", "1920", "2021", "2122", "2223"]:
    z = zipfile.ZipFile(fetch(f"https://www.football-data.co.uk/mmz4281/{s}/data.zip", "SPT-04", f"{s}.zip"))
    for n in z.namelist():
        d = pd.read_csv(io.BytesIO(z.read(n)), encoding="latin-1", on_bad_lines="skip").dropna(how="all")
        rows.append(d.assign(season=s))
D = pd.concat(rows, ignore_index=True)
odds = [b + r for b in BOOKS for r in "HDA"]
D[odds] = D[odds].apply(pd.to_numeric, errors="coerce")
D = D[D.FTR.isin(["H", "D", "A"]) & (D[odds] > 1).all(axis=1)].reset_index(drop=True)      # matches priced by all six
y = D.FTR.map({"H": 0, "D": 1, "A": 2}).to_numpy()
P = (1 / D[odds].to_numpy(float)).reshape(len(D), len(BOOKS), 3)
margin = P.sum(2).mean(0) - 1
P /= P.sum(2, keepdims=True)
X = pd.DataFrame(P.reshape(len(D), -1), columns=pd.MultiIndex.from_product([list(BOOKS.values()), list("HDA")]))
te = np.flatnonzero(D.season.isin(["2122", "2223"]))
print(f"{len(D):,} matches, {len(te):,} in the test seasons; results {np.bincount(y) / len(y)}")
raw = lambda p: float(M.measure("rps", y[te], p[te], M.ones(len(te)), 3)[0])
run_project("SPT-04", "Football results from six bookmakers' odds", X, y, "multiclass", "rps", HERE, test_index=te,
            split_label="Time order (2012/13 to 2020/21 to choose, 2021/22 and 2022/23 to test)", class_names=["home win", "draw", "away win"],
            extra=("logloss",), ready="The probabilities in six bookmakers' odds (inverse odds, scaled to sum to one).",
            paper="Strumbelj E. (2014). On determining probability forecasts from betting odds. International Journal of Forecasting 30(4), 934-943",
            reproduced={f"{b}, its own probabilities as they are (test seasons; margin {margin[i]:.1%})": round(raw(P[:, i]), 5) for i, b in enumerate(BOOKS.values())}
            | {"the plain average of the six (the market's usual consensus)": round(raw(P.mean(1)), 5)},
            notes=["Every candidate, single or fused, gets the same last step: one exponent and one factor per class, fitted on the training "
                   "seasons, that turn its scores into probabilities.",
                   "The six bookmakers are close to copies of one another, so this is a case where CFA has little to work with."])

"""ENV-10: a tropical cyclone's maximum wind 24 to 120 hours ahead, from the "early" guidance models in the National Hurricane
Center's ATCF archive (Atlantic and eastern North Pacific, 2017-2024), against the post-season best track.

In run order:
  1. download every storm's a-deck (all guidance forecasts) and b-deck (best track) for 2017-2024
  2. items: one storm, one forecast time and one lead time (24, 48, 72, 96, 120 h) at which NHC issued an official forecast
     (OFCL) and the storm was a tropical or subtropical cyclone at both the forecast and the verifying time (NHC's
     verification rule); the target is the best track's maximum wind at the verifying time
  3. systems: the early intensity models (statistical-dynamical SHIPS and LGEM; interpolated regional and global dynamical
     models) that forecast at least 80% of the items of the training and of the test seasons; a missing forecast is the mean
     of the systems that answered (items no system forecast are left out)
  4. the 2017-2022 seasons choose, the 2023-2024 seasons test (whole storms drawn in the bootstrap)
  5. besides the best single model: NHC's official forecast (OFCL), its intensity consensus (IVCN) and the corrected consensus
     of the paper (HCCA, weights fitted on past seasons) on the same items, overall and per lead time
Run: .venv/bin/python -I projects/Others/ENV-10_hurricane_intensity_and_track_from_many/run.py"""
import gzip
import json
import re
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.data import UA
from cfa.units import section

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
BASE = "https://ftp.nhc.noaa.gov/atcf/archive/"
YEARS, TEST_FROM = range(2017, 2025), 2023
LEADS = [24, 48, 72, 96, 120]
TC = {"TD", "TS", "HU", "SD", "SS"}                                   # tropical or subtropical cyclone
MODELS = ["DSHP", "LGEM", "HWFI", "HMNI", "CTCI", "AVNI", "EMXI", "EGRI", "CMCI", "NVGI", "COTI"]   # early (interpolated) intensity models
BENCH = ["OFCL", "IVCN", "HCCA"]


def files(y):
    x = urllib.request.urlopen(urllib.request.Request(f"{BASE}{y}/", headers=UA), timeout=60).read().decode()
    return sorted(set(re.findall(r'href="([ab](?:al|ep)\d{2}' + str(y) + r'\.dat\.gz)"', x)))


def parse(path, year):
    rows = []
    for line in gzip.open(path, "rt", errors="replace"):
        f = [t.strip() for t in line.split(",")]
        if len(f) < 11 or not f[5].lstrip("-").isdigit() or not f[8].isdigit():
            continue
        rows.append((f"{f[0]}{f[1]}{year}", f[2], f[4], int(f[5]), int(f[8]), f[10]))
    return pd.DataFrame(rows, columns=["storm", "init", "tech", "tau", "vmax", "ty"])


def decks():
    store = HERE.parents[2] / "data" / "ENV-10" / "decks.pkl"
    if store.exists():
        return pd.read_pickle(store)
    names = [(y, n) for y in YEARS for n in files(y)]
    with ThreadPoolExecutor(4) as ex:
        paths = list(ex.map(lambda yn: fetch(f"{BASE}{yn[0]}/{yn[1]}", "ENV-10", yn[1]), names))
    A = pd.concat([parse(p, y) for (y, n), p in zip(names, paths) if n.startswith("a")])
    A = A[A.tech.isin(MODELS + BENCH) & A.tau.isin(LEADS) & (A.vmax > 0)].drop_duplicates(["storm", "init", "tech", "tau"])
    B = pd.concat([parse(p, y) for (y, n), p in zip(names, paths) if n.startswith("b")])
    B = B[(B.tech == "BEST") & (B.tau == 0)].drop_duplicates(["storm", "init"])
    pd.to_pickle((A, B), store)
    return A, B


A, B = decks()
best = B.set_index(["storm", "init"])
wide = A.pivot_table(index=["storm", "init", "tau"], columns="tech", values="vmax")
idx = wide.index.to_frame(index=False)
t0 = pd.to_datetime(idx.init, format="%Y%m%d%H")
vt = (t0 + pd.to_timedelta(idx.tau, "h")).dt.strftime("%Y%m%d%H")
at0 = best.reindex(pd.MultiIndex.from_arrays([idx.storm, idx.init]))
atv = best.reindex(pd.MultiIndex.from_arrays([idx.storm, vt]))
ok = (wide["OFCL"].notna().to_numpy() & at0.ty.isin(TC).to_numpy() & atv.ty.isin(TC).to_numpy())
wide, idx, y = wide[ok], idx[ok].reset_index(drop=True), atv.vmax.to_numpy(float)[ok]
year = idx.storm.str[-4:].astype(int).to_numpy()
test = year >= TEST_FROM
share = lambda part: wide.loc[part, [m for m in MODELS if m in wide]].notna().mean()
keep = [m for m in MODELS if m in wide and share(~test)[m] >= 0.8 and share(test)[m] >= 0.8]
some = wide[keep].notna().any(axis=1).to_numpy()                  # at least one system answered
wide, idx, y, year, test = wide[some], idx[some].reset_index(drop=True), y[some], year[some], test[some]
X = wide[keep].apply(lambda c: c.fillna(wide[keep].mean(1)))
filled = 1 - wide[keep].notna().to_numpy().mean()
te = np.flatnonzero(test)
storm = idx.storm.to_numpy()
bench = {b: wide[b].to_numpy() for b in BENCH}
mae = lambda p, part: float(np.nanmean(np.abs(p[part] - y[part])))
print(f"{len(y):,} items ({(~test).sum():,} training, {test.sum():,} test), {len(np.unique(storm))} storms; systems {keep}; filled {filled:.1%}; "
      + ", ".join(f"{b} {mae(v, te):.2f}" for b, v in bench.items()))
R = run_project("ENV-10", f"Hurricane intensity 24-120 h ahead from {len(keep)} early guidance models", X.reset_index(drop=True), y, "regression", "mae",
                HERE, test_index=te, cluster=storm, extra=("rmse",),
                ready=f"The maximum-wind forecasts of {len(keep)} early guidance models (NHC's ATCF a-decks), 24 to 120 h ahead; a missing forecast "
                      f"({filled:.1%} of them) is the mean of the models that answered.",
                split_label=f"Time order: the 2017-{TEST_FROM - 1} seasons choose, the {TEST_FROM}-2024 seasons test (whole storms drawn in the bootstrap)",
                paper="Simon A. et al. (2018). A description of the real-time HFIP Corrected Consensus Approach (HCCA) for tropical cyclone track "
                      "and intensity guidance. Weather and Forecasting 33(1), 37-57",
                reproduced={f"{b}, test MAE (kt)": round(mae(v, te), 3) for b, v in bench.items()},
                notes=["Items are the forecast times with an official NHC forecast, at which the storm was a tropical or subtropical cyclone both "
                       "then and at the verifying time (NHC's verification rule); the target is the final best track's maximum wind.",
                       "Early models only (the interpolated versions available when the official forecast is written), as in NHC's consensus aids. "
                       "OFCL, IVCN and HCCA are benchmarks, not systems.",
                       "The paper reports HCCA against IVCN and other aids for 2015-2016; here they are compared on the 2023-2024 seasons. Track "
                       "forecasts (positions) are not fused."])
z, Rj = np.load(HERE / "arrays.npz"), json.loads((HERE / "results.json").read_text())
assert np.allclose(z["yB"], y[te])
Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "mae", Rj["names"], {b: v[te] for b, v in bench.items()}, storm[te])
# per lead time, on the items every benchmark covers (a homogeneous sample, as in NHC's verification)
from cfa.core import search
from cfa.units import UnitOutcome, UnitScales
S = search(z["SA"], z["SB"], z["yA"], z["yB"], "regression", "mae", Rj["names"], n=6, sc=UnitScales(z["SA"], z["SB"], z["yA"]),
           out=UnitOutcome("regression", "mae", z["yA"], z["yB"]))
tau = idx.tau.to_numpy()[te]
hom = np.all([~np.isnan(v[te]) for v in bench.values()], axis=0)
cols = {**{b: v[te] for b, v in bench.items()}, f"best single ({S['picks']['best_single']['group'][0]})": S["_preds"]["best_single"],
        f"CFA ({S['picks']['cfa']['type']} of {'+'.join(S['picks']['cfa']['group'])})": S["_preds"]["cfa"]}
L = ["", "### Mean absolute error (kt) by lead time, own units, on the test items every benchmark covers", "",
     "| Lead (h) | Items | " + " | ".join(cols) + " |", "|---" * (len(cols) + 2) + "|"]
per = {}
for h in LEADS:
    m = hom & (tau == h)
    per[h] = {k: float(np.mean(np.abs(v[m] - z["yB"][m]))) for k, v in cols.items()}
    L.append(f"| {h} | {m.sum():,} | " + " | ".join(f"{per[h][k]:.2f}" for k in cols) + " |")
(HERE / "units.json").write_text(json.dumps({**U, "per_lead": per}, indent=1))
with open(HERE / "RESULTS.md", "a") as f:
    f.write("\n".join(Lu + L) + "\n")
print("\n".join(Lu[5:] + L[3:]))

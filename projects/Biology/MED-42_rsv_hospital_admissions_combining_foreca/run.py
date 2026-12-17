"""MED-42: weekly laboratory-confirmed RSV hospital admissions per US jurisdiction, 0 to 3 weeks after the forecast date,
from the median forecasts of the teams of the US RSV Forecast Hub (Johns Hopkins and the CDC), seasons 2023-24 and 2024-25.

The third epidemic hub after COVID-19 (MED-40) and influenza (MED-41), and the only one where a human forecasting platform
(Metaculus) submits beside mechanistic and statistical models. In run order:
  1. download every team's weekly file (hubverse parquet) and the observed admissions (RSV-NET)
  2. items: one forecast date, one jurisdiction (the RSV-NET states; not the national total) and one horizon; a team's score
     is its median forecast
  3. systems: the teams (not the hub's own ensemble and baseline) that forecast at least 60% of a season's jurisdiction-weeks;
     only the weeks every kept team forecast are kept, so every system scores every item
  4. two sub-runs, because the teams came and went:
     - both_seasons: the teams that forecast both seasons; 2023-24 chooses, 2024-25 tests
     - season_2024_25: every team with at least 80% of that season's jurisdiction-weeks; the first 60% of the forecast dates
       choose, the last 40% test
     whole forecast dates are drawn in the bootstrap
  5. besides the best single team, the hub's own ensemble (hub-ensemble, the median of the teams' quantiles) is the benchmark
Run: .venv/bin/python -I projects/Biology/MED-42_rsv_hospital_admissions_combining_foreca/run.py"""
import json
import urllib.request
import warnings
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.core import search
from cfa.data import UA
from cfa.run import compare, index
from cfa.units import section

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
API = "https://api.github.com/repos/HopkinsIDD/rsv-forecast-hub/contents/"
RAW = "https://raw.githubusercontent.com/HopkinsIDD/rsv-forecast-hub/main/"
DATA = HERE.parents[2] / "data" / "MED-42"


def api(path):
    with urllib.request.urlopen(urllib.request.Request(API + path, headers=UA), timeout=60) as r:
        return json.load(r)


def medians():
    """Every team's median forecast: team, origin date, location, horizon, value (kept in one file after the first run)."""
    store = DATA / "medians.pkl"
    if store.exists():
        return pd.read_pickle(store)
    files = [(t["name"], f["name"]) for t in api("model-output") if t["type"] == "dir" for f in api("model-output/" + t["name"])
             if f["name"].endswith(".parquet")]

    def one(tf):
        team, name = tf
        d = pd.read_parquet(fetch(f"{RAW}model-output/{team}/{name}", "MED-42", f"{team}__{name}"))
        if "origin_date" not in d.columns:                                 # a few teams name it reference_date
            d = d.rename(columns={"reference_date": "origin_date"})
        d = d[(d.output_type == "quantile") & (pd.to_numeric(d.output_type_id, errors="coerce").round(3) == 0.5)
              & (d.target == "inc hosp") & (d.age_group == "0-130") & d.horizon.isin([0, 1, 2, 3])]
        return d.assign(team=team, retro="RETRO" in name)[["team", "retro", "origin_date", "location", "horizon", "value"]]
    with ThreadPoolExecutor(8) as ex:
        D = pd.concat(list(ex.map(one, files)), ignore_index=True)
    D["origin_date"] = pd.to_datetime(D.origin_date)
    D.to_pickle(store)
    return D


D = medians()
t = pd.read_csv(fetch(RAW + "target-data/2026-06-05_rsvnet_hospitalization.csv", "MED-42"), dtype={"location": str})
t = t[(t.target == "inc hosp") & (t.age_group == "0-130")]
truth = t.assign(date=pd.to_datetime(t.date)).groupby(["date", "location"]).value.mean()
D = D[D.location != "US"]
D["season"] = D.origin_date.dt.year - (D.origin_date.dt.month < 8)
wide = D.pivot_table(index=["origin_date", "location", "horizon"], columns="team", values="value")
idx = wide.index.to_frame(index=False)
# the target week: the hub's own ensemble files and its baseline's back-cast both put horizon 0 at the week ending
# the Saturday before origin_date (see the note below), so the truth date is origin_date + 7*horizon - 1
target_date = idx.origin_date + pd.to_timedelta(7 * idx.horizon - 1, "D")
y = truth.reindex(pd.MultiIndex.from_arrays([target_date, idx.location])).to_numpy(float)
ok = ~np.isnan(y)
wide, idx, y = wide[ok], idx[ok].reset_index(drop=True), y[ok]
season = (idx.origin_date.dt.year - (idx.origin_date.dt.month < 8)).to_numpy()
date = idx.origin_date.dt.strftime("%Y-%m-%d").to_numpy()
dates_2425 = np.unique(date[season == 2024])
cut = dates_2425[int(0.6 * len(dates_2425))]
print(f"{len(y):,} items, {len(np.unique(date))} forecast dates, {idx.location.nunique()} jurisdictions, "
      f"seasons {sorted(set(season))}; teams {list(wide.columns)}")

for sub, test, note in (
    ("both_seasons", season == 2024,
     "The 2023-24 season chooses and the 2024-25 season tests, so CFA's choice is made on a different season. Two of the "
     "three teams filed their 2023-24 forecasts retrospectively (files marked RETRO), which can only help the choosing part."),
    ("season_2024_25", (season == 2024) & (date >= cut),
     f"One season only, split by forecast date: the dates up to {cut} choose and the later ones test. Three more teams "
     "joined in 2024-25, so this run fuses five systems, but the choosing and testing parts are the rise and the fall of "
     "the same season, and only the weeks every team forecast are kept.")):
    out = HERE / sub
    part = np.ones(len(y), bool) if sub == "both_seasons" else (season == 2024)
    teams = [c for c in wide.columns if not c.startswith("hub-")]
    seasons = [2023, 2024] if sub == "both_seasons" else [2024]
    keep = [c for c in teams if all(wide[(season == k) & part][c].notna().mean() >= 0.6 for k in seasons)]
    rows = part & wide[keep].notna().all(axis=1).to_numpy()            # only the weeks every kept team forecast
    X, Y, T, dd = wide.loc[rows, keep].reset_index(drop=True), y[rows], test[rows], date[rows]
    ens, base = wide["hub-ensemble"].to_numpy()[rows], wide["hub-baseline"].to_numpy()[rows]
    te = np.flatnonzero(T)
    mae = lambda p: float(np.nanmean(np.abs(p[te] - Y[te])))
    print(f"\n== {sub}: {len(Y):,} items ({(~T).sum():,} training, {T.sum():,} test), {len(keep)} teams: {keep}; "
          f"test MAE: ensemble {mae(ens):.2f} (on {int(np.isfinite(ens[te]).sum())} items), baseline {mae(base):.2f}")
    run_project("MED-42", f"Weekly RSV hospital admissions per jurisdiction, {len(keep)} forecast hub teams"
                + (" (both seasons)" if sub == "both_seasons" else " (2024-25 season)"),
                X, Y, "regression", "mae", out, test_index=te, cluster=dd, extra=("rmse",),
                ready=f"The median forecasts of {len(keep)} teams of the US RSV Forecast Hub, 0 to 3 weeks ahead, on the "
                      "jurisdiction-weeks every one of them forecast.",
                split_label=("Time order: the 2023-24 season chooses, the 2024-25 season tests" if sub == "both_seasons" else
                             f"Time order inside the 2024-25 season: forecast dates up to {cut} choose, the later ones test")
                            + " (whole forecast dates drawn in the bootstrap)",
                paper="US RSV Forecast Hub (Johns Hopkins University and the CDC), https://hopkinsidd.github.io/rsv-forecast-hub_website/ "
                      "- no team-level evaluation is published yet, so the hub's own ensemble is the benchmark, as in MED-40",
                reproduced={"hub-ensemble (the hub's median of all teams), test MAE of its median": round(mae(ens), 3),
                            "hub-baseline (flat), test MAE of its median": round(mae(base), 3)},
                notes=[note,
                       "Which week a horizon means had to be settled from the files: the hub's submission page says horizon 0 is the "
                       "week starting on origin_date (a Sunday), but the 86,480 rows of the hub's own ensemble files carry "
                       "target_end_date = origin_date + 7 x horizon - 1, and the hub's baseline reproduces the week ending the Saturday "
                       "before origin_date almost exactly (MAE 11.5 at horizon -1, against 27.3 a week later). The second reading is used.",
                       "RSV-NET covers a dozen states, so there are far fewer jurisdictions than in MED-40 and MED-41, and the "
                       "sites differ in size, so the larger ones weigh most in the mean absolute error.",
                       "Only the median forecast is fused (absolute error of the median); the hub scores teams by the weighted "
                       "interval score over every quantile.",
                       "The hub's ensemble and its baseline did not forecast every one of these items, so the two numbers above are "
                       "each the mean over that model's own items; the comparison with the ensemble further down uses only the items "
                       "the ensemble forecast, paired with CFA on the same items."])
    z, R = np.load(out / "arrays.npz"), json.loads((out / "results.json").read_text())
    S = search(z["SA"], z["SB"], z["yA"], z["yB"], "regression", "mae", R["names"], n=6)
    okE = ~np.isnan(ens[te])
    preds = {"best_single": ens[te][okE], "cfa": S["_preds"]["cfa"][okE]}
    B = compare(Y[te][okE], preds, "mae", 2, -1.0, cluster=dd[te][okE])["cfa"]
    v = {k: float(np.mean(np.abs(p - Y[te][okE]))) for k, p in preds.items()}
    L = ["", "## Against the hub's ensemble", "",
         f"hub-ensemble (the median of every team's quantiles, built by the hub each week) on the {okE.sum():,} test items it forecast:", "",
         "| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |", "|---|---|---|---|",
         f"| hub-ensemble | {v['best_single']:.3f} | - | - |",
         f"| CFA's choice ({S['picks']['cfa']['type']} of {'+'.join(S['picks']['cfa']['group'])}) | {v['cfa']:.3f} | {v['best_single'] - v['cfa']:+.3f} "
         f"[{B['diff_vs_best_single'][0]:+.3f}, {B['diff_vs_best_single'][1]:+.3f}] | {B['verdict'].replace('the best single model', 'the ensemble')} |"]
    (out / "ensemble.json").write_text(json.dumps({"ensemble_mae": v["best_single"], "cfa_mae": v["cfa"], **B}, indent=1))
    assert np.allclose(z["yB"], Y[te])
    Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "mae", R["names"], {"hub-ensemble": ens[te]}, dd[te])
    (out / "units.json").write_text(json.dumps(U, indent=1))
    with open(out / "RESULTS.md", "a") as f:
        f.write("\n".join(L + Lu) + "\n")
    print("\n".join(L[5:] + Lu[5:]))
index(HERE, "MED-42: weekly RSV hospital admissions from the US RSV Forecast Hub's teams")

"""MED-41: weekly confirmed influenza hospital admissions per US jurisdiction, 0 to 3 weeks after the forecast date, from the
median forecasts of the teams in the CDC FluSight hub, seasons 2023-24 to 2025-26.

In run order:
  1. download the forecasts (one file per team and week, from the hub's public copy) and the observed admissions
  2. items: one forecast date, one jurisdiction (states, DC, Puerto Rico; not the national total) and one horizon; a team's
     score is its median forecast
  3. systems: the teams (not the hub's own ensembles and baselines) that forecast at least 90% of the jurisdiction-weeks of
     the training seasons and of the test season; a missing forecast is the mean of the teams that answered
  4. the 2023-24 and 2024-25 seasons choose, the 2025-26 season tests (whole forecast dates drawn in the bootstrap)
  5. besides the best single team, the hub's own ensemble (FluSight-ensemble: the median of the teams' quantiles) is the
     benchmark, and CFA is also compared with it
Run: .venv/bin/python -I projects/Biology/MED-41_influenza_hospital_admissions_combining/run.py"""
import json
import re
import urllib.parse
import urllib.request
import warnings
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.core import search
from cfa.data import UA
from cfa.run import compare
from cfa.units import section

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
BUCKET = "https://cdcepi-flusight-forecast-hub.s3.amazonaws.com/"
DATA = HERE.parents[2] / "data" / "MED-41"


def keys():
    out, tok = [], None
    while True:
        url = BUCKET + "?list-type=2&prefix=model-output/" + (f"&continuation-token={urllib.parse.quote(tok)}" if tok else "")
        x = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read().decode()
        out += [k for k in re.findall(r"<Key>([^<]+)</Key>", x) if k.endswith(".parquet")]
        m = re.search(r"<NextContinuationToken>([^<]+)</NextContinuationToken>", x)
        if not m:
            return out
        tok = m.group(1)


def medians():
    """Every team's median forecast: reference date, location, horizon, value (kept in one file after the first run)."""
    store = DATA / "medians.pkl"
    if store.exists():
        return pd.read_pickle(store)
    ks = keys()
    n = Counter(k.split("/")[1] for k in ks)
    ks = [k for k in ks if k.split("/")[2][:10] < "2026-08-01"                        # seasons 2023-24 to 2025-26
          and (n[k.split("/")[1]] >= 0.8 * max(n.values()) or k.split("/")[1] in ("FluSight-ensemble", "FluSight-baseline"))]

    def one(k):
        team, name = k.split("/")[1:]
        d = pd.read_parquet(fetch(BUCKET + k, "MED-41", f"{team}__{name}"))
        d = d[(d.output_type == "quantile") & (pd.to_numeric(d.output_type_id, errors="coerce") == 0.5) & (d.target == "wk inc flu hosp")
              & d.horizon.isin([0, 1, 2, 3])]
        return d.assign(team=team)[["team", "reference_date", "location", "horizon", "value"]]
    with ThreadPoolExecutor(8) as ex:                             # only teams that forecast most weeks (and the hub's two references)
        rows = list(ex.map(one, ks))
    D = pd.concat(rows, ignore_index=True)
    D["reference_date"] = pd.to_datetime(D.reference_date)
    D.to_pickle(store)
    return D


D = medians()
truth = pd.read_csv(fetch(BUCKET + "target-data/target-hospital-admissions.csv", "MED-41"), dtype={"location": str})
truth = truth.assign(date=pd.to_datetime(truth.date)).set_index(["date", "location"]).value
D = D[D.location != "US"]
D["season"] = D.reference_date.dt.year - (D.reference_date.dt.month < 8)
D = D[D.season.isin([2023, 2024, 2025])]
wide = D.pivot_table(index=["reference_date", "location", "horizon"], columns="team", values="value")
idx = wide.index.to_frame(index=False)
y = truth.reindex(pd.MultiIndex.from_arrays([idx.reference_date + pd.to_timedelta(7 * idx.horizon, "D"), idx.location])).to_numpy(float)
ok = ~np.isnan(y)
wide, idx, y = wide[ok], idx[ok].reset_index(drop=True), y[ok]
test = (idx.reference_date.dt.year - (idx.reference_date.dt.month < 8) == 2025).to_numpy()
teams = [t for t in wide.columns if not t.startswith("FluSight-")]
share = lambda part: wide.loc[part, teams].notna().mean()
keep = [t for t in teams if share(~test)[t] >= 0.9 and share(test)[t] >= 0.9]
mean_all = wide[teams].mean(1)
X = wide[keep].apply(lambda c: c.fillna(mean_all))
filled = 1 - wide[keep].notna().to_numpy().mean()
ens, base = wide["FluSight-ensemble"].to_numpy(), wide["FluSight-baseline"].to_numpy()
te, tr = np.flatnonzero(test), np.flatnonzero(~test)
date = idx.reference_date.dt.strftime("%Y-%m-%d").to_numpy()
mae = lambda p: float(np.nanmean(np.abs(p[te] - y[te])))
print(f"{len(y):,} items ({len(tr):,} training, {len(te):,} test), {len(keep)} teams: {keep}; filled {filled:.1%}; "
      f"test MAE: ensemble {mae(ens):.2f}, baseline {mae(base):.2f}")
run_project("MED-41", f"Weekly influenza hospital admissions per jurisdiction, {len(keep)} FluSight teams", X.reset_index(drop=True), y, "regression", "mae",
            HERE, test_index=te, cluster=date, extra=("rmse",),
            ready=f"The median forecasts of {len(keep)} FluSight teams, 0 to 3 weeks ahead; a missing forecast ({filled:.1%} of them) is the mean of the teams that answered.",
            split_label="Time order: the 2023-24 and 2024-25 seasons choose, the 2025-26 season tests (whole forecast dates drawn in the bootstrap)",
            paper="Mathis S.M. et al. (2024). Evaluation of FluSight influenza forecasting in the 2021-22 and 2022-23 seasons with a new target "
                  "laboratory-confirmed influenza hospitalizations. Nature Communications 15, 6289",
            reproduced={"FluSight-ensemble (the hub's median of all teams), test MAE of its median": round(mae(ens), 3),
                        "FluSight-baseline (flat), test MAE of its median": round(mae(base), 3)},
            notes=["The paper evaluated the 2021-22 and 2022-23 seasons, with the weighted interval score of every quantile; these are the hub's "
                   "later seasons, and only the median forecast (absolute error of the median, the paper's point measure) is fused.",
                   "Jurisdiction sizes differ a hundredfold, so large states weigh most in the mean absolute error, as in the paper's scores."])
z, R = np.load(HERE / "arrays.npz"), json.loads((HERE / "results.json").read_text())
S = search(z["SA"], z["SB"], z["yA"], z["yB"], "regression", "mae", R["names"], n=6)
okE = ~np.isnan(ens[te])
preds = {"best_single": ens[te][okE], "cfa": S["_preds"]["cfa"][okE]}
B = compare(y[te][okE], preds, "mae", 2, -1.0, cluster=date[te][okE])["cfa"]
v = {k: float(np.mean(np.abs(p - y[te][okE]))) for k, p in preds.items()}
L = ["", "## Against the hub's ensemble", "",
     f"FluSight-ensemble (the median of every team's quantiles, built by the hub each week) on the {okE.sum():,} test items it forecast:", "",
     "| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |", "|---|---|---|---|",
     f"| FluSight-ensemble | {v['best_single']:.3f} | - | - |",
     f"| CFA's choice ({S['picks']['cfa']['type']} of {'+'.join(S['picks']['cfa']['group'])}) | {v['cfa']:.3f} | {v['best_single'] - v['cfa']:+.3f} "
     f"[{B['diff_vs_best_single'][0]:+.3f}, {B['diff_vs_best_single'][1]:+.3f}] | {B['verdict'].replace('the best single model', 'the ensemble')} |"]
(HERE / "ensemble.json").write_text(json.dumps({"ensemble_mae": v["best_single"], "cfa_mae": v["cfa"], **B}, indent=1))
assert np.allclose(z["yB"], y[te])
Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "mae", R["names"], {"FluSight-ensemble": ens[te]}, date[te])
(HERE / "units.json").write_text(json.dumps(U, indent=1))
with open(HERE / "RESULTS.md", "a") as f:
    f.write("\n".join(L + Lu) + "\n")
print("\n".join(L[5:] + Lu[5:]))

"""FCS-01: the next 6 to 48 values of each of the 100,000 series of the M4 competition, from the point forecasts of its 61
methods (49 valid submissions, 10 benchmarks, 2 standards for comparison).

In run order:
  1. download the series (training and test parts) and every method's point forecasts (one RAR archive each, read with bsdtar)
  2. items: one series and one forecast step; the target is the series' test value
  3. the measure is the competition's: OWA = half of (sMAPE over Naive 2's sMAPE) plus half of (MASE over Naive 2's MASE), each
     averaged over all series; computed per series with Naive 2's totals as constants, so its mean over all series is the
     official OWA (cfa/grouped.py, q_owa); a method no better than Naive 2 on the training series is left out
  4. groups: the series; scales, ranks and rank-score functions inside each series; fused forecasts in the methods' own units
     (score combinations: weighted means of the forecasts; rank combinations: the fused rank read off the series' pooled
     forecasts of those methods) (cfa/units.py)
  5. 80% of the series choose, 20% test; and every series scored by choices made on the other series (five folds), so the
     OWA over all 100,000 series sits beside the official ranking (the winner, Smyl: 0.821)
Run: .venv/bin/python -I projects/Others/FCS-01_combining_the_m4_competition_s_forecasti/run.py"""
import io
import json
import subprocess
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa.grouped import crossfit, run_grouped
from cfa.units import UnitGroups

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data" / "FCS-01"
SEAS = {"Yearly": 1, "Quarterly": 4, "Monthly": 12, "Weekly": 1, "Daily": 1, "Hourly": 24}


def series():
    """Each series' test values and its MASE scale (mean absolute seasonal difference of the training part)."""
    rows = []
    for f, m in SEAS.items():
        tr = pd.read_csv(DATA / "dataset" / f"{f}-train.csv", index_col=0)
        te = pd.read_csv(DATA / "dataset" / f"{f}-test.csv", index_col=0)
        for sid in te.index:
            x, y = tr.loc[sid].dropna().to_numpy(float), te.loc[sid].dropna().to_numpy(float)
            rows.append((sid, f, np.abs(x[m:] - x[:-m]).mean(), y))
    return rows


def load():
    store = DATA / "forecasts.npz"
    if store.exists():
        z = np.load(store, allow_pickle=False)
        return {k: z[k] for k in z.files}
    S = series()
    sid = np.concatenate([[s] * len(y) for s, _, _, y in S])
    step = np.concatenate([np.arange(len(y)) for *_, y in S])
    y = np.concatenate([y for *_, y in S])
    scale = np.concatenate([[c] * len(v) for _, _, c, v in S])
    freq = np.concatenate([[f] * len(v) for _, f, _, v in S])
    rars = sorted((DATA / "rar").glob("submission-*.rar"))
    names, cols = [], []
    for r in rars:
        csv = subprocess.run(["bsdtar", "-xOf", str(r)], capture_output=True, check=True).stdout
        d = pd.read_csv(io.BytesIO(csv), index_col=0)
        d.index = d.index.astype(str).str.strip()
        F = d.reindex(pd.unique(sid)).to_numpy(float)[:, :48]              # one row per series, columns F1..F48
        F = np.pad(F, ((0, 0), (0, 48 - F.shape[1])), constant_values=np.nan)
        row = pd.Series(np.arange(len(F)), index=pd.unique(sid)).loc[sid].to_numpy()
        cols.append(F[row, step].astype(np.float32))
        names.append(r.stem.removeprefix("submission-"))
    out = {"sid": sid, "step": step, "y": y, "scale": scale, "freq": freq, "F": np.column_stack(cols), "names": np.array(names)}
    np.savez(store, **out)
    return out


z = load()
y, F, names, sid, scale = z["y"], z["F"].astype(float), [str(n) for n in z["names"]], z["sid"], z["scale"]
info = pd.read_excel(DATA / "dataset" / "Evaluation and Ranks.xlsx", sheet_name="Point Forecasts-Summary", header=1)
who = {str(r["User ID"]): str(r["Team Members"]).split(",")[0] for _, r in info.iterrows()}
label = [f"{n} {who.get(n.lstrip('0'), '')}".strip() if n[0].isdigit() else n for n in names]
official = {str(r["User ID"]): float(r.iloc[18 + 6]) for _, r in info.iterrows() if str(r["User ID"]) not in ("nan",)}
missing = np.isnan(F)
print(f"{len(np.unique(sid)):,} series, {len(y):,} items, {len(names)} methods; missing forecasts: {missing.mean():.4%} "
      f"(in {(missing.any(0)).sum()} methods)")
fill = np.where(missing, np.nanmean(F, 1, keepdims=True), F)
start_of = lambda g: np.r_[0, np.flatnonzero(g[1:] != g[:-1]) + 1, len(g)]
# Naive 2's totals (the OWA's constants), over all series, from its own forecasts
n2 = names.index("Naive2")
st = start_of(sid)                                                    # items are already grouped by series


def totals(f):
    """Mean sMAPE (%) and mean MASE over all series, as in the competition."""
    a = np.abs(f - y)
    d = np.abs(f) + np.abs(y)
    sm = np.add.reduceat(np.where(d > 0, 2 * a / d, 0.0), st[:-1]) / np.diff(st) * 100
    ms = np.add.reduceat(a / scale, st[:-1]) / np.diff(st)
    return sm.mean(), ms.mean()


c1, c2 = totals(F[:, n2])
own = {}
for j, n in enumerate(names):
    s1, s2 = totals(fill[:, j])
    own[n] = 0.5 * (s1 / c1 + s2 / c2)
print(f"Naive 2: sMAPE {c1:.3f}, MASE {c2:.4f} (official 13.564, 1.9121); OWA here vs official: "
      + ", ".join(f"{label[j]} {own[n]:.4f}/{official.get(n.lstrip('0'), float('nan')):.4f}" for j, n in enumerate(names) if n.lstrip("0") in ("118", "245", "237", "72", "69")))
k = scale * c2
G = UnitGroups(fill / k[:, None], y / k, sid, "q_owa", ideal={s: 100 / c1 for s in np.unique(sid)}, base=fill[:, n2] / k)
X = pd.DataFrame(fill / k[:, None], columns=label)
cf, picks = crossfit(G, label)
best_off = min((v, n) for n, v in official.items() if n[0].isdigit())
rep = {f"{label[j]}: OWA over all series (official {official.get(n.lstrip('0'), float('nan')):.4f})": round(own[n], 4)
       for j, n in sorted(enumerate(names), key=lambda jn: own[jn[1]])[:6]}
rep |= {"best single method, chosen on other series (five folds), OWA over all series": round(float(cf["best_single"].mean()), 4),
        "CFA's choice, chosen on other series (five folds), OWA over all series": round(float(cf["cfa"].mean()), 4)}
run_grouped("FCS-01", f"The M4 competition's 100,000 series from {len(names)} methods' point forecasts", X, y / k, sid, "q_owa", HERE,
            ready=f"The point forecasts of the M4 competition's {len(names)} methods (submissions, benchmarks and standards); a missing forecast "
                  f"({missing.mean():.3%} of them) is the mean of the methods that gave one.",
            unit="series", G=G,
            paper="Makridakis S., Spiliotis E., Assimakopoulos V. (2020). The M4 Competition: 100,000 time series and 61 forecasting methods. "
                  "International Journal of Forecasting 36(1), 54-74",
            published={f"{n} (official OWA)": v for v, n in sorted((v, n) for n, v in official.items())[:5]},
            reproduced=rep,
            notes=["OWA per series uses Naive 2's sMAPE and MASE over all 100,000 series as constants, so the mean over all series is the "
                   "official OWA; on a part of the series it is that part's OWA up to Naive 2's own value there.",
                   f"Five folds of the series, choices: {'; '.join(p['cfa'] for p in picks)}."])
(HERE / "crossfit.json").write_text(json.dumps({"picks": picks, "owa": {p: float(v.mean()) for p, v in cf.items()},
                                                "official_best": {"id": best_off[1], "owa": best_off[0]}}, indent=1))
print(f"crossfit OWA over all series: best single {cf['best_single'].mean():.4f}, CFA {cf['cfa'].mean():.4f}; official winner {best_off}")

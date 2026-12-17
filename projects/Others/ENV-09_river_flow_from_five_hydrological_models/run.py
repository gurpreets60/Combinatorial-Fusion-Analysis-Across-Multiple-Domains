"""ENV-09: daily river flow of US catchments (CAMELS), from ten runs of five hydrological models (SAC-SMA, VIC, mHM, HBV, FUSE),
each calibrated by its own group on 1999-2008 and run over the validation period 1 Oct 1989 - 30 Sep 1999.

In run order:
  1. download the benchmark simulations (one netCDF file per basin, observed flow included) from HydroShare
  2. basins: the 448 modelled by all ten runs (the paper: 447 modelled by all benchmarks and its LSTM)
  3. groups: one basin in one half of the validation period (1989-1994, 1994-1999); the measure is the Nash-Sutcliffe
     efficiency (NSE) inside each group, averaged over the basins; scales, ranks and rank-score functions inside each group;
     fused flows in the models' own units (score combinations: weighted means of the simulated flows; rank combinations: the
     fused rank read off the basin's pooled simulations of those models) (cfa/units.py, cfa/grouped.py)
  4. the first half chooses, the second half tests (whole basins drawn in the bootstrap)
  5. both ways round (choose on either half, test on the other), every day of every basin is scored by a choice made on other
     years: NSE over the whole validation period, mean and median over the basins, beside the paper's Table 3
Run: .venv/bin/python -I projects/Others/ENV-09_river_flow_from_five_hydrological_models/run.py"""
import json
import tarfile
import warnings
from pathlib import Path

import h5py
import numpy as np
import pandas as pd

from cfa import fetch
from cfa.grouped import by_group, run_grouped, search_groups
from cfa.units import UnitGroups

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data" / "ENV-09"
URL = "https://www.hydroshare.org/resource/474ecc37e7db45baa425cdb4fc1b61e1/data/contents/netcdf.tar.xz"
RUNS = {"SAC_SMA": "SAC-SMA", "VIC_basin": "VIC (basin)", "VIC_conus": "VIC (CONUS)", "mHm_basin": "mHM (basin)", "mHm_conus": "mHM (CONUS)",
        "HBV_lb": "HBV (lower)", "HBV_ub": "HBV (upper)", "q_sim_fuse_900": "FUSE (900)", "q_sim_fuse_902": "FUSE (902)", "q_sim_fuse_904": "FUSE (904)"}
TABLE3 = {"SAC-SMA": (0.564, 0.603), "VIC (basin)": (0.518, 0.551), "VIC (CONUS)": (0.167, 0.307), "mHM (basin)": (0.627, 0.666),
          "mHM (CONUS)": (0.442, 0.527), "HBV (lower)": (0.237, 0.416), "HBV (upper)": (0.631, 0.676), "FUSE (900)": (0.587, 0.639),
          "FUSE (902)": (0.611, 0.650), "FUSE (904)": (0.582, 0.622), "EA-LSTM ensemble": (0.705, 0.742), "LSTM ensemble": (0.718, 0.758)}


def load():
    store = DATA / "flows.pkl"
    if store.exists():
        return pd.read_pickle(store)
    x = DATA / "x"
    if not (x / "netcdf").exists():
        x.mkdir(parents=True, exist_ok=True)
        with tarfile.open(fetch(URL, "ENV-09")) as t:
            t.extractall(x, filter="data")
    rows = []
    for p in sorted((x / "netcdf").glob("*_benchmark_models.nc")):
        with h5py.File(p, "r") as f:
            if all(k in f for k in RUNS):
                d = pd.DataFrame({RUNS[k]: f[k][:].astype(float) for k in RUNS})
                rows.append(d.assign(basin=p.name[:8], day=f["index"][:], obs=f["QObs"][:].astype(float)))
    D = pd.concat(rows, ignore_index=True)
    D.to_pickle(store)
    return D


D = load()
names = list(RUNS.values())
half = np.where(D.day < 1826, "a", "b")                                 # 1 Oct 1989 - 30 Sep 1994 | 1 Oct 1994 - 30 Sep 1999
g = (D.basin + "_" + half).to_numpy()
G = UnitGroups(D[names].to_numpy(float), D.obs.to_numpy(float), g)
basins = sorted(D.basin.unique())
nse_full = lambda z: by_group(np.asarray(z, float), D.obs.to_numpy(float)[np.argsort(D.basin.to_numpy(), kind="stable")],
                              np.r_[0, np.cumsum(D.groupby("basin").size().to_numpy())], 5, np.zeros(len(basins)))
order_b = np.argsort(D.basin.to_numpy(), kind="stable")
full = {n: nse_full(D[n].to_numpy()[order_b]) for n in names}
print(f"{len(basins)} basins, {len(D):,} basin-days; full-period NSE mean/median: " + ", ".join(f"{n} {v.mean():.3f}/{np.median(v):.3f}" for n, v in full.items()))
late = [i for i in G.ids if i.endswith("_b")]
R = run_grouped("ENV-09", "Daily river flow of 448 CAMELS basins from ten hydrological model runs", D[names], D.obs.to_numpy(float), g, "q_nse", HERE,
                ready="Simulated daily flows of ten benchmark model runs (five models; VIC and mHM also calibrated CONUS-wide; HBV as the mean of "
                      "1,000 uncalibrated and of 100 calibrated runs; FUSE in three structures), all calibrated on 1999-2008 by their own groups.",
                unit="basin-halves", test_groups=late, G=G,
                split_label="Time order: each basin's 1989-1994 half chooses, its 1994-1999 half tests (whole basins drawn in the bootstrap)",
                paper="Kratzert F. et al. (2019). Towards learning universal, regional, and local hydrological behaviors via machine learning applied "
                      "to large-sample datasets. Hydrology and Earth System Sciences 23, 5089-5110",
                reproduced={f"{n}, NSE over 1989-1999, mean / median over the {len(basins)} basins": f"{v.mean():.3f} / {np.median(v):.3f}"
                            for n, v in full.items()},
                published={f"{n} (Table 3, 447 basins), NSE mean / median": f"{a:.3f} / {b:.3f}" for n, (a, b) in TABLE3.items()},
                notes=["The measure is each basin's NSE on the test half, averaged over basins; scales, ranks and the cognitive diversity are "
                       "taken inside each basin-half, and the fused flow stays in the models' units (`cfa/units.py`).",
                       "The no-skill level is NSE 0 (the basin's own mean flow)."])

# both ways round: every basin-day scored by a choice made on the other half; whole-period NSE beside the paper's Table 3
z = {}
for tr_half, te_half in (("a", "b"), ("b", "a")):
    gtr = np.flatnonzero(np.char.endswith(G.ids.astype(str), "_" + tr_half))
    gte = np.flatnonzero(np.char.endswith(G.ids.astype(str), "_" + te_half))
    S = search_groups(G, gtr, gte, names, 6)
    sc = G.scales_cls(G, gtr)
    perf = np.array([S["performance"][n] for n in names])
    ds = np.array([S["diversity_strength"].get(n, np.nan) for n in names])
    for p in ("best_single", "cfa"):
        cols = [names.index(n) for n in S["picks"][p]["group"]]
        f = sc.fused(cols, S["picks"][p]["type"], "A", ds, perf)    # every item, in G's order
        z.setdefault(p, np.empty(len(f)))
        rows = np.concatenate([np.arange(G.start[i], G.start[i + 1]) for i in gte])
        z[p][rows] = f[rows]
        z.setdefault(p + "_picks", []).append(f"{S['picks'][p]['type']} of {'+'.join(S['picks'][p]['group'])} (chosen on {'1989-1994' if tr_half == 'a' else '1994-1999'})")
back = np.empty(len(D), int)
back[G.order] = np.arange(len(D))                                        # item -> its place in G's order
cf = {p: nse_full(z[p][back][order_b]) for p in ("best_single", "cfa")}
diff = cf["cfa"] - cf["best_single"]
rng = np.random.default_rng(0)
boot = np.array([diff[rng.integers(0, len(diff), len(diff))].mean() for _ in range(1000)])
lo, hi = np.percentile(boot, [2.5, 97.5])
L = ["", "## Whole validation period, every day scored by a choice made on the other half", "",
     f"| NSE over 1 Oct 1989 - 30 Sep 1999 ({len(basins)} basins) | Mean | Median | Basins with NSE <= 0 |", "|---|---|---|---|"]
for n, (a, b) in TABLE3.items():
    L.append(f"| {n} (paper's Table 3, 447 basins) | {a:.3f} | {b:.3f} | - |")
for n, v in full.items():
    L.append(f"| {n} (here) | {v.mean():.3f} | {np.median(v):.3f} | {(v <= 0).sum()} |")
for p, t in (("best_single", "Best single run, chosen on the other half"), ("cfa", "CFA's choice, chosen on the other half")):
    L.append(f"| {t}: {'; '.join(z[p + '_picks'])} | {cf[p].mean():.3f} | {np.median(cf[p]):.3f} | {(cf[p] <= 0).sum()} |")
L += ["", f"CFA's choice minus the best single run, mean NSE over the basins: {diff.mean():+.4f} (95% CI over basins [{lo:+.4f}, {hi:+.4f}]); "
      f"CFA ahead in {(diff > 0).sum()} of {len(diff)} basins."]
(HERE / "whole_period.json").write_text(json.dumps({"picks": {p: z[p + "_picks"] for p in ("best_single", "cfa")},
                                                    "mean": {p: float(v.mean()) for p, v in cf.items()}, "median": {p: float(np.median(v)) for p, v in cf.items()},
                                                    "diff_mean": float(diff.mean()), "ci": [float(lo), float(hi)], "ahead": int((diff > 0).sum()),
                                                    "models": {n: [float(v.mean()), float(np.median(v))] for n, v in full.items()}}, indent=1))
with open(HERE / "RESULTS.md", "a") as f:
    f.write("\n".join(L) + "\n")
print("\n".join(L[3:]))

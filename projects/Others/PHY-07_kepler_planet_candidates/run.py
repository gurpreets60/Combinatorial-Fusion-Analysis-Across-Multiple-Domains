"""PHY-07: Kepler planet candidates (NASA Exoplanet Archive, cumulative KOI table). 9,564 Kepler objects of interest,
inputs: transit fit (period, duration, depth, impact, planet-star radius ratio, planet radius, signal-to-noise, number
of transits, odd-even depth significance, single and multiple event statistics, limb darkening), the star (temperature,
gravity, metallicity, radius, mass, density, magnitudes in 8 bands), the planet's equilibrium temperature and insolation,
the number of objects of interest around the star, and centroid-shift statistics; predict whether the Kepler data
disposition is 'candidate' (4,717) or 'false positive' (4,847).
Left out because they are the vetting results or follow from them: the false-positive flags, the vetting score and
comment, the archive disposition and the Kepler name (given only to confirmed planets). Objects of interest around the
same star stay on one side of every split (as groups).
Measure: accuracy (1 - error rate, as in McCauliff et al. 2015); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/PHY-07_kepler_planet_candidates/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+cumulative&format=csv",
                       "PHY-07", "koi_cumulative.csv"), low_memory=False)
y = (df["koi_pdisposition"] == "CANDIDATE").astype(int).to_numpy()
star = df["kepid"].to_numpy()
drop = ["kepid", "kepoi_name", "kepler_name", "ra", "dec", "koi_delivname", "koi_vet_stat", "koi_quarters", "koi_disposition",
        "koi_pdisposition", "koi_limbdark_mod", "koi_trans_mod", "koi_time0bk", "koi_time0", "koi_sparprov", "koi_comment",
        "koi_vet_date", "koi_tce_delivname", "koi_datalink_dvs", "koi_datalink_dvr", "koi_disp_prov", "koi_parm_prov",
        "koi_fpflag_nt", "koi_fpflag_ss", "koi_fpflag_co", "koi_fpflag_ec", "koi_score", "koi_fittype"]
X = df[[c for c in df.columns if c not in drop and not c.endswith(("_err", "_err1", "_err2", "_str"))]]
X = X.loc[:, X.notna().any()]                    # columns that are empty in the table

run_project(
    "PHY-07", "Kepler planet candidates", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), groups=star,
    paper="McCauliff S.D., Jenkins J.M., Catanzarite J., Burke C.J., Coughlin J.L., Twicken J.D., et al. (2015). Automatic "
          "classification of Kepler planetary transit candidates. The Astrophysical Journal 806(1), 6",
    published={"McCauliff et al. 2015 (abstract): Autovetter random forest, 3 classes of threshold-crossing events, Q1-Q12 labels: overall error rate 5.85%, i.e. accuracy": 0.9415},
    notes=["Not the same task: the Autovetter sorts threshold-crossing events into planet candidate, astrophysical false "
           "positive and non-transiting phenomenon; here objects of interest are sorted into two classes with today's labels.",
           "Uncertainties (the _err columns) are left out; the values are kept.",
           "9,564 rows: one split."])

"""PHY-06: star, galaxy or quasar (SDSS DR17). 100,000 objects with a spectrum (every specObjID divisible by 41, clean
redshift, magnitudes between 10 and 30), inputs: model and PSF magnitudes in the five bands u, g, r, i, z, and the
colours between neighbouring bands; predict the spectroscopic class.
Two versions: with the spectroscopic redshift among the inputs (as in the popular DR17 extract) and with photometry only
(as in Clarke et al. 2020, who classify objects that have no spectrum).
Measure: macro F1; accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Others/PHY-06_star_galaxy_or_quasar_sdss/run.py"""
from pathlib import Path

import pandas as pd

from cfa import run_project
from cfa.run import index

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data" / "PHY-06" / "sdss_dr17_sample.csv"
# made once with the SkyServer SQL service (https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch, format=csv):
QUERY = ("SELECT TOP 100000 s.specObjID, p.u, p.g, p.r, p.i, p.z, p.psfMag_u, p.psfMag_g, p.psfMag_r, p.psfMag_i, p.psfMag_z, "
         "s.z AS redshift, s.class FROM SpecObj AS s JOIN PhotoObj AS p ON s.bestObjID = p.objID WHERE s.zWarning = 0 AND "
         "(s.specObjID % 41) = 0 AND p.u BETWEEN 10 AND 30 AND p.g BETWEEN 10 AND 30 AND p.r BETWEEN 10 AND 30 AND "
         "p.i BETWEEN 10 AND 30 AND p.z BETWEEN 10 AND 30")
df = pd.read_csv(DATA, skiprows=1)
classes = ["GALAXY", "STAR", "QSO"]
y = df.pop("class").map({c: i for i, c in enumerate(classes)}).to_numpy()
for a, b in zip("ugri", "griz"):
    df[f"{a}-{b}"] = df[a] - df[b]
    df[f"psf_{a}-{b}"] = df[f"psfMag_{a}"] - df[f"psfMag_{b}"]
for band in "ugriz":
    df[f"psf-model_{band}"] = df[f"psfMag_{band}"] - df[band]    # point sources (stars, quasars) have about 0
X = df.drop(columns="specObjID")
paper = ("Clarke A.O., Scaife A.M.M., Greenhalgh R., Griguta V. (2020). Identifying galaxies, quasars, and stars with "
         "machine learning: a new catalogue of classifications for 111 million SDSS sources without spectra. Astronomy & "
         "Astrophysics 639, A84")
for name, inputs in (("with_redshift", X), ("photometry_only", X.drop(columns="redshift"))):
    run_project(
        "PHY-06", f"Star, galaxy or quasar (SDSS DR17, {name.replace('_', ' ')})", inputs, y, "multiclass", "macro_f1",
        HERE / name, phase=2, extra=("accuracy",), class_names=["galaxy", "star", "quasar"], paper=paper,
        published={"Clarke et al. 2020 use SDSS DR15 and WISE infrared photometry with 3.1 million training sources; not the same inputs": "not comparable"},
        notes=["The sample comes from the SkyServer query in this script; it is not the Kaggle DR17 extract (which needs a login).",
               "100,000 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])
index(HERE, "PHY-06 Star, galaxy or quasar (SDSS DR17): with and without the redshift")

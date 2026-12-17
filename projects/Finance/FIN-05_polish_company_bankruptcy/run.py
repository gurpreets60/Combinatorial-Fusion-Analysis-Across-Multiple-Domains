"""FIN-05: Polish company bankruptcy. Financial statements of Polish manufacturing firms (bankrupt ones 2000-2012, operating
ones 2007-2013), 64 financial ratios each; predict bankruptcy. Five data sets, one per forecasting horizon, each run on its
own (sub-folders 1year ... 5year, named after the UCI files): the 1st-year file gives bankruptcy status after 5 years, ...,
the 5th-year file after 1 year.
Measure: AUC, as in Zięba et al. (2016); average precision also reported (2.6-5% bankrupt).
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Finance/FIN-05_polish_company_bankruptcy/run.py"""
from pathlib import Path

import pandas as pd
from scipy.io import arff

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/365/polish+companies+bankruptcy+data.zip", "FIN-05"))
for i in range(1, 6):
    raw, _ = arff.loadarff(d / f"{i}year.arff")
    df = pd.DataFrame(raw)
    y = (df.pop("class").str.decode("utf-8") == "1").astype(int).to_numpy()
    run_project(
        f"FIN-05/{i}year", f"Polish company bankruptcy, {i}{'st' if i == 1 else 'nd' if i == 2 else 'rd' if i == 3 else 'th'}-year "
        f"data (status after {6 - i} year{'s' if i < 5 else ''})", df, y, "binary", "auc", HERE / f"{i}year", phase=2, extra=("ap",),
        paper="Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in "
              "application to bankruptcy prediction. Expert Systems with Applications 58, 93-101",
        published={"Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked": "not checked"},
        notes=["The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so "
               "there is no published number to reproduce here.",
               "About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; "
               "they are clipped to the training 0.5-99.5th percentiles before standardising.",
               "The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year "
               "file has 515 bankrupt firms, so it has one split only."])
index(HERE, "FIN-05: Polish company bankruptcy, five forecasting horizons")

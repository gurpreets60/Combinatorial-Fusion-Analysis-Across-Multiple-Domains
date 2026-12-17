"""FCS-03: US unemployment, inflation and real GDP growth one to four quarters ahead, from the answers of individual
professional forecasters (Survey of Professional Forecasters, Federal Reserve Bank of Philadelphia), surveys of 1990-2026.

In run order:
  1. the forecasters' answers: the unemployment rate they expect for a quarter, and for inflation and growth the annualised
     change between the levels they expect for two consecutive quarters (the GDP price index, real GDP); the realised
     values are the first releases (the same bank's real-time data set)
  2. items: one survey and one horizon (1 to 4 quarters ahead); the first 80% of the surveys choose, the last 20% test;
     training items whose quarter had not been reported by the first test survey are left out
  3. scoring systems: the forecasters who answered at least half of the training surveys and half of the test surveys; a
     missing answer is filled with the mean of all forecasters who answered that survey (entry and exit of forecasters is
     the subject of Capistran & Timmermann 2009)
  4. the usual project with ready-made scores; besides the best single forecaster, the survey's consensus (the mean of all
     who answered) is the benchmark of the forecast-combination literature, and CFA is also compared with it
Run: .venv/bin/python -I projects/Others/FCS-03_us_inflation_growth_and_unemployment_fro/run.py"""
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa import metrics as M
from cfa.core import search
from cfa.run import compare, index
from cfa.units import section

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
RTD = "https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/real-time-data/data-files/xlsx/"
spf = fetch("https://www.philadelphiafed.org/-/media/frbp/assets/surveys-and-data/survey-of-professional-forecasters/historical-data/spfmicrodata.xlsx", "FCS-03")
VARS = {"unemployment": ("UNEMP", "unemployment rate (%, quarterly mean)"), "inflation": ("PGDP", "GDP price index, annualised change (%)"),
        "growth": ("RGDP", "real GDP, annualised change (%)")}
q = lambda y, k: int(y) * 4 + int(k) - 1                       # a quarter as one number


def first_release():
    """{variable: {quarter: first-release value}}."""
    out = {}
    for v, f in (("PGDP", "p"), ("RGDP", "routput")):
        d = pd.read_excel(fetch(RTD + f"{f}_first_second_third.xlsx", "FCS-03"), sheet_name="DATA", skiprows=4, na_values=["#N/A"])
        out[v] = {q(*s.split(":Q")): x for s, x in zip(d.Date, d.First) if pd.notna(x)}
    m = pd.read_excel(fetch(RTD + "rucqvmd.xlsx", "FCS-03"), na_values=["#N/A"]).set_index("DATE")
    u = {}
    for c in m.columns:                                         # vintage of quarter V: the quarter before is complete in it
        yy, k = int(c[3:5]), int(c[6])
        t = q(1900 + yy if yy > 50 else 2000 + yy, k) - 1
        months = [f"{t // 4}:{3 * (t % 4) + i:02d}" for i in (1, 2, 3)]
        if all(x in m.index for x in months) and m.loc[months, c].notna().all():
            u.setdefault(t, float(m.loc[months, c].mean()))
    out["UNEMP"] = u
    return out


REAL = first_release()


def table(var):
    """One row per survey, forecaster and horizon: the forecast, and the realised value."""
    d = pd.read_excel(spf, sheet_name=var, na_values=["#N/A"])
    d = d[d.YEAR >= 1990].copy()
    d["s"] = [q(a, b) for a, b in zip(d.YEAR, d.QUARTER)]
    L = d[[f"{var}{i}" for i in range(1, 7)]].to_numpy(float)
    rows = []
    for h in range(1, 5):
        f = L[:, h + 1] if var == "UNEMP" else 100 * ((L[:, h + 1] / L[:, h]) ** 4 - 1)
        rows.append(pd.DataFrame({"s": d.s.to_numpy(), "id": d.ID.astype(int).to_numpy(), "h": h, "f": f}))
    F = pd.concat(rows).dropna()
    F["y"] = (F.s + F.h).map(REAL[var])
    return F.dropna()


for sub, (var, what) in VARS.items():
    F = table(var)
    surveys = np.sort(F.s.unique())
    cut = surveys[int(0.8 * len(surveys))]                       # the first test survey
    F = F[(F.s >= cut) | (F.s + F.h < cut)]                      # training items already reported at the first test survey
    wide = F.pivot_table(index=["s", "h"], columns="id", values="f")
    y = F.groupby(["s", "h"]).y.first().loc[wide.index].to_numpy()
    test = wide.index.get_level_values(0) >= cut
    answered = lambda part: wide[part].notna().groupby(level=0).any().mean()
    keep = [i for i in wide.columns if answered(~test)[i] >= 0.5 and answered(test)[i] >= 0.5]
    consensus = wide.mean(1).to_numpy()
    X = wide[keep].apply(lambda c: c.fillna(wide.mean(1))).rename(columns=lambda i: f"forecaster {i}")
    filled = 1 - wide[keep].notna().to_numpy().mean()
    te = np.flatnonzero(test)
    tr = np.flatnonzero(~test)
    rmse = lambda p, r: float(np.sqrt(np.mean((p[r] - y[r]) ** 2)))
    a, b = np.polyfit(consensus[tr], y[tr], 1)
    survey_of = wide.index.get_level_values(0).to_numpy()
    yr = lambda s: f"{s // 4}Q{s % 4 + 1}"
    print(sub, X.shape, f"filled {filled:.1%}", "test surveys from", yr(cut))
    out = HERE / sub
    run_project("FCS-03", f"US {sub} one to four quarters ahead, {len(keep)} professional forecasters", X, y, "regression", "rmse", out,
                test_index=te, cluster=survey_of, extra=("mae",),
                ready=f"The forecasts of {len(keep)} professional forecasters (SPF), {what}; a missing answer ({filled:.0%} of them) is the mean of all who answered that survey.",
                split_label=f"Time order: surveys {yr(surveys[0])} to {yr(cut - 1)} choose, {yr(cut)} to {yr(surveys[-1])} test (whole surveys drawn in the bootstrap)",
                paper="Capistran C., Timmermann A. (2009). Forecast combination with entry and exit of experts. Journal of Business & Economic Statistics 27(4), 428-440",
                reproduced={"the consensus (mean of all forecasters who answered), test RMSE": round(rmse(consensus, te), 4),
                            "the consensus with a line fitted on the training surveys (bias-adjusted), test RMSE": round(rmse(a + b * consensus, te), 4)},
                notes=[f"Realised values: first releases (Federal Reserve Bank of Philadelphia, real-time data set). Horizons 1 to 4 quarters after the survey "
                       f"quarter are pooled: {len(tr)} training items from {len(np.unique(survey_of[tr]))} surveys, {len(te)} test items from "
                       f"{len(np.unique(survey_of[te]))} surveys.",
                       "The paper's numbers come from other years (1968-2004 surveys), so they are not repeated here.",
                       "Every candidate, single or fused, gets CFA's last step for a number: a least-squares line from its scaled scores to the target, "
                       "fitted on the training surveys. The test years include the 2020 shock, where lines fitted on calmer years shrink the forecasts "
                       "the wrong way; the consensus with the same kind of line is therefore the like-for-like benchmark (below)."])
    # CFA against the consensus, on the same test items (the survey drawn whole)
    z, R = np.load(out / "arrays.npz"), json.loads((out / "results.json").read_text())
    S = search(z["SA"], z["SB"], z["yA"], z["yB"], "regression", "rmse", R["names"], n=6)
    preds = {"best_single": consensus[te], "cfa": S["_preds"]["cfa"], "bias-adjusted consensus": a + b * consensus[te]}
    B = compare(y[te], preds, "rmse", 2, -1.0, cluster=survey_of[te])
    val = {k: float(np.sqrt(np.mean((p - y[te]) ** 2))) for k, p in preds.items()}
    L = ["", "## Against the survey's consensus", "",
         "The consensus (the mean of every forecaster who answered a survey) is the usual benchmark of forecast combination.", "",
         "| Test part | RMSE | Better than the consensus by (95% CI) | Verdict |", "|---|---|---|---|",
         f"| The consensus | {val['best_single']:.4f} | - | - |"]
    for k, t in (("bias-adjusted consensus", "The consensus with a line fitted on the training surveys"), ("cfa", f"CFA's choice ({S['picks']['cfa']['type']} of {'+'.join(S['picks']['cfa']['group'])})")):
        L.append(f"| {t} | {val[k]:.4f} | {val['best_single'] - val[k]:+.4f} [{B[k]['diff_vs_best_single'][0]:+.4f}, {B[k]['diff_vs_best_single'][1]:+.4f}] | "
                 f"{B[k]['verdict'].replace('the best single model', 'the consensus')} |")
    (out / "consensus.json").write_text(json.dumps({k: {"test_rmse": val[k], **B[k]} for k in val}, indent=1))
    assert np.allclose(z["yB"], y[te])
    Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "rmse", R["names"], {"the consensus": consensus[te]}, survey_of[te])
    (out / "units.json").write_text(json.dumps(U, indent=1))
    with open(out / "RESULTS.md", "a") as f:
        f.write("\n".join(L + Lu) + "\n")
    print("\n".join(L[5:] + Lu[5:]))
index(HERE, "FCS-03: US unemployment, inflation and growth from individual professional forecasters")

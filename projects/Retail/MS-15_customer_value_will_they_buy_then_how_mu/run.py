"""MS-15: customer value in two steps (Online Retail II: a UK online gift wholesaler's invoice lines, December 2009 to
December 2011; the 5,224 customers who bought products before 1 September 2011).
Inputs, from each customer's purchases before 1 September 2011: days since the last and the first purchase; number of
invoices (all, last 90, 180 and 365 days); spend in pounds (all, last 90, 180 and 365 days, and the same quarter a year
before); distinct products; active months; mean basket; returns (value and share of spend); country.
  Step 1: will the customer buy in the next quarter (September to November 2011)? Measure AUC (average precision also)
  Step 2: how much, for the buyers: log(1 + the quarter's net spend in pounds), with step 1's score as an input; RMSE
  Combine: expected spend = probability of buying (step 1's score, calibrated on the training part) x spend if buying
           (step 2, with Duan's smearing to undo the log), for every test customer; judged by the RMSE in pounds and by the
           share of the quarter's spend made by the 10% of test customers with the highest expected spend
The two-step model is built twice, from CFA's choice at both steps and from the best single model at both steps, and both
are compared with two naive forecasts (the last 90 days' spend; the same quarter a year before).
5,224 customers and 2,245 buyers: not small, so one split.
Run: .venv/bin/python -I projects/Retail/MS-15_customer_value_will_they_buy_then_how_mu/run.py"""
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.core import Outcome, logistic_1d, refuse, search
from cfa.data import ROOT
from cfa.models import FIVE_CLASSIFIERS, FIVE_REGRESSORS, LABEL, score_all
from cfa.run import folds, rewrite, split

t0 = time.time()
HERE = Path(__file__).resolve().parent
DATA = ROOT / "data" / "MS-15"
cache = DATA / "online_retail_II.parquet"
if cache.exists():
    df = pd.read_parquet(cache)
else:                                                             # the two sheets overlap on 1-9 December 2010: keep it once
    sh = pd.read_excel(unzip(fetch("https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip", "MS-15")) / "online_retail_II.xlsx",
                       sheet_name=None, engine="openpyxl", dtype={"Invoice": str, "StockCode": str},
                       usecols=["Invoice", "StockCode", "Quantity", "InvoiceDate", "Price", "Customer ID", "Country"])
    a, b = sh["Year 2009-2010"], sh["Year 2010-2011"]
    df = pd.concat([a[a.InvoiceDate < b.InvoiceDate.min()], b], ignore_index=True)
    df.to_parquet(cache)
T, E = pd.Timestamp("2011-09-01"), pd.Timestamp("2011-12-01")
df = df[df["Customer ID"].notna() & df["StockCode"].astype(str).str.match(r"^\d")].copy()   # products only (no postage, fees, manual lines)
df["value"] = df["Quantity"] * df["Price"]
cancel = df["Invoice"].str.startswith("C")
bought = ~cancel & (df["Quantity"] > 0) & (df["Price"] > 0)
H = df[bought & (df["InvoiceDate"] < T)]
g = H.groupby("Customer ID")
X = pd.DataFrame({"days_since_last": (T - g["InvoiceDate"].max()).dt.days, "days_since_first": (T - g["InvoiceDate"].min()).dt.days,
                  "invoices": g["Invoice"].nunique(), "spend": g["value"].sum(), "products": g["StockCode"].nunique(),
                  "active_months": H.assign(m=H["InvoiceDate"].dt.to_period("M")).groupby("Customer ID")["m"].nunique()})
for d in (90, 180, 365):
    w = H[H["InvoiceDate"] >= T - pd.Timedelta(days=d)].groupby("Customer ID")
    X[f"invoices_{d}d"], X[f"spend_{d}d"] = w["Invoice"].nunique(), w["value"].sum()
X["spend_same_quarter_2010"] = H[(H["InvoiceDate"] >= "2010-09-01") & (H["InvoiceDate"] < "2010-12-01")].groupby("Customer ID")["value"].sum()
X["mean_basket"] = X["spend"] / X["invoices"]
X["returns"] = -df[cancel & (df["InvoiceDate"] < T)].groupby("Customer ID")["value"].sum()
X = X.fillna(0.0)
X["return_share"] = X["returns"] / X["spend"]
X["country"] = g["Country"].agg(lambda s: s.mode().iloc[0])
Q = df[(df["InvoiceDate"] >= T) & (df["InvoiceDate"] < E)]
buyers = Q[bought.loc[Q.index]].groupby("Customer ID")["Invoice"].nunique().index
buy = X.index.isin(buyers).astype(int)
spend = Q.groupby("Customer ID")["value"].sum().reindex(X.index).fillna(0.0).clip(lower=0).to_numpy() * buy
logspend = np.log1p(spend)
X = X.reset_index(drop=True)
print(f"{len(X):,} customers, {buy.sum():,} bought in the quarter; spend of the buyers: median {np.median(spend[buy == 1]):.0f}, "
      f"mean {spend[buy == 1].mean():.0f} pounds", flush=True)

paper = ("Chen D., Sain S.L., Guo K. (2012). Data mining for the online retail industry: a case study of RFM model-based customer "
         "segmentation using data mining. Journal of Database Marketing & Customer Strategy Management 19(3), 197-208")
seed = 0
tr, te = (np.sort(i) for i in split(buy, "binary", seed=seed))
clf, reg = list(FIVE_CLASSIFIERS), list(FIVE_REGRESSORS)
SA1, SB1, _ = score_all(clf, X.iloc[tr].reset_index(drop=True), buy[tr], folds(buy[tr], "binary", seed=seed),
                        X.iloc[te].reset_index(drop=True), "binary", 2, seed=seed, log=lambda _: None)
R1 = search(SA1, SB1, buy[tr], buy[te], "binary", "auc", clf, n=None)
trb = tr[buy[tr] == 1]                                            # training buyers
own = buy[te] == 1                                                # test buyers among the test customers
res = {}
for pick in ("cfa", "best_single"):
    p1 = pick if pick in R1["picks"] else "best_single"
    zA, zB = refuse(SA1, SB1, R1, p1)
    a, b = logistic_1d(zA, buy[tr])                               # step 1's score as a probability, fitted on training
    prob = 1 / (1 + np.exp(-(a + b * zB)))
    z = np.empty(len(X))
    z[tr], z[te] = zA, zB
    col = f"1_buy score ({'CFA' if pick == 'cfa' else 'single'})"
    X2 = X.assign(**{col: z})
    SA2, SB2, _ = score_all(reg, X2.iloc[trb].reset_index(drop=True), logspend[trb], folds(logspend[trb], "regression", seed=seed),
                            X2.iloc[te].reset_index(drop=True), "regression", 2, seed=seed, log=lambda _: None)
    R2 = search(SA2, SB2[own], logspend[trb], logspend[te][own], "regression", "rmse", reg, n=None)
    p2 = pick if pick in R2["picks"] else "best_single"
    zA2, zB2 = refuse(SA2, SB2, R2, p2)
    muA, mu = Outcome("regression", "rmse", logspend[trb], logspend[trb]).outputs(zA2, zB2)
    smear = float(np.mean(np.exp(logspend[trb] - muA)))           # Duan (1983): undo the log without bias
    res[pick] = {"R2": R2, "col": col, "X2": X2, "expected": prob * np.clip(smear * np.exp(mu) - 1, 0, None),
                 "pick1": R1["picks"][p1], "pick2": R2["picks"][p2], "smear": smear}
actual = spend[te]
naive = {"last 90 days' spend": X["spend_90d"].to_numpy()[te], "same quarter a year before": X["spend_same_quarter_2010"].to_numpy()[te]}
forecasts = {"two steps, CFA's choice at both": res["cfa"]["expected"], "two steps, best single model at both": res["best_single"]["expected"], **naive}
rmse = lambda f, idx=slice(None): float(np.sqrt(np.mean((f[idx] - actual[idx]) ** 2)))


def capture(f, idx=None):
    idx = np.arange(len(actual)) if idx is None else idx
    top = idx[np.argsort(-f[idx], kind="stable")[: max(1, len(idx) // 10)]]
    return float(actual[top].sum() / max(actual[idx].sum(), 1e-12))


rng = np.random.default_rng(seed)
boot = [rng.integers(0, len(te), len(te)) for _ in range(1000)]
c, s = forecasts["two steps, CFA's choice at both"], forecasts["two steps, best single model at both"]
d_rmse = np.array([rmse(s, i) - rmse(c, i) for i in boot])         # + = the CFA model closer
d_cap = np.array([capture(c, i) - capture(s, i) for i in boot])    # + = the CFA model captures more
ci = lambda v: [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]
verdict = lambda d: "CFA better" if d[0] > 0 else "CFA worse" if d[1] < 0 else "no gain shown"

# reports of the two steps (CFA's choice passed on), on the same split
R1r = run_project("MS-15", "Customer value, step 1: buys in the next quarter", X, buy, "binary", "auc", HERE / "1_buy", phase=2,
                  extra=("ap",), test_index=te, repeats=0, paper=paper,
                  split_label="The project's split (seed 0, stratified by buying): the same test customers in both steps",
                  notes=["Step 1 of MS-15 (the project's RESULTS.md is one folder up).",
                         "5,224 customers: not small, so one split."])
rows_b = np.flatnonzero(buy == 1)
R2r = run_project("MS-15", "Customer value, step 2: spend if buying (log of 1 + pounds)", res["cfa"]["X2"].iloc[rows_b].reset_index(drop=True),
                  logspend[rows_b], "regression", "rmse", HERE / "2_spend", phase=2, extra=("mae",),
                  test_index=np.flatnonzero(np.isin(rows_b, te)), repeats=0, paper=paper,
                  split_label="The project's split: the buyers among the test customers",
                  notes=["Step 2 of MS-15 (the project's RESULTS.md is one folder up). Its inputs include step 1's score from "
                         "CFA's choice: out of fold on the training part, from models refit on the whole training part on the test part.",
                         "The answer is log(1 + the quarter's net spend in pounds); returns in the quarter are subtracted and a "
                         "negative total is set to 0."])
for Rr, Rq in ((R1r, R1), (R2r, res["cfa"]["R2"])):
    if abs(Rr["picks"]["best_single"]["test"] - Rq["picks"]["best_single"]["test"]) > 1e-6:
        Rr["notes"].append("Warning: this report and the project's own pass differ slightly (refitted models).")
        rewrite(Rr, HERE / ("1_buy" if Rr is R1r else "2_spend"))
pt = lambda p: f"{p['type']} of {'+'.join(p['group'])}" if p["k"] > 1 else f"{LABEL.get(p['group'][0], p['group'][0])} ({p['type']})"
step_rows = []
for name, folder, Rr in (("1. buys in the next quarter", "1_buy", R1r), ("2. spend if buying, log(1 + pounds)", "2_spend", R2r)):
    b, cf, bt = Rr["picks"]["best_single"], Rr["picks"].get("cfa"), Rr["bootstrap"]["cfa"]
    step_rows.append(f"| [{name}]({folder}/RESULTS.md) | {Rr['n_train']:,} / {Rr['n_test']:,} | {pt(b)} {b['test']:.4f} | "
                     + (f"{pt(cf)} {cf['test']:.4f} | [{bt['diff_vs_best_single'][0]:+.4f}, {bt['diff_vs_best_single'][1]:+.4f}] {bt['verdict']} |"
                        if cf else "- | CFA not possible |"))
L = ["# MS-15: customer value: will they buy, then how much (Online Retail II)", "",
     f"Run {time.strftime('%Y-%m-%d %H:%M')} ({(time.time() - t0) / 60:.1f} min). Phase 2 (five very different models, knee only) at each step.", "",
     f"Paper to compare with: {paper}", "",
     "## What was done, in order", "",
     f"1. **Customers and answers.** {len(X):,} customers who bought before 1 September 2011 (product lines only); "
     f"{buy.sum():,} bought again between 1 September and 30 November 2011.",
     "2. **Split.** One random split (seed 0), stratified by buying: 80% training, 20% test, the same customers in both steps.",
     "3. **Step 1.** Will the customer buy in the quarter (AUC); five models, CFA's choice and the best single model chosen on "
     "the training part.",
     "4. **Step 2.** For the buyers: log(1 + spend in the quarter) (RMSE), with step 1's score as an input (out of fold on the "
     "training part).",
     "5. **Combine.** Expected spend = probability of buying x spend if buying, for every test customer; the probability is "
     "step 1's score through a logistic curve fitted on the training part, the spend is step 2's prediction with Duan's "
     "smearing factor. Built once from CFA's choice at both steps, once from the best single model at both steps.",
     "6. **Judge.** RMSE in pounds over all test customers, and the share of the quarter's spend made by the top 10% of test "
     "customers by expected spend; paired bootstrap of the test customers (1,000 resamples).", "",
     "## The two steps (CFA's choice passed on)", "",
     "| Step | Customers (training / test) | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) |",
     "|---|---|---|---|---|", *step_rows, "",
     "## Combined: expected spend in the quarter, all test customers", "",
     "| Forecast | RMSE (pounds) | Top-decile capture |", "|---|---|---|"]
L += [f"| {k} | {rmse(f):,.0f} | {100 * capture(f):.1f}% |" for k, f in forecasts.items()]
L += ["", f"RMSE, single-model forecast minus CFA forecast (+ = CFA closer), 95% interval [{ci(d_rmse)[0]:+,.1f}, {ci(d_rmse)[1]:+,.1f}] "
          f"pounds: **{verdict(ci(d_rmse))}**.",
      f"Top-decile capture, CFA minus single model, 95% interval [{100 * ci(d_cap)[0]:+.1f}, {100 * ci(d_cap)[1]:+.1f}] points: "
      f"**{verdict(ci(d_cap))}**.", "",
      f"Picks: CFA model, step 1 {pt(res['cfa']['pick1'])}, step 2 {pt(res['cfa']['pick2'])} (smearing {res['cfa']['smear']:.2f}); "
      f"single-model, step 1 {pt(res['best_single']['pick1'])}, step 2 {pt(res['best_single']['pick2'])} "
      f"(smearing {res['best_single']['smear']:.2f}).", "",
      "## Beside the paper", "",
      "Chen et al. (2012) segmented this retailer's customers by recency, frequency and monetary value (k-means and decision "
      "trees); they did not forecast spend, so there is no number to compare with. Our inputs include the same three measures.", "",
      "## Notes", "",
      "- Product lines only: postage, fees, manual adjustments and gift vouchers (stock codes not starting with a digit) are left out.",
      "- The workbook's two sheets overlap on 1-9 December 2010; those days are kept once.",
      "- Customers first seen in the quarter (601) have no history and are not part of this question.",
      "- RMSE in pounds is dominated by a few large wholesale customers; the top-decile capture shows how well customers are ranked."]
(HERE / "RESULTS.md").write_text("\n".join(L) + "\n")
(HERE / "combined.json").write_text(json.dumps({"rmse": {k: rmse(f) for k, f in forecasts.items()}, "capture": {k: capture(f) for k, f in forecasts.items()},
                                                "rmse_diff_ci": ci(d_rmse), "capture_diff_ci": ci(d_cap)}, indent=1))
print(f"done in {(time.time() - t0) / 60:.1f} min: combined RMSE CFA {rmse(c):,.0f} vs single {rmse(s):,.0f} pounds "
      f"({verdict(ci(d_rmse))}); top-decile capture {100 * capture(c):.1f}% vs {100 * capture(s):.1f}% ({verdict(ci(d_cap))})")

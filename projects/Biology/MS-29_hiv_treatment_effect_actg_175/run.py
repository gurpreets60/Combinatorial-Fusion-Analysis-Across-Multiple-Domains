"""MS-29: HIV treatment effect (AIDS Clinical Trials Group study 175, 1991-1994). 2,139 HIV-infected adults with CD4 counts
of 200-500 per cubic millimetre, randomised to zidovudine (ZDV) alone (532) or to one of three other regimens: ZDV plus
didanosine, ZDV plus zalcitabine, or didanosine alone (1,607 together). Inputs: 16 baseline measures (age, weight,
haemophilia, homosexual activity, drug use, Karnofsky score, earlier antiretroviral therapy and its length, race, sex,
symptoms, CD4 and CD8 counts, stratum). Outcome: the CD4 count at 20 weeks.
  Step 1: in each arm, an ordinary phase-2 regression project (RMSE): that arm's outcome model (a T-learner)
  Step 2: each test patient's effect = the other-regimens prediction minus the ZDV prediction; the rule gives the other
          regimens when the effect is positive. Built once from each arm's CFA choice, once from each arm's best single model.
  Judge: the value of each rule, the mean CD4 count at 20 weeks if patients were treated as the rule says, estimated on
         the test part by inverse-probability weighting (the trial's randomisation: 75% to the other regimens); paired
         bootstrap of the CFA rule's value minus the single-model rule's value.
2,139 patients: small, so the whole procedure runs on 11 splits (seeds 0-10).
Run: .venv/bin/python -I projects/Biology/MS-29_hiv_treatment_effect_actg_175/run.py"""
import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, figures, run_project
from cfa.core import Outcome, refuse, search
from cfa.models import FIVE_REGRESSORS, LABEL, score_all
from cfa.run import across_splits, folds, one_vs_many, rewrite, split, split_row
from cfa.metrics import pval

t0 = time.time()
HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/890/data.csv", "MS-29", "data.csv"))
A = df["treat"].to_numpy()                                       # 0 = ZDV alone, 1 = one of the other three regimens
Y = df["cd420"].to_numpy(float)
X = df.drop(columns=["pidnum", "cid", "time", "trt", "treat", "offtrt", "cd420", "cd820",   # the arm, and what comes later
                     "zprior"])                                                             # the same for everyone
names = list(FIVE_REGRESSORS)
ARMS = {0: ("arm_0_zdv", "zidovudine alone"), 1: ("arm_1_other", "the other three regimens")}
SEEDS = range(11)


def one_split(s):
    """Both arms' searches and the rules' values on one split (stratified by arm)."""
    tr, te = (np.sort(i) for i in split(A, "binary", seed=s))
    out = {"te": te, "arms": {}, "mu": {}}
    for a in (0, 1):
        ta, own = tr[A[tr] == a], np.flatnonzero(A[te] == a)
        SA, SB, _ = score_all(names, X.iloc[ta].reset_index(drop=True), Y[ta], folds(Y[ta], "regression", seed=s),
                              X.iloc[te].reset_index(drop=True), "regression", 2, seed=s, log=lambda _: None)
        R = search(SA, SB[own], Y[ta], Y[te][own], "regression", "rmse", names, n=None)
        out["arms"][a] = R
        for pick in ("cfa", "best_single"):                      # every test patient's predicted CD4 count under arm a
            zA, zB = refuse(SA, SB, R, pick if pick in R["picks"] else "best_single")
            out["mu"][(a, pick)] = Outcome("regression", "rmse", Y[ta], Y[ta]).outputs(zA, zB)[1]
    pi1 = A[tr].mean()
    Yt, At = Y[te], A[te]
    rules = {p: (out["mu"][(1, p)] - out["mu"][(0, p)] > 0).astype(int) for p in ("cfa", "best_single")}
    rules.update({"all": np.ones(len(te), int), "none": np.zeros(len(te), int)})
    rng = np.random.default_rng(s)
    W = np.stack([np.bincount(rng.integers(0, len(te), len(te)), minlength=len(te)) for _ in range(1000)]).astype(float)

    def value(rule, W=None):                                     # inverse-probability weighting (Hajek form)
        w = (At == rule) / np.where(At == 1, pi1, 1 - pi1)
        return float((w * Yt).sum() / w.sum()) if W is None else (W * (w * Yt)).sum(1) / (W * w).sum(1)
    out["value"] = {k: value(r) for k, r in rules.items()}
    out["treated"] = {k: float(r.mean()) for k, r in rules.items()}
    db = value(rules["cfa"], W) - value(rules["best_single"], W)
    out["diff"] = out["value"]["cfa"] - out["value"]["best_single"]
    out["ci"] = [float(np.percentile(db, 2.5)), float(np.percentile(db, 97.5))]
    out["ratio"] = len(te) / len(tr)
    return out


runs = {}
for s in SEEDS:
    runs[s] = one_split(s)
    print(f"  split {s}: value of the CFA rule {runs[s]['value']['cfa']:.1f}, of the single-model rule "
          f"{runs[s]['value']['best_single']:.1f}, treat all {runs[s]['value']['all']:.1f}", flush=True)
verdict = lambda d: "beat" if d[0] > 0 else "worse" if d[1] < 0 else "no gain shown"
paper = ("Hammer S.M., Katzenstein D.A., Hughes M.D., Gundacker H., Schooley R.T., Haubrich R.H., Henry W.K., Lederman M.M., "
         "Phair J.P., Niu M., Hirsch M.S., Merigan T.C. (1996). A trial comparing nucleoside monotherapy with combination "
         "therapy in HIV-infected adults with CD4 cell counts from 200 to 500 per cubic millimeter. New England Journal of "
         "Medicine 335(15), 1081-1090")
te0 = runs[0]["te"]
arm_rows = []
for a, (folder, label) in ARMS.items():
    rows_a = np.flatnonzero(A == a)
    R = run_project("MS-29", f"HIV treatment effect, outcome model for {label}", X.iloc[rows_a].reset_index(drop=True),
                    Y[rows_a], "regression", "rmse", HERE / folder, phase=2, extra=("mae",),
                    test_index=np.flatnonzero(np.isin(rows_a, te0)), repeats=0, paper=paper,
                    split_label=f"The project's split (seed 0, stratified by arm): this arm's patients in its test part",
                    notes=[f"Step 1 of MS-29 for the patients given {label} (the project's RESULTS.md is one folder up).",
                           "The outcome is the CD4 count at 20 weeks; the arm's own test patients judge this model."])
    if abs(R["picks"]["best_single"]["test"] - runs[0]["arms"][a]["picks"]["best_single"]["test"]) > 1e-6:
        R["notes"].append("Warning: this report and the project's own pass differ slightly (refitted models).")
    rows = [split_row(runs[s]["arms"][a], Y[runs[s]["te"]][A[runs[s]["te"]] == a], "rmse", 2, s)
            for s in SEEDS if "cfa" in runs[s]["arms"][a]["picks"]]
    R["one_vs_many"] = one_vs_many(rows, runs[0]["ratio"])
    R["protocol"]["extra_splits"] = len(SEEDS) - 1
    figures.splits(R, f"MS-29 {label}: one split or {len(rows)}", HERE / folder / "figures" / "splits.png")
    rewrite(R, HERE / folder)
    O, b, c = R["one_vs_many"], R["picks"]["best_single"], R["picks"].get("cfa")
    arm_rows.append(f"| [{label}]({folder}/RESULTS.md) | {R['n_train']:,} / {R['n_test']:,} | {LABEL.get(b['group'][0], b['group'][0])} "
                    f"{b['test']:.1f} | " + (f"{c['type']} of {'+'.join(c['group'])} {c['test']:.1f} | "
                                             f"[{R['bootstrap']['cfa']['diff_vs_best_single'][0]:+.1f}, {R['bootstrap']['cfa']['diff_vs_best_single'][1]:+.1f}] "
                                             f"{R['bootstrap']['cfa']['verdict']}" if c else "- | CFA not possible")
                    + f" | {O['cfa_ahead']} of {O['n']} ({pval(O['across']['p'])}) |")
m = runs[0]
d = np.array([runs[s]["diff"] for s in SEEDS])
across = across_splits(d, m["ratio"])
L = [f"# MS-29: HIV treatment effect (ACTG 175): two outcome models, then a treatment rule", "",
     f"Run {time.strftime('%Y-%m-%d %H:%M')} ({(time.time() - t0) / 60:.1f} min). Phase 2 (five very different models, knee only) in each arm.", "",
     f"Paper to compare with: {paper}", "",
     "## What was done, in order", "",
     "1. **Split.** One random split (seed 0), stratified by arm: 80% training, 20% test; repeated on 10 more splits (seeds 1-10).",
     "2. **Outcome model per arm (a T-learner).** In each arm, five models scored the arm's training patients out of fold "
     "and every test patient once; CFA's choice and the best single model were chosen on the training part (RMSE).",
     "3. **Effect and rule.** For every test patient, effect = predicted CD4 count under the other regimens minus under ZDV "
     "alone; the rule gives the other regimens when the effect is positive. One rule from each arm's CFA choice, one from "
     "each arm's best single model.",
     "4. **Value.** The mean CD4 count at 20 weeks if the test patients had been treated as a rule says, estimated by "
     "inverse-probability weighting from the patients whose actual arm agrees with the rule (randomised: "
     f"{100 * A.mean():.0f}% to the other regimens).",
     "5. **Compare.** Paired bootstrap of the test patients (1,000 resamples): the CFA rule's value minus the single-model "
     "rule's value; over 11 splits, the corrected resampled t-test.", "",
     "## Step 1: the outcome model of each arm (RMSE of the CD4 count at 20 weeks)", "",
     "| Arm | Patients (training / test) | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | 11 splits: CFA ahead |",
     "|---|---|---|---|---|---|", *arm_rows, "",
     "## Steps 2-3: the treatment rules (main split)", "",
     "| Rule | Share of test patients given the other regimens | Value: mean CD4 count at 20 weeks |", "|---|---|---|"]
for k, name in (("cfa", "from CFA's choice in each arm"), ("best_single", "from the best single model in each arm"),
                ("all", "everyone the other regimens"), ("none", "everyone ZDV alone")):
    L.append(f"| {name} | {100 * m['treated'][k]:.0f}% | {m['value'][k]:.1f} |")
L += ["", f"CFA rule minus single-model rule, 95% bootstrap interval [{m['ci'][0]:+.1f}, {m['ci'][1]:+.1f}] cells per cubic "
          f"millimetre: **{verdict(m['ci'])}**.", "",
      f"Over 11 splits: the CFA rule's value higher in {int((d > 0).sum())}, equal in {int((d == 0).sum())}, lower in "
      f"{int((d < 0).sum())}; mean difference {d.mean():+.1f}; corrected resampled t-test {pval(across['p'])}: **{across['verdict']}**.", "",
      "## Beside the paper", "",
      f"Hammer et al. (1996) found the three other regimens better than ZDV alone. In this file the mean CD4 count at 20 "
      f"weeks is {Y[A == 0].mean():.0f} with ZDV alone and {Y[A == 1].mean():.0f} with the other regimens (baseline "
      f"{df['cd40'][A == 0].mean():.0f} and {df['cd40'][A == 1].mean():.0f}); the paper's own endpoints (a 50% fall in "
      "CD4 count, AIDS or death) are not used here.", "",
      "## Notes", "",
      "- The arm variable is the file's 'treat' (ZDV alone against the other three regimens together), so there are two "
      "outcome models; the trial itself compared four arms.",
      "- Left out of the inputs: the arm, follow-up time and the failure indicator, being off treatment before 96 weeks, "
      "and the CD8 count at 20 weeks (all known only later); earlier ZDV use (the same for everyone).",
      "- A rule that gives everyone the other regimens has the value of 'everyone the other regimens'; when both rules do "
      "that, their difference is exactly zero."]
(HERE / "RESULTS.md").write_text("\n".join(L) + "\n")
(HERE / "policy.json").write_text(json.dumps({"splits": [{"seed": s, "value": runs[s]["value"], "treated": runs[s]["treated"],
                                                          "diff": runs[s]["diff"], "ci": runs[s]["ci"]} for s in SEEDS],
                                              "across": across}, indent=1))
print(f"done in {(time.time() - t0) / 60:.1f} min: rule values CFA {m['value']['cfa']:.1f}, single {m['value']['best_single']:.1f}, "
      f"treat all {m['value']['all']:.1f}; difference [{m['ci'][0]:+.1f}, {m['ci'][1]:+.1f}] {verdict(m['ci'])}; over 11 splits {pval(across['p'])}")

"""Were the models diverse where CFA tied? One table per question, from every saved run (no retraining).

  python -I -m cfa.diversity            writes projects/DIVERSITY.md and projects/diversity.csv
  python -I -m cfa.diversity --weights  also re-runs every saved search with direct rank weights (w instead of 1/w), about 2 min

All measures use the training part only (scored out of fold), as CFA's own choices do:
  cd     Hsu's cognitive diversity of the best single model and the next best model (RSC functions, Hsu, Kristal & Schweikert 2010)
  rho    Spearman correlation of the two models' scores over the items (multiclass: mean over the classes): do they order the
         items the same way?
  ecorr  correlation of the two models' per-item errors (regression: residual after a line fitted on the training part;
         binary: how far the item's percentile rank sits from its right end; multiclass: 1 - scaled score of the true class):
         are they wrong on the same items? (Kuncheva & Whitaker 2003)
  gap    how much better the best model is than the next, as a share of its margin over the no-skill level
The outcome: CFA's choice minus the best single model on the test part, over its bootstrap standard error (z).
Regression runs also get Krogh & Vedelsby's (1995) split of the plain average's error: mean member error minus the ambiguity."""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np
from scipy import stats

from . import core, metrics as M
from .models import FIVE_CLASSIFIERS, FIVE_REGRESSORS
from .run import compare

ROOT = Path(__file__).resolve().parent.parent / "projects"
MODELS = set(FIVE_CLASSIFIERS) | set(FIVE_REGRESSORS)                  # the phase-2 models
SHORT = {"beat the best single model": "beat", "no gain shown": "no gain", "worse than the best single model": "worse"}


def _ranks(S):
    return np.apply_along_axis(stats.rankdata, 0, S)


def spearman(SA):
    mats = [SA[:, :, c] for c in range(SA.shape[2])] if SA.ndim == 3 else [SA]
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.nanmean([np.corrcoef(_ranks(S), rowvar=False) for S in mats], axis=0)


def _line(x, y):
    return np.polyval(np.polyfit(x, y, 1) if np.ptp(x) > 0 else np.array([0.0, y.mean()]), x)


def errors(SA, yA, task):
    n, m = SA.shape[:2]
    if task == "regression":
        return np.column_stack([yA - _line(SA[:, j], yA) for j in range(m)])
    if task == "multiclass":
        lo, hi = SA.min((0, 2))[None, :, None], SA.max((0, 2))[None, :, None]
        Z = (SA - lo) / np.where(hi > lo, hi - lo, 1.0)
        return 1.0 - Z[np.arange(n)[:, None], np.arange(m)[None, :], yA.astype(int)[:, None]]
    P = _ranks(SA) / n
    return np.where(yA[:, None] == 1, 1.0 - P, P)


def ambiguity(SA, yA, cols):
    """(best member MSE, mean member MSE, mean ambiguity, plain average's MSE); average = mean member - ambiguity."""
    F = np.array([_line(SA[:, j], yA) for j in cols])
    e, fbar = ((F - yA) ** 2).mean(1), F.mean(0)
    return float(e.min()), float(e.mean()), float(((F - fbar) ** 2).mean()), float(((fbar - yA) ** 2).mean())


def runs():
    for f in sorted(ROOT.rglob("results.json")):
        R = json.load(open(f))
        if "cfa" in R.get("picks", {}) and (f.parent / "arrays.npz").exists():
            z = np.load(f.parent / "arrays.npz", allow_pickle=False)
            if "SA" in z.files:                                   # runs on groups (grouped.py) keep no item scores here
                yield f.parent, R, z


def measure():
    rows, pairs = [], []
    for d, R, z in runs():
        SA, yA, names, task = z["SA"], z["yA"], R["names"], R["task"]
        sg = 1.0 if M.HIGHER[R["metric"]] else -1.0
        v = np.array([max(sg * m["choose_score"], sg * m["choose_rank"]) for m in R["models"]])
        elig = [j for j, m in enumerate(R["models"]) if m["eligible"]]
        b = names.index(R["picks"]["best_single"]["group"][0])
        rest = [j for j in elig if j != b]
        if not rest:
            continue
        s = max(rest, key=lambda j: v[j])
        skillA, skillB = v[b] - sg * R["chance_choose"], sg * R["picks"]["best_single"]["test"] - sg * R["chance_test"]
        cd, rho = np.array(R["cd"]), spearman(SA)
        with np.errstate(invalid="ignore", divide="ignore"):
            ec = np.corrcoef(errors(SA, yA, task), rowvar=False)
        for a, i in enumerate(elig):
            for j in elig[a + 1:]:
                pairs.append((str(d), names[i], names[j], cd[i, j], rho[i, j]))
        pb, pc, bt = R["picks"]["best_single"], R["picks"]["cfa"], R["bootstrap"]["cfa"]
        ci, diff = bt["diff_vs_best_single"], sg * (pc["test"] - pb["test"])
        se = (ci[1] - ci[0]) / 3.92 if np.all(np.isfinite(ci)) else np.nan
        O = R.get("one_vs_many") or {}
        row = {"run": str(d.relative_to(ROOT)), "task": task, "metric": R["metric"], "phase": R.get("phase"),
               "n_test": R.get("n_test"), "best": names[b], "next": names[s], "verdict": SHORT[bt["verdict"]],
               "diff": diff, "z": diff / se if se > 0 else np.nan, "rel_gain": diff / skillB if skillB > 0 else np.nan,
               "gap": (v[b] - v[s]) / skillA if skillA > 0 else np.nan, "cd": cd[b, s], "rho": rho[b, s], "ecorr": ec[b, s],
               "top_cd_pair": "+".join(sorted(R["selection"]["pairs"][0])) if R["selection"].get("pairs") else "",
               "across": SHORT.get((O.get("across") or {}).get("verdict"), ""), "across_mean": O.get("mean_diff", np.nan)}
        if task == "regression":
            eb, ebar, amb, eav = ambiguity(SA, yA, elig)
            row.update({"amb": amb / ebar, "spread": (ebar - eb) / ebar, "avg_beats_best_A": eav < eb})
        rows.append(row)
    return rows, pairs


def direct_weights_check():
    """Every saved search again: as saved (must match exactly), then with direct rank weights."""
    orig = core.Scales.fused

    def direct(self, cols, method, part, ds=None, perf=None):
        cols = list(cols)
        w = np.ones(len(cols)) if method in ("ASC", "ARC") else (ds if method in ("WSCDS", "WRCDS") else perf)[cols]
        X = (self.rank if method in core.RANK else self.score)[part]
        return np.tensordot(X[:, cols], w / w.sum(), axes=([1], [0]))
    n_runs, exact, pick_changed, moved = 0, 0, 0, []
    try:
        for d, R, z in runs():
            args = (z["SA"], z["SB"], z["yA"], z["yB"], R["task"], R["metric"], R["names"])
            n = None if R.get("phase") == 2 else 6
            core.Scales.fused = orig
            S0 = core.search(*args, n=n, k=R["k"])
            n_runs += 1
            if not all(abs(S0["picks"][p]["test"] - R["picks"][p]["test"]) < 1e-9 for p in ("best_single", "cfa")):
                continue
            exact += 1
            core.Scales.fused = direct
            S1 = core.search(*args, n=n, k=R["k"])
            pick_changed += S1["picks"]["cfa"]["type"] != S0["picks"]["cfa"]["type"] or S1["picks"]["cfa"]["group"] != S0["picks"]["cfa"]["group"]
            v1 = compare(z["yB"], {k: S1["_preds"][k] for k in ("best_single", "cfa")}, R["metric"], R["k"], S1["_sign"])["cfa"]["verdict"]
            if SHORT[v1] != SHORT[R["bootstrap"]["cfa"]["verdict"]]:
                moved.append((str(d.relative_to(ROOT)), SHORT[R["bootstrap"]["cfa"]["verdict"]], SHORT[v1]))
    finally:
        core.Scales.fused = orig
    return {"runs": n_runs, "exact": exact, "pick_changed": int(pick_changed), "moved": moved}


def report(rows, pairs, W=None):
    import pandas as pd
    D, P = pd.DataFrame(rows), pd.DataFrame(pairs, columns=["run", "a", "b", "cd", "rho"])
    L = ["# Were the models alike where CFA tied?", "",
         "Generated by `python -I -m cfa.diversity` from every saved run (main split; no retraining). All measures use the training "
         "part only. The two models compared in each run are the best single model and the next best eligible model.", "",
         f"Runs: {len(D)} ({(D.verdict == 'beat').sum()} beat, {(D.verdict == 'no gain').sum()} no gain shown, "
         f"{(D.verdict == 'worse').sum()} worse).", "",
         "## Medians by verdict", "",
         "| | beat | no gain shown | worse |", "|---|---|---|---|"]
    lab = {"cd": "Cognitive diversity of the two best models (Hsu)", "rho": "Rank correlation of their scores (1 = same order)",
           "ecorr": "Correlation of their errors (1 = wrong on the same items)", "gap": "Gap between them (share of the best's skill)",
           "n_test": "Test items", "rel_gain": "CFA minus best single (share of the best's skill)"}
    g = D.groupby("verdict")
    for c, t in lab.items():
        f = (lambda x: f"{x:,.0f}") if c == "n_test" else (lambda x: f"{x:+.3f}") if c == "rel_gain" else (lambda x: f"{x:.3f}")
        L.append(f"| {t} | " + " | ".join(f(g[c].median().get(v, np.nan)) for v in ("beat", "no gain", "worse")) + " |")
    L += ["", "## What goes with CFA's gain", "",
          "Spearman correlation, across runs, of each measure with z (CFA minus best single over its bootstrap standard error):", "",
          "| Measure | Correlation | p | Runs |", "|---|---|---|---|"]
    for c in ("cd", "rho", "ecorr", "gap", "n_test"):
        ok = D[[c, "z"]].dropna()
        r, p = stats.spearmanr(ok[c], ok.z)
        L.append(f"| {lab[c]} | {r:+.2f} | {p:.3f} | {len(ok)} |")

    def thirds(col, names):
        T = D.assign(t=pd.qcut(D[col], 3, labels=names))
        out = [f"| {col} third | median | runs | beat | worse | median z |", "|---|---|---|---|---|---|"]
        for t, s in T.groupby("t", observed=True):
            out.append(f"| {t} | {s[col].median():.3f} | {len(s)} | {(s.verdict == 'beat').mean():.0%} | {(s.verdict == 'worse').mean():.0%} | {s.z.median():+.2f} |")
        return out
    L += ["", "By the gap between the two best models:", ""] + thirds("gap", ["small", "middle", "large"])
    L += ["", "The lab's own condition (Yang, Chen, Shen, Kristal & Hsu 2005) has two parts: fusion helps \"only when (a) each of "
          "the individual scoring functions has a relatively good performance ... and (b) the scoring characteristics of each of "
          "the scoring functions are quite different\". Ng & Kantor (2000) likewise predict fusion's effect from how similar the "
          "two systems' performances are and how different their outputs are. Here, part (a), as the gap, goes with the gain; "
          "part (b), as cognitive diversity, does not."]
    L += ["", "By how alike their scores are (rank correlation):", ""] + thirds("rho", ["least alike", "middle", "most alike"])
    ng = D[D.verdict == "no gain"]
    L += ["", f"Of the {len(ng)} runs with no gain shown, CFA was ahead on the point estimate in {(ng['diff'] > 0).sum()}, behind in "
          f"{(ng['diff'] < 0).sum()} and level in {(ng['diff'] == 0).sum()} (level: the same predicted classes)."]
    ok = D.dropna(subset=["across_mean"])
    if len(ok):
        r, p = stats.spearmanr(ok.gap, ok.across_mean / ok.across_mean.abs().max())
        r2, p2 = stats.spearmanr(ok.cd, ok.across_mean / ok.across_mean.abs().max())
        L += [f"Small data sets ({len(ok)}), mean difference over their 11 splits: correlation with the gap {r:+.2f} (p {p:.3f}), "
              f"with cognitive diversity {r2:+.2f} (p {p2:.3f})."]
    hit = [s.cd.idxmax() == s.rho.idxmin() for _, s in P.dropna().groupby("run") if len(s) > 2]
    r, p = stats.spearmanr(P.dropna().cd, P.dropna().rho)
    five = D[(D.phase == 2) & D.top_cd_pair.map(lambda s: set(s.split("+")) <= MODELS)]   # not views or ready-made scores
    top = pd.Series([m for s in five.top_cd_pair for m in s.split("+") if m]).value_counts()
    L += ["", "## Cognitive diversity and disagreement about the items", "",
          f"- Over {len(P.dropna()):,} model pairs, CD and rank correlation are only loosely related (Spearman {r:+.2f}).",
          f"- Within a run, the pair with the highest CD is the pair that orders the items least alike in {np.mean(hit):.0%} of "
          f"{len(hit)} runs.",
          "- Phase 2, models in the highest-CD pair: " + ", ".join(f"{k} {v}" for k, v in top.items()) +
          f" (of {len(five)} runs). Their score scales differ in shape (probabilities piled near 0 and 1, SVM margins, "
          "neighbour fractions), which is what the RSC function sees."]
    rg = D[D.task == "regression"].dropna(subset=["amb"])
    if len(rg):
        L += ["", "## Regression: Krogh and Vedelsby's split", "",
              "The plain average's error = mean member error - ambiguity (how far the members sit from their average). The average "
              "beats the best member only when the ambiguity exceeds the spread (mean member error - best member error).", "",
              f"- Runs: {len(rg)}. The plain average of the eligible models beat the best member on the training part in "
              f"{int(rg.avg_beats_best_A.sum())}.",
              f"- Median ambiguity {rg.amb.median():.3f} and median spread {rg.spread.median():.3f}, both as shares of the mean "
              "member error.",
              "", "| | beat | no gain shown | worse |", "|---|---|---|---|"]
        for c, t in (("amb", "Ambiguity"), ("spread", "Spread")):
            L.append(f"| {t} | " + " | ".join(f"{rg[rg.verdict == v][c].median():.3f}" for v in ("beat", "no gain", "worse")) + " |")
    if W:
        L += ["", "## Rank weights: 1/w (the thesis) against w", "",
              f"Re-running every saved search reproduced its saved picks exactly in {W['exact']} of {W['runs']} runs. With direct "
              f"rank weights (DS and P instead of 1/DS and 1/P), CFA's choice changed in {W['pick_changed']} runs and the verdict in "
              f"{len(W['moved'])}: " + "; ".join(f"{r} ({a} to {b})" for r, a, b in W["moved"]) + "."]
    L += ["", "References: Hsu, Kristal & Schweikert (2010), Rank-score characteristics (RSC) function and cognitive diversity, "
          "Brain Informatics, LNCS 6334; Krogh & Vedelsby (1995), Neural network ensembles, cross validation, and active learning, "
          "NIPS 7; Kuncheva & Whitaker (2003), Measures of diversity in classifier ensembles, Machine Learning 51:181-207; "
          "Ng & Kantor (2000), Predicting the effectiveness of naive data fusion on the basis of system characteristics, JASIS "
          "51:1177-1189; Yang, Chen, Shen, Kristal & Hsu (2005), Consensus scoring criteria for improving enrichment in virtual "
          "screening, J. Chem. Inf. Model. 45:1134-1146, doi:10.1021/ci050034w.", ""]
    (ROOT / "DIVERSITY.md").write_text("\n".join(L))


def main():
    rows, pairs = measure()
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(ROOT / "diversity.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, keys)
        w.writeheader()
        w.writerows(rows)
    report(rows, pairs, direct_weights_check() if "--weights" in sys.argv else None)
    print(f"{len(rows)} runs -> {ROOT / 'DIVERSITY.md'}")


if __name__ == "__main__":
    main()

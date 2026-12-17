"""Items described in several ways (feature sets, sensors, omics types): does CFA gain when its scoring systems see different
information? Two designs on the same splits and folds:
  pooled/  the usual project: the five phase-2 models on all inputs together
  views/   one scoring system per view: on each view the five models are scored out of fold and the best one on the training
           part is kept; CFA fuses the views
The bottom line: both designs against the best single model of the pooled design, on the same test items (paired bootstrap on
the main split, corrected resampled t-test over the splits)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
import pandas as pd

from . import metrics as M
from .core import search
from .models import FIVE_CLASSIFIERS, FIVE_REGRESSORS, LABEL, score_all
from .run import across_splits, compare, folds, index, run_project
from .metrics import pval


def view_scorer(Xv, y, task, metric, groups=None, picked=None):
    """A scorer for run_project: per view, the best of the five models on the training part (out of fold)."""
    names = FIVE_REGRESSORS if task == "regression" else FIVE_CLASSIFIERS
    k = int(y.max()) + 1 if task != "regression" else 2

    def scorer(tr, te, seed, cache):
        yA, yB = y[tr], y[te]
        F = folds(yA, task, None if groups is None else np.asarray(groups)[tr], seed=seed)
        A, B, secs, kept = [], [], {}, {}
        for v, X in Xv.items():
            SA, SB, s5 = score_all(names, X.iloc[tr].reset_index(drop=True), yA, F, X.iloc[te].reset_index(drop=True), task, k,
                                   cache=None if cache is None else Path(cache) / v, seed=seed, log=lambda _: None)
            R = search(SA, SB, yA, yB, task, metric, names, n=None, k=k)     # only the single models' training values are used
            j = int(np.argmax([m["choose_score"] * (1 if M.HIGHER[metric] else -1) for m in R["models"]]))
            kept[v] = names[j]
            A.append(SA[:, j]), B.append(SB[:, j])
            secs[v] = float(sum(s5.values()))
        if picked is not None:
            picked[int(seed)] = kept
        return np.stack(A, 1), np.stack(B, 1), list(Xv), secs
    return scorer


def two_designs(pid, title, Xv, y, task, metric, here, *, labels=None, groups=None, test_index=None, notes=(), **kw):
    """Xv: {view: DataFrame}. labels: {view: plain words}. kw: passed on to run_project (paper, published, reproduced, extra, ...)."""
    here, y, labels = Path(here), np.asarray(y), labels or {}
    k = int(y.max()) + 1 if task != "regression" else 2
    X = pd.concat([x.add_prefix(f"{v}_") for v, x in Xv.items()], axis=1)
    picked = {}
    P = run_project(pid, f"{title}, all inputs pooled (five models)", X, y, task, metric, here / "pooled", phase=2, groups=groups,
                    test_index=test_index, notes=notes, **kw)
    views = ", ".join(f"{v} ({x.shape[1]} inputs{': ' + labels[v] if v in labels else ''})" for v, x in Xv.items())
    V = run_project(pid, f"{title}, one model per view ({len(Xv)} views)", X, y, task, metric, here / "views", phase=1, groups=groups,
                    test_index=test_index, notes=[*notes, f"The views: {views}. On each view the best of the five models on the training part is kept."],
                    scorer=view_scorer(Xv, y, task, metric, groups, picked), **kw)

    def again(sub, n):
        z, R = np.load(here / sub / "arrays.npz"), json.loads((here / sub / "results.json").read_text())
        return search(z["SA"], z["SB"], z["yA"], z["yB"], task, metric, R["names"], n=n, k=k), z["yB"]
    SP, yB = again("pooled", None)
    SV, _ = again("views", 6)
    sign = 1.0 if M.HIGHER[metric] else -1.0
    preds = {"best_single": SP["_preds"]["best_single"]}
    rows = [("CFA over the five models, pooled inputs", "pooled_cfa", SP, "cfa"), ("Best single view model", "views_best_single", SV, "best_single"),
            ("CFA over the views", "views_cfa", SV, "cfa")]
    preds |= {key: S["_preds"][pick] for _, key, S, pick in rows if pick in S["_preds"]}
    cl = kw.get("cluster")                                         # whole blocks of test items, as in run_project's own bootstrap
    B = compare(yB, preds, metric, k, sign, cluster=None if cl is None else np.asarray(cl)[np.load(here / "pooled" / "arrays.npz")["test"]])
    val = {key: float(M.measure(metric, yB, o, M.ones(len(yB)), k)[0]) for key, o in preds.items()}
    b = SP["picks"]["best_single"]
    L = ["", "## The two designs against one benchmark", "",
         f"The benchmark is the best single model of the pooled design (all {X.shape[1]} inputs, chosen on the training part): "
         f"{LABEL.get(b['group'][0], b['group'][0])}, {M.NAMES[metric]} {b['test']:.4f} on the main split's test part.", "",
         f"| Main split | {M.NAMES[metric]} | Better than the benchmark by (95% CI) | Verdict |", "|---|---|---|---|"]
    L += [f"| {t}{' (' + S['picks'][pick]['group'][0] + ')' if pick == 'best_single' else ''} | {val[key]:.4f} | {sign * (val[key] - val['best_single']):+.4f} "
          f"[{B[key]['diff_vs_best_single'][0]:+.4f}, {B[key]['diff_vs_best_single'][1]:+.4f}] | {B[key]['verdict']} |" for t, key, S, pick in rows if key in val]
    C = {"main_split": {key: {"test": val[key], **B[key]} for key in val}, "picked": picked}
    if P.get("one_vs_many") and V.get("one_vs_many"):
        rp, rv = ({r["seed"]: r for r in R["one_vs_many"]["rows"]} for R in (P, V))
        seeds = sorted(set(rp) & set(rv))
        d = np.array([sign * (rv[s]["cfa"] - rp[s]["best_single"]) for s in seeds])
        T = across_splits(d, P["n_test"] / P["n_train"])
        C["across"] = {"seeds": seeds, "views_cfa_minus_pooled_best": d.tolist(), "mean": float(d.mean()), "ahead": int((d > 0).sum()), **T}
        L += ["", f"Over {len(seeds)} splits, CFA over the views minus the benchmark (+ = CFA better): mean {d.mean():+.4f}, ahead in {(d > 0).sum()} of "
              f"{len(seeds)}; corrected resampled t-test (Nadeau & Bengio 2003): t = {T['t']:.2f}, {pval(T['p'])}: {T['verdict']}."]
    if picked:
        L += ["", "Model kept per view on the main split: " + ", ".join(f"{labels.get(v, v)}: {m}" for v, m in picked[min(picked)].items()) + "."]
    (here / "comparison.json").write_text(json.dumps(C, indent=1))
    index(here, f"{pid}: {title}, pooled inputs or one model per view")
    with open(here / "RESULTS.md", "a") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L[4:]))
    return P, V, C

"""One project from data to results, in the order the steps run:

  1. split        one split: training part 80%, test part 20% (stratified; by group if items share a person or source),
                  or the data set's official split
  2. score        every model scores every training item out of fold (5 folds) and the test part once (fitted on all training)
  3. choose       on the training part only: chance level, eligible models, Xu et al.'s selection, every group of the selected
                  models x 6 combination types, the best single model (every model, score or rank form), CFA's choice
  4. test         every candidate is scored once on the test part
  5. compare      paired bootstrap of the test part (1,000 resamples): CFA's choice minus the best single model, 95% interval;
                  "beat" only when the interval is above zero, "no gain shown" when it holds zero
  6. extra splits small data sets (at most SMALL rows): steps 1-5 again on 10 more random splits; the one-split result and
                  the eleven-split results are both recorded, to show what a single split would have concluded
  7. report       results.json, RESULTS.md (plain words), figures/
Phases: 1 = the first ten projects (ten models, Xu et al.'s selection keeps six, 342 combinations); 2 = afterwards (five very
different models, selection by the knee of cognitive diversity only; all five kept as a reference).
Xu et al.'s own protocol (train / validation / test, choices on the validation part) is replicated on their data sets.
"""
from __future__ import annotations

import json
import time
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import (GroupKFold, GroupShuffleSplit, KFold, StratifiedGroupKFold, StratifiedKFold,
                                     train_test_split)

from . import figures, metrics as M
from .core import WEIGHTING, search
from .models import (CLASSIFIERS, FIVE_CLASSIFIERS, FIVE_REGRESSORS, KIND, LABEL, REGRESSORS, score_all,
                     score_holdout)
from .metrics import pval

NB = 1000
SMALL = 5000          # data sets with at most this many rows get 10 extra random splits,
SMALL_CLASS = 500     # and so do classification data sets with at most this many items in the rarest class
N_EXTRA = 10


def split(y, task, groups=None, test_size=0.2, seed=0):
    """Indices (train, test) of one split."""
    idx = np.arange(len(y))
    if groups is not None:                                    # whole groups (patients, recordings) on one side only
        if task != "regression":                              # and every class on both sides where the groups allow it
            return next(StratifiedGroupKFold(round(1 / test_size), shuffle=True, random_state=seed).split(idx, y, groups))
        return next(GroupShuffleSplit(1, test_size=test_size, random_state=seed).split(idx, y, groups))
    return train_test_split(idx, test_size=test_size, random_state=seed, stratify=None if task == "regression" else y)


def folds(y, task, groups=None, k=5, seed=0):
    idx = np.arange(len(y))
    if groups is not None:
        cv = StratifiedGroupKFold(k, shuffle=True, random_state=seed) if task != "regression" else GroupKFold(k)
        return list(cv.split(idx, y, groups))
    cv = KFold(k, shuffle=True, random_state=seed) if task == "regression" else StratifiedKFold(k, shuffle=True, random_state=seed)
    return list(cv.split(idx, y))


def bootstrap(yB, series: dict, metric, k, nb=NB, seed=0, cluster=None):
    """Paired bootstrap: the same resamples of the test part for every series. Returns {name: (nb,) values}. cluster: an id
    per test item; whole clusters (a person's comparisons, a match) are then drawn instead of single items."""
    rng = np.random.default_rng(seed)
    n = len(yB)
    inv = None if cluster is None else np.unique(cluster, return_inverse=True)[1]
    m = n if inv is None else inv.max() + 1
    chunk = int(np.clip(5e7 // n, 5, 100))
    out = {s: [] for s in series}
    for start in range(0, nb, chunk):
        W = np.stack([np.bincount(rng.integers(0, m, m), minlength=m) for _ in range(min(chunk, nb - start))]).astype(float)
        if inv is not None:
            W = W[:, inv]
        for s, o in series.items():
            out[s].append(M.measure(metric, yB, o, W, k))
    return {s: np.concatenate(v) for s, v in out.items()}


def ci(a):
    """95% percentile interval. Resamples where the measure is undefined (e.g. AUC of a resample with one class only, in a
    tiny test part) are left out."""
    a = np.asarray(a, float)
    if np.isnan(a).all():
        return [float("nan"), float("nan")]
    return [float(np.nanpercentile(a, 2.5)), float(np.nanpercentile(a, 97.5))]


def verdict(d):
    return "beat the best single model" if d[0] > 0 else "worse than the best single model" if d[1] < 0 else "no gain shown"


def compare(yB, preds, metric, k, sign, seed=0, cluster=None):
    """Bootstrap intervals of every pick and of its difference from the best single model (+ = better than it)."""
    B = bootstrap(yB, preds, metric, k, seed=seed, cluster=cluster)
    res = {}
    for name, v in B.items():
        d = ci(sign * (v - B["best_single"])) if name != "best_single" else None
        res[name] = {"ci": ci(v), "diff_vs_best_single": d, "verdict": None if d is None else verdict(d),
                     "left_out": int(np.isnan(v).sum())}             # resamples where the measure is undefined
    return res


def summarise(rows, a, b, up):
    d = np.array([(r[a] - r[b]) * (1 if up else -1) for r in rows])
    return {"n": len(rows), "a_better": int((d > 0).sum()), "ties": int((d == 0).sum()), "mean_diff": float(d.mean()),
            "sd_diff": float(d.std(ddof=1)) if len(d) > 1 else 0.0, "rows": rows}


def split_row(R, yB, metric, k, seed, cluster=None):
    """One split's answer: best single, CFA's choice, the difference and the verdict its own bootstrap would give."""
    b, c = R["picks"]["best_single"], R["picks"]["cfa"]
    bt = compare(yB, {key: R["_preds"][key] for key in ("best_single", "cfa")}, metric, k, R["_sign"], seed, cluster)["cfa"]
    return {"seed": seed, "best_single": b["test"], "best_single_model": f"{b['group'][0]} ({b['type']})", "cfa": c["test"],
            "cfa_choice": f"{c['type']} of {'+'.join(c['group'])}", "diff": float(R["_sign"] * (c["test"] - b["test"])),
            "ci": bt["diff_vs_best_single"], "verdict": bt["verdict"], "six": R["six"], "knee_rank": R["selection"]["knee_rank"],
            "n_pairs": R["selection"]["n_pairs"], "share_of_combos_better": float(np.mean([x["beats_best_single"] for x in R["combos"]])),
            "best_in_selection": b["group"][0] in R["six"]}


def other_splits(X, y, task, metric, names, seeds, n_select, groups, k, scorer=None, test_size=0.2, cluster=None):
    """Steps 1-5 on other random splits (no cache, no figures). A split where fewer than two models beat the no-skill
    level has nothing to combine: it is left out and its seed returned in the second list. scorer: see run_project."""
    rows, skipped = [], []
    for s in seeds:
        tr, te = split(y, task, groups, test_size, seed=s)
        gA = None if groups is None else np.asarray(groups)[tr]
        if scorer is not None:
            SA, SB, names, _ = scorer(tr, te, s, None)
        else:
            XA, XB = X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True)
            SA, SB, _ = score_all(names, XA, y[tr], folds(y[tr], task, gA, seed=s), XB, task, k, seed=s, log=lambda _: None)
        S = search(SA, SB, y[tr], y[te], task, metric, names, n=n_select, k=k)
        if "cfa" in S["picks"]:
            rows.append(split_row(S, y[te], metric, k, s, None if cluster is None else cluster[te]))
        else:
            skipped.append(int(s))
    return rows, skipped


def across_splits(d, ratio):
    """Corrected resampled t-test (Nadeau & Bengio 2003, Machine Learning 52:239-281) of the mean difference over J random
    splits: the variance is inflated by n_test / n_train because the splits share rows. Two-sided, alpha 0.05."""
    from scipy import stats
    J, sd = len(d), float(np.std(d, ddof=1))
    if sd == 0:
        return {"t": 0.0, "p": 1.0, "verdict": "no gain shown"}
    t = float(np.mean(d) / np.sqrt((1 / J + ratio) * sd ** 2))
    p = float(2 * stats.t.sf(abs(t), J - 1))
    return {"t": t, "p": p, "verdict": ("beat the best single model" if t > 0 else "worse than the best single model") if p < 0.05 else "no gain shown"}


def one_vs_many(rows, ratio):
    """The main split's answer next to the answer of all splits (the record that justifies extra splits).
    ratio = n_test / n_train of one split (for the corrected t-test)."""
    d = np.array([r["diff"] for r in rows])
    v = [r["verdict"] for r in rows]
    rng = lambda key: [float(min(r[key] for r in rows)), float(max(r[key] for r in rows))]
    return {"n": len(rows), "one": rows[0], "cfa_ahead": int((d > 0).sum()), "ties": int((d == 0).sum()), "cfa_behind": int((d < 0).sum()),
            "mean_diff": float(d.mean()), "sd_diff": float(d.std(ddof=1)), "diff_range": [float(d.min()), float(d.max())],
            "best_single_range": rng("best_single"), "cfa_range": rng("cfa"),
            "best_single_mean": float(np.mean([r["best_single"] for r in rows])), "cfa_mean": float(np.mean([r["cfa"] for r in rows])),
            "verdicts": {x: v.count(x) for x in ("beat the best single model", "no gain shown", "worse than the best single model")},
            "mean_ci_width": float(np.mean([r["ci"][1] - r["ci"][0] for r in rows])),
            "best_in_selection": int(sum(r.get("best_in_selection", False) for r in rows)),
            "across": across_splits(d, ratio), "rows": rows}


def xu_protocol(X, y, task, metric, names, seeds, n_select=5, k=2, sizes=(0.70, 0.15, 0.15)):
    """Xu et al.'s protocol: stratified train / validation / test (70/15/15); each model fitted once on the training part;
    min-max scales, ranks, cognitive diversity, performance and the selection of five made on the validation part; every
    combination scored on the test part. Their tables report the best selected model and the best combination as found on
    the test part; the honest versions (chosen on the validation part) are kept too."""
    rows = []
    for s in seeds:
        idx = np.arange(len(y))
        strat = None if task == "regression" else y
        tr, rest = train_test_split(idx, train_size=sizes[0], random_state=s, stratify=strat)
        va, te = train_test_split(rest, test_size=sizes[2] / (sizes[1] + sizes[2]), random_state=s,
                                  stratify=None if strat is None else y[rest])
        SV, ST = score_holdout(names, X.iloc[tr], y[tr], [X.iloc[va], X.iloc[te]], task, k, seed=s)
        R = search(SV, ST, y[va], y[te], task, metric, names, n=n_select, k=k)
        five = [names.index(m) for m in R["six"]]
        sel = max((R["models"][j] for j in five), key=lambda d: d["test_score"] * (1 if M.HIGHER[metric] else -1))
        o = R["optimistic"]["best_combination"]
        rows.append({"seed": s, "n_train": len(tr), "n_val": len(va), "n_test": len(te),
                     "best_selected_single_on_test": sel["test_score"], "best_selected_single": sel["model"],
                     "best_combination_on_test": o["test"], "best_combination": f"{o['type']} of {'+'.join(o['group'])}",
                     "best_single_chosen_on_val": R["picks"]["best_single"]["test"], "cfa_chosen_on_val": R["picks"]["cfa"]["test"],
                     "five": R["six"], "n_combinations": len(R["combos"])})
    up = M.HIGHER[metric]
    keys = ["best_selected_single_on_test", "best_combination_on_test", "best_single_chosen_on_val", "cfa_chosen_on_val"]
    return {"mean": {key: float(np.mean([r[key] for r in rows])) for key in keys},
            "sd": {key: float(np.std([r[key] for r in rows], ddof=1)) for key in keys},
            "range_best_combination_on_test": [min(r["best_combination_on_test"] for r in rows), max(r["best_combination_on_test"] for r in rows)],
            "on_test": summarise(rows, "best_combination_on_test", "best_selected_single_on_test", up),
            "honest": summarise(rows, "cfa_chosen_on_val", "best_single_chosen_on_val", up), "rows": rows}


def run_project(pid, title, X: pd.DataFrame, y, task, metric, outdir: Path, *, phase=1, extra=(), groups=None, test_index=None,
                models=None, seed=0, class_names=None, paper=None, published=None, reproduced=None, notes=(), repeats=None,
                xu_repeats=0, split_label=None, scorer=None, ready=None, test_size=0.2, cluster=None, why_splits=None):
    """Run one project. y: 0/1 (binary), 0..k-1 (multiclass) or numbers (regression). test_index: official test rows.
    phase: 1 (ten models, six kept) or 2 (five very different models, knee only). extra: further measures, each a separate
    run of steps 3-5. published: the paper's numbers {label: value}. reproduced: our numbers under the paper's own set-up
    {label: value}. repeats: extra random splits (default: N_EXTRA for at most SMALL rows, else none; never with an
    official split). xu_repeats: splits for Xu et al.'s protocol. scorer: when the scoring systems are not the usual models
    on X (one model per view, or ready-made scores), a function (train rows, test rows, seed, cache folder or None) ->
    (SA, SB, names, seconds) with SA scored out of fold on the training rows, SB on the test rows, and seconds the run time
    of each scoring system {name: seconds}. ready: X's columns are themselves the scoring systems, ready-made, higher = more
    positive (multiclass: columns (system, class)); a sentence that says where they come from. Nothing is trained: the
    training part only serves to choose. test_size: the test part's share. cluster: an id per row; the bootstrap then draws
    whole clusters. why_splits: why there are extra splits, when it is not the small-data rule."""
    t0 = time.time()
    outdir = Path(outdir)
    (outdir / "figures").mkdir(parents=True, exist_ok=True)
    y = np.asarray(y)
    k = int(y.max()) + 1 if task != "regression" else 2
    five = phase == 2
    names = list(models or ((FIVE_REGRESSORS if task == "regression" else FIVE_CLASSIFIERS) if five
                            else (REGRESSORS if task == "regression" else CLASSIFIERS)))
    n_select = None if five else 6
    if ready:
        multi = isinstance(X.columns, pd.MultiIndex)
        names = list(dict.fromkeys(X.columns.get_level_values(0)))
        V = X.to_numpy(float).reshape(len(X), len(names), k) if multi else X.to_numpy(float)
        scorer = lambda a, b, s, cache: (V[a], V[b], names, dict.fromkeys(names, 0.0))
    cluster = None if cluster is None else np.asarray(cluster)
    if repeats is None:
        small = len(y) <= SMALL or (task != "regression" and np.bincount(y).min() <= SMALL_CLASS)
        repeats = N_EXTRA if small and test_index is None else 0
    # 1. split
    if test_index is not None:
        te = np.asarray(test_index)
        tr = np.setdiff1d(np.arange(len(y)), te)
    else:
        tr, te = split(y, task, groups, test_size, seed=seed)
    cB = None if cluster is None else cluster[te]
    XA, XB, yA, yB = X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True), y[tr], y[te]
    gA = None if groups is None else np.asarray(groups)[tr]
    print(f"{pid}: {len(tr):,} training and {len(te):,} test items, {X.shape[1]} inputs, task {task}, measure {metric}, phase {phase}")
    # 2. score
    if scorer is not None:
        SA, SB, names, secs = scorer(tr, te, seed, outdir / "cache")
        assert isinstance(secs, dict) and set(secs) == set(names), "a scorer returns the run time of each system, {name: seconds}"
    else:
        SA, SB, secs = score_all(names, XA, yA, folds(yA, task, gA, seed=seed), XB, task, k, cache=outdir / "cache", seed=seed)
    # 3-4. choose on the training part, test once
    R = search(SA, SB, yA, yB, task, metric, names, n=n_select, k=k)
    possible = "cfa" in R["picks"]                                 # CFA needs two models that beat the no-skill level
    main_row = split_row(R, yB, metric, k, seed, cB) if possible else None
    if not possible:
        repeats = 0
    preds, rsc_six, sign = R.pop("_preds"), R.pop("_rsc"), R.pop("_sign")
    # 5. compare
    R["bootstrap"] = compare(yB, preds, metric, k, sign, seed, cB)
    if five:                                                       # reference: all five models, no selection
        A = search(SA, SB, yA, yB, task, metric, names, n=len(names), k=k)
    if five and "cfa" in A["picks"]:
        bt = compare(yB, {key: A["_preds"][key] for key in ("best_single", "cfa")}, metric, k, A["_sign"], seed, cB)["cfa"]
        R["all_models"] = {"six": A["six"], "cfa": A["picks"]["cfa"], "n_combos": len(A["combos"]),
                           "diff_vs_best_single": bt["diff_vs_best_single"], "verdict": bt["verdict"],
                           "combos_better": int(sum(x["beats_best_single"] for x in A["combos"]))}
    R["extra"] = {}
    for em in extra:
        E = search(SA, SB, yA, yB, task, em, names, n=n_select, k=k)
        if "cfa" not in E["picks"]:
            R["extra"][em] = {"best_single": E["picks"]["best_single"], "cfa": None, "six": E["six"], "diff_vs_best_single": None,
                              "verdict": "CFA not possible (fewer than two models beat no skill)", "optimistic": E["optimistic"]}
            continue
        bt = compare(yB, {key: E["_preds"][key] for key in ("best_single", "cfa")}, em, k, E["_sign"], seed, cB)
        R["extra"][em] = {"best_single": E["picks"]["best_single"], "cfa": E["picks"]["cfa"], "six": E["six"],
                          "diff_vs_best_single": bt["cfa"]["diff_vs_best_single"], "verdict": bt["cfa"]["verdict"],
                          "optimistic": E["optimistic"]}
    # 6. extra splits (small data sets)
    if repeats:
        print(f"  {repeats} extra splits ...")
        rows, skipped = other_splits(X, y, task, metric, names, range(seed + 1, seed + 1 + repeats), n_select, groups, k, scorer, test_size, cluster)
        R["one_vs_many"] = one_vs_many([main_row] + rows, len(te) / len(tr))
        R["one_vs_many"]["skipped_seeds"] = skipped
    if xu_repeats:
        print(f"  Xu et al.'s protocol, {xu_repeats} splits ...")
        R["xu_protocol"] = xu_protocol(X, y, task, metric, names, range(xu_repeats), k=k)
    R.update({"id": pid, "title": title, "phase": "ready-made" if ready else phase, "n_rows": int(len(y)), "n_train": int(len(tr)), "n_test": int(len(te)),
              "n_inputs": len(names) if ready else int(X.shape[1]), "k": k, "seconds": secs, "class_names": class_names, "paper": paper,
              "published": published or {}, "reproduced": reproduced or {}, "notes": list(notes),
              "protocol": {"official_split": test_index is not None, "split_label": split_label, "extra_splits": repeats, "ready": ready, "test_size": test_size, "clusters": None if cluster is None else int(len(np.unique(cB))),
                           "small_rule": why_splits or f"small data set: at most {SMALL:,} rows, or at most {SMALL_CLASS} items in the rarest class",
                           "selection": "knee only" if five else "Xu et al., six kept", "models": names, "n_select": n_select},
              "run_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "minutes": round((time.time() - t0) / 60, 2)})
    # 7. report
    (outdir / "results.json").write_text(json.dumps(R, indent=1))
    np.savez_compressed(outdir / "arrays.npz", SA=SA, SB=SB, yA=yA, yB=yB, train=tr, test=te, rsc_six=rsc_six)
    if possible:
        figures.combos(R, f"{pid} {title}", outdir / "figures" / "combos.png")
        figures.rsc(R, rsc_six, f"{pid}: rank-score functions of the selected models", outdir / "figures" / "rsc.png")
        figures.knee(R["selection"], f"{pid}: cognitive diversity of every pair (Xu et al.'s selection)", outdir / "figures" / "knee.png")
        figures.cd_grid(R, f"{pid}: cognitive diversity", outdir / "figures" / "cd.png")
    if R.get("one_vs_many"):
        figures.splits(R, f"{pid}: one split or {R['one_vs_many']['n']}", outdir / "figures" / "splits.png")
    (outdir / "RESULTS.md").write_text(report(R))
    print(f"done in {R['minutes']} min: {verdict_line(R)}")
    return R


# ------------------------------------------------------------------------------------------------ plain-words report
def lab(m):
    return LABEL.get(m, m)


def form(p):
    return {"ASC": "score form", "ARC": "rank form"}.get(p["type"], p["type"])


def f4(v):
    return f"{v:.4f}"


def verdict_line(R):
    b, c = R["picks"]["best_single"], R["picks"].get("cfa")
    if not c:
        return (f"CFA not possible: fewer than two models beat the no-skill level; best single {b['group'][0]} ({form(b)}) "
                f"{b['test']:.4f}, no skill {R.get('chance_test', float('nan')):.4f}")
    d = R["bootstrap"]["cfa"]["diff_vs_best_single"]
    line = (f"CFA {c['type']} of {c['letters']} {c['test']:.4f} vs best single {b['group'][0]} ({form(b)}) {b['test']:.4f}; "
            f"difference 95% CI [{d[0]:+.4f}, {d[1]:+.4f}]: {R['bootstrap']['cfa']['verdict']}")
    if R.get("one_vs_many"):
        o = R["one_vs_many"]
        line += f"; over {o['n']} splits CFA ahead in {o['cfa_ahead']}, mean {o['mean_diff']:+.4f}"
    return line


def report(R):
    met = M.NAMES[R["metric"]]
    up = M.HIGHER[R["metric"]]
    b, c = R["picks"]["best_single"], R["picks"].get("cfa")
    sel = R["selection"]
    five, ready, unit = R.get("phase") == 2, R["protocol"].get("ready"), R["protocol"].get("unit")
    O = R.get("one_vs_many")
    L = [f"# {R['id']}: {R['title']}", "",
         f"Run {R['run_at']} ({R['minutes']} min). {R['n_rows']:,} rows. Measure: {met} ({'higher' if up else 'lower'} is better). "
         + (f"{len(R['names'])} ready-made scoring systems." if ready else f"Phase {R['phase']}: "
            + ("five very different models, selection by the knee of cognitive diversity only." if five
               else "ten models, Xu et al.'s selection keeps six.")), ""]
    if R.get("paper"):
        L += [f"Paper to compare with: {R['paper']}", ""]
    choose = (f"Chance level of {met}: {R['chance_choose']:.4f}; {len(sel['eligible'])} of {len(R['names'])} models beat it. "
              f"Cognitive diversity of the {sel['n_pairs']} pairs, sorted: the knee is at pair {sel['knee_rank']} of {sel['n_pairs']}; "
              f"{len(sel['candidates'])} candidates; kept ({sel['how']}): " + ", ".join(f"{R['letters'][m]} = {lab(m)}" for m in R["six"]) + ". "
              f"The best single model ({lab(b['group'][0])}) is {'among them' if b['group'][0] in R['six'] else '**not** among them'}.")
    L += ["## What was done, in order", "",
          "1. **Split.** " + ((R["protocol"].get("split_label") or "The data set's official split") + ": " if R["protocol"]["official_split"]
                              else "One random split (seed 0): ")
          + (f"{R['n_train']:,} training and {R['n_test']:,} test {unit}; none is divided." if unit else
             f"{R['n_train']:,} training items and {R['n_test']:,} test items" + ("." if ready else f" ({R['n_inputs']} inputs).")),
          "2. **Score.** " + (f"{ready} Nothing is trained: the training part only serves to choose."
                              + (f" Scales, ranks and the measure are computed inside each of the {unit}, then averaged." if unit else "")
                              if ready else f"{len(R['names'])} models scored every training item out of fold (5 folds: each item by "
                              "models that did not learn it) and the test part once (models refitted on the whole training part)."),
          f"3. **Choose (training part only).** {choose}",
          f"   Every group of two or more of them x 6 types = {len(R['combos'])} combinations. The best single model and CFA's "
          "choice are the best on the training part's out-of-fold scores.",
          "4. **Test.** Every candidate scored once on the test part.",
          f"5. **Compare.** Paired bootstrap of the test part ({NB:,} resamples"
          + (f" of its {R['protocol']['clusters']:,} groups of items that belong together)." if R["protocol"].get("clusters") else ").")
          + (f" {R['bootstrap']['cfa']['left_out']:,} resamples miss a class, so the measure is undefined there; the "
             "intervals use the rest." if R.get("bootstrap", {}).get("cfa", {}).get("left_out") else "")]
    if O:
        rule = R["protocol"]["small_rule"]
        L.append(f"6. **Extra splits** ({rule if R['protocol'].get('test_size') else 'small data set: ' + rule}). Steps 1-5 repeated on {O['n'] - 1} more random "
                 f"splits (seeds 1-{O['n'] - 1}). The one-split result and the {O['n']}-split results are both recorded below "
                 "(\"One split or eleven\"), to show what a single split would have concluded.")
    if R.get("xu_protocol"):
        L.append(f"{7 if O else 6}. **Xu et al.'s protocol** replicated on {len(R['xu_protocol']['rows'])} random 70/15/15 splits (below).")
    L.append("")
    if c:
        d = R["bootstrap"]["cfa"]["diff_vs_best_single"]
        o = R["optimistic"]
        L += ["## Answer" + (" (main split)" if O else ""), "",
              f"- Best single model (chosen on training): **{lab(b['group'][0])}** ({form(b)}): training {b['choose']:.4f}, test **{b['test']:.4f}**.",
              f"- CFA's choice (chosen on training): **{c['type']} of {c['letters']}** ({', '.join(lab(m) for m in c['group'])}): "
              f"training {c['choose']:.4f}, test **{c['test']:.4f}**.",
              *([f"- No skill on the test part ({'random scores' if unit else 'the training median' if R['metric'] == 'mae' else 'the training mean' if R['task'] == 'regression' else 'the training class shares'}): "
                 f"{R['chance_test']:.4f}."] if R.get("chance_test") is not None and R.get("task") else []),
              f"- Test difference, CFA minus best single (+ = CFA better): 95% interval [{d[0]:+.4f}, {d[1]:+.4f}]: "
              f"**{R['bootstrap']['cfa']['verdict']}**.",
              f"- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single "
              f"{o['best_single']['test']:.4f} ({lab(o['best_single']['group'][0])}), best combination {o['best_combination']['test']:.4f} "
              f"({o['best_combination']['type']} of {o['best_combination']['letters']})."]
        if O:
            A_ = O["across"]
            L.append(f"- Over all {O['n']} splits: CFA's choice ahead in **{O['cfa_ahead']}**, tied in {O['ties']}, behind in {O['cfa_behind']}; "
                     f"mean difference **{O['mean_diff']:+.4f}** (sd {O['sd_diff']:.4f}); corrected resampled t-test (Nadeau & Bengio "
                     f"2003): t = {A_['t']:.2f}, {pval(A_['p'])}: **{A_['verdict']}**.")
        if five and R.get("all_models"):
            A = R["all_models"]
            L.append(f"- Reference without the selection (all {len(A['six'])} models, {A['n_combos']} combinations): CFA's choice "
                     f"{A['cfa']['type']} of {'+'.join(A['cfa']['group'])}, test {A['cfa']['test']:.4f}; difference [{A['diff_vs_best_single'][0]:+.4f}, "
                     f"{A['diff_vs_best_single'][1]:+.4f}]: {A['verdict']}.")
        cb = [x for x in R["combos"] if x["beats_best_single"]]
        pos = [x for x in R["combos"] if x["beats_each_member"]]
        L += ["", f"On the test part, {len(cb)} of {len(R['combos'])} combinations score better than the best single model, and "
              f"{len(pos)} beat every one of their own members (positive cases).", "",
              "| Weighting | score combinations better than the best single | rank combinations better than the best single |", "|---|---|---|"]
        for name, sm, rm in WEIGHTING:
            ns = sum(x["beats_best_single"] for x in R["combos"] if x["type"] == sm)
            nr = sum(x["beats_best_single"] for x in R["combos"] if x["type"] == rm)
            tot = sum(x["type"] == sm for x in R["combos"])
            L.append(f"| {name} | {ns} of {tot} | {nr} of {tot} |")
    else:
        ok = [x["model"] for x in R["models"] if x["eligible"]]
        L += ["## Answer", "",
              f"- **CFA not possible.** Only {len(ok)} of {len(R['models'])} models beat the no-skill level of {met} on the training "
              f"part ({R['chance_choose']:.4f})" + (f": {', '.join(lab(m) for m in ok)}" if ok else "") + ". CFA needs at least two "
              "models with skill, so there is nothing to combine, and no extra splits were run.",
              f"- Best single model (chosen on training): {lab(b['group'][0])} ({form(b)}): training {b['choose']:.4f}, test {b['test']:.4f}.",
              *([f"- No skill on the test part ({'the training median' if R.get('metric') == 'mae' else 'the training mean' if R.get('task') == 'regression' else 'the training class shares'}): "
                 f"{R['chance_test']:.4f}."] if R.get("chance_test") is not None else [])]
    if O:
        one = O["one"]
        vs = O["verdicts"]
        L += ["", f"## One split or {O['n']}", "",
              "The same procedure, run on other random splits of the same rows.", "",
              f"| | One split (seed 0, the main result) | All {O['n']} splits |", "|---|---|---|",
              f"| Best single model, test | {f4(one['best_single'])} ({one['best_single_model']}) | mean {f4(O['best_single_mean'])}, "
              f"range {f4(O['best_single_range'][0])} to {f4(O['best_single_range'][1])} |",
              f"| CFA's choice, test | {f4(one['cfa'])} ({one['cfa_choice']}) | mean {f4(O['cfa_mean'])}, range {f4(O['cfa_range'][0])} to {f4(O['cfa_range'][1])} |",
              f"| CFA minus best single | {one['diff']:+.4f}, 95% CI [{one['ci'][0]:+.4f}, {one['ci'][1]:+.4f}] | mean {O['mean_diff']:+.4f}, "
              f"sd {O['sd_diff']:.4f}, range {O['diff_range'][0]:+.4f} to {O['diff_range'][1]:+.4f} |",
              f"| Verdict | {one['verdict']} | CFA ahead in {O['cfa_ahead']}, tied in {O['ties']}, behind in {O['cfa_behind']} |",
              f"| What each split's own bootstrap would conclude | {one['verdict']} | beat: {vs['beat the best single model']}, "
              f"no gain shown: {vs['no gain shown']}, worse: {vs['worse than the best single model']} |",
              f"| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = {O['across']['t']:.2f}, "
              f"{pval(O['across']['p'])}: {O['across']['verdict']} |", "",
              f"Between splits the best single model's test {met} moved over {O['best_single_range'][1] - O['best_single_range'][0]:.4f} "
              f"and the difference over {O['diff_range'][1] - O['diff_range'][0]:.4f} (one split's 95% interval is "
              f"{O['mean_ci_width']:.4f} wide on average). The best single model was among the selected models in "
              f"{O['best_in_selection']} of {O['n']} splits." + (f" Left out: seed(s) {', '.join(map(str, O['skipped_seeds']))}, where "
              "fewer than two models beat the no-skill level (nothing to combine)." if O.get("skipped_seeds") else ""), "",
              "| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |",
              "|---|---|---|---|---|---|---|---|---|"]
        for r in O["rows"]:
            L.append(f"| {r['seed']} | {r['best_single_model']}: {f4(r['best_single'])} | {'yes' if r.get('best_in_selection') else 'no'} | {r['cfa_choice']} | {f4(r['cfa'])} | "
                     f"{r['diff']:+.4f} [{r['ci'][0]:+.4f}, {r['ci'][1]:+.4f}] | {r['verdict']} | {r['knee_rank']} of {r['n_pairs']} | "
                     f"{100 * r['share_of_combos_better']:.0f}% |")
    if R.get("published") or R.get("reproduced"):
        L += ["", "## Beside the paper's numbers", "", "| | Value |", "|---|---|"]
        L += [f"| {key} | {val} |" for key, val in R.get("published", {}).items()]
        L += [f"| Reproduced here: {key} | {val} |" for key, val in R.get("reproduced", {}).items()]
        if c:
            L += [f"| Ours: best single, chosen on training (test part) | {b['test']:.4f} |", f"| Ours: CFA's choice, chosen on training (test part) | {c['test']:.4f} |"]
            if O:
                L += [f"| Ours over {O['n']} splits: best single, mean | {O['best_single_mean']:.4f} |", f"| Ours over {O['n']} splits: CFA's choice, mean | {O['cfa_mean']:.4f} |"]
    if R.get("xu_protocol"):
        X = R["xu_protocol"]
        n = len(X["rows"])
        mean, sd = X["mean"], X["sd"]
        L += ["", f"## Xu et al.'s protocol with our classical models ({n} random 70/15/15 splits)", "",
              "Each model fitted once on 70%; scales, ranks, cognitive diversity, performance and the five selected models from the 15% "
              f"validation part; the {X['rows'][0]['n_combinations']} combinations scored on the 15% test part ({X['rows'][0]['n_test']} items).", "",
              f"| | mean {met} (sd) |", "|---|---|",
              f"| Best of the five selected models, found on the test part | {mean['best_selected_single_on_test']:.4f} ({sd['best_selected_single_on_test']:.4f}) |",
              f"| Best of the combinations, found on the test part | {mean['best_combination_on_test']:.4f} ({sd['best_combination_on_test']:.4f}) |",
              f"| Best single model chosen on the validation part | {mean['best_single_chosen_on_val']:.4f} ({sd['best_single_chosen_on_val']:.4f}) |",
              f"| CFA's combination chosen on the validation part | {mean['cfa_chosen_on_val']:.4f} ({sd['cfa_chosen_on_val']:.4f}) |", "",
              f"Found on the test part, the best combination beat the best selected model in {X['on_test']['a_better']} of {n} splits "
              f"(mean gain {X['on_test']['mean_diff']:+.4f}). Chosen honestly on the validation part, CFA's combination beat the "
              f"best single model in {X['honest']['a_better']} of {n} splits (mean gain {X['honest']['mean_diff']:+.4f}, sd "
              f"{X['honest']['sd_diff']:.4f}). The best combination found on the test part ranged from "
              f"{X['range_best_combination_on_test'][0]:.4f} to {X['range_best_combination_on_test'][1]:.4f} across splits. "
              f"The first comparison favours the combinations: {X['rows'][0]['n_combinations']} tries against 5."]
    if c:
        L += ["", "## Best of each kind (chosen on training, scored on test)", "",
              "| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |", "|---|---|---|---|---|---|"]
        for name, p in R["picks"].items():
            bt = R["bootstrap"][name]
            diff = bt["diff_vs_best_single"]
            L.append(f"| {name} | {p['type']} of {', '.join(p['group'])} | {p['choose']:.4f} | {p['test']:.4f} | "
                     f"[{bt['ci'][0]:.4f}, {bt['ci'][1]:.4f}] | " + (f"[{diff[0]:+.4f}, {diff[1]:+.4f}] {bt['verdict']}" if diff else "-") + " |")
    L += ["", "## Every model", "", f"The {met} of each system's own scores, on each part." if ready else
          f"Training = out-of-fold {met}; test = the refitted model on the test part.", "",
          "| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |",
          "|---|---|---|---|---|---|---|---|---|"]
    for s in R["models"]:
        m = s["model"]
        L.append(f"| {lab(m)} | {KIND.get(m, '')} | {s['choose_score']:.4f} | {s['choose_rank']:.4f} | {s['test_score']:.4f} | "
                 f"{s['test_rank']:.4f} | {'yes' if s['eligible'] else 'no'} | {R['letters'].get(m, '')} | {R['seconds'].get(m, 0):.1f} |")
    if R.get("extra"):
        L += ["", "## Other measures", "", "Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).", "",
              "| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |", "|---|---|---|---|---|"]
        for em, e in R["extra"].items():
            bs, cf, d = e["best_single"], e["cfa"], e["diff_vs_best_single"]
            if not cf:
                L.append(f"| {M.NAMES[em]} | {', '.join(e['six']) or '-'} | {bs['group'][0]} ({bs['type']}): {bs['test']:.4f} | - | {e['verdict']} |")
                continue
            L.append(f"| {M.NAMES[em]} | {', '.join(e['six'])} | {bs['group'][0]} ({bs['type']}): {bs['test']:.4f} | "
                     f"{cf['type']} of {'+'.join(cf['group'])}: {cf['test']:.4f} | [{d[0]:+.4f}, {d[1]:+.4f}] {e['verdict']} |")
    L += ["", "## Pairs of the selected models", "", "| Pair | Models | CD | Best type (training) | Gain over the better member (test) |", "|---|---|---|---|---|"]
    for p in sorted(R["pairs"], key=lambda p: -p["cd"]):
        L.append(f"| {p['pair']} | {', '.join(p['models'])} | {p['cd']:.4f} | {p['type']} | {p['gain_over_better_member']:+.4f} |")
    for sec in R.get("sections", []):                            # added by a project script, e.g. a multi-step chain
        L += ["", f"## {sec['title']}", ""] + sec["lines"]
    if R.get("notes"):
        L += ["", "## Notes", ""] + [f"- {n}" for n in R["notes"]]
    figs = "figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png"
    L += ["", "Figures: " + figs + (", figures/splits.png (one split or eleven)." if O else "."), ""] if c else [""]
    return "\n".join(L)


def rewrite(R, outdir):
    """Write results.json and RESULTS.md again after a project script adds to R (e.g. a paper's own measure)."""
    outdir = Path(outdir)
    (outdir / "results.json").write_text(json.dumps(R, indent=1))
    (outdir / "RESULTS.md").write_text(report(R))


def index(outdir, title):
    """RESULTS.md for a project with one sub-folder per data set: a table of the sub-results, linked."""
    outdir = Path(outdir)
    L = [f"# {title}", "", "One run per data set; each sub-folder has its own RESULTS.md.", "",
         "| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |",
         "|---|---|---|---|---|---|---|---|---|"]
    for f in sorted(outdir.glob("*/results.json")):
        R = json.loads(f.read_text())
        b, c, O = R["picks"]["best_single"], R["picks"].get("cfa"), R.get("one_vs_many")
        if c is None:                                            # fewer than two models beat the no-skill level
            L.append(f"| [{f.parent.name}]({f.parent.name}/RESULTS.md) {R['title']} | {R['n_rows']:,} | {M.NAMES[R['metric']]} | - | "
                     f"{lab(b['group'][0])} {b['test']:.4f} | - | - | CFA not possible | - |")
            continue
        bt = R["bootstrap"]["cfa"]
        L.append(f"| [{f.parent.name}]({f.parent.name}/RESULTS.md) {R['title']} | {R['n_rows']:,} | {M.NAMES[R['metric']]} | "
                 f"{R['selection']['knee_rank']} of {R['selection']['n_pairs']} | {lab(b['group'][0])} {b['test']:.4f} | "
                 f"{c['type']} of {'+'.join(c['group'])} {c['test']:.4f} | [{bt['diff_vs_best_single'][0]:+.4f}, "
                 f"{bt['diff_vs_best_single'][1]:+.4f}] | {bt['verdict']} | "
                 + (f"{O['cfa_ahead']} of {O['n']} |" if O else "one split only |"))
    (outdir / "RESULTS.md").write_text("\n".join(L) + "\n")

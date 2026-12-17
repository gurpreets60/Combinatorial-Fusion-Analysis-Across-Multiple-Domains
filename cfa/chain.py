"""Multi-step projects (MS-*): a chain of ordinary CFA projects on one split, where every step after the first also gets
the earlier steps' scores as inputs. In run order:

  1. split       once, on the first step's answer (stratified; whole groups on one side when items share a source), or
                 an official split; every step uses the same test items
  2. step 1      an ordinary phase-2 project: five very different models, knee selection, CFA's choice and the best
                 single model both chosen on the training part, then tested once
  3. pass on     the score of step 1's choice becomes an input of the later steps: on the training part its out-of-fold
                 score (no item's score comes from models that saw that item), on the test part the score of the models
                 refit on the whole training part (stacked generalisation: Wolpert 1992, Neural Networks 5(2), 241-259)
  4. step 2 ...  ordinary projects with these extra inputs (a step may use only some items, e.g. the failures)
  5. end to end  the whole chain is run twice: once passing CFA's choice on at every step, once passing the best single
                 model on; at every step the answer of the first chain's CFA choice is compared with the answer of the
                 second chain's best single model on the test part (paired bootstrap, 1,000 resamples)
Small data sets (step 1 has at most SMALL rows, or at most SMALL_CLASS items in its rarest class) repeat 1-5 on 10 more
random splits; the one-split and the eleven-split answers are both recorded, as in single-step projects.
Every step has its own folder and RESULTS.md (from the chain that passes CFA's choice on); the chain's RESULTS.md and
chain.json sum up the steps and the end-to-end comparison."""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import pandas as pd

from . import figures, metrics as M
from .core import refuse, search
from .models import FIVE_CLASSIFIERS, FIVE_REGRESSORS, LABEL, score_all
from .run import (N_EXTRA, NB, SMALL, SMALL_CLASS, across_splits, compare, folds, one_vs_many, rewrite, run_project, split,
                  split_row)
from .metrics import pval

WHO = {"cfa": "CFA", "best_single": "single"}


def passed_on(step, z, pick):
    """A step's passed-on score as named input columns: one for a binary or regression step, one per class otherwise."""
    tag = f"{step['name']} score ({WHO[pick]})"
    if z.ndim == 1:
        return {tag: z}
    labels = step.get("class_names") or [str(c) for c in range(z.shape[1])]
    return {f"{tag}: {c}": z[:, j] for j, c in enumerate(labels)}


def step_data(X, F, step, te):
    """A step's rows, inputs (X plus the scores passed on so far), answers, and the positions of its test items."""
    idx = np.arange(len(X)) if step.get("rows") is None else np.flatnonzero(step["rows"])
    X0 = X.reset_index(drop=True)
    Xs = (pd.concat([X0, pd.DataFrame(F, index=X0.index)], axis=1) if F else X0).iloc[idx].reset_index(drop=True)  # one concat:
    # adding columns one at a time fragments a wide frame (pandas PerformanceWarning); the column order is the same
    return idx, Xs, np.asarray(step["y"])[idx], np.flatnonzero(np.isin(idx, te))


def chain_pass(X, steps, groups, te, seed, pick, root):
    """The whole chain on one split, without reports. pick: what each step passes on ('cfa' or 'best_single'; a step where
    CFA is not possible passes its best single model on). Returns every step's search result and the passed-on columns."""
    F, out = {}, []
    for st in steps:
        use = st.get("uses")                                      # the earlier steps whose scores this step gets (default all)
        Fi = F if use is None else {c: v for c, v in F.items() if c.split(" score")[0] in use}
        idx, Xs, ys, te_s = step_data(X, Fi, st, te)
        tr_s = np.setdiff1d(np.arange(len(idx)), te_s)
        task = st["task"]
        k = int(ys.max()) + 1 if task != "regression" else 2
        names = list(FIVE_REGRESSORS if task == "regression" else FIVE_CLASSIFIERS)
        gA = None if groups is None else np.asarray(groups)[idx][tr_s]
        SA, SB, _ = score_all(names, Xs.iloc[tr_s].reset_index(drop=True), ys[tr_s], folds(ys[tr_s], task, gA, seed=seed),
                              Xs.iloc[te_s].reset_index(drop=True), task, k, cache=root / st["name"] / "cache", seed=seed,
                              log=lambda _: None)
        R = search(SA, SB, ys[tr_s], ys[te_s], task, st["metric"], names, n=None, k=k)
        R.update({"_yB": ys[te_s], "_k": k, "_inputs": list(Fi), "_ratio": len(te_s) / len(tr_s), "_te": idx[te_s]})
        out.append(R)
        zA, zB = refuse(SA, SB, R, pick if pick in R["picks"] else "best_single")
        z = np.full((len(X),) + zA.shape[1:], np.nan)
        z[idx[tr_s]], z[idx[te_s]] = zA, zB
        F.update(passed_on(st, z, pick))
    return out, F


def pick_text(p):
    return f"{p['type']} of {'+'.join(p['group'])}" if p["k"] > 1 else f"{LABEL.get(p['group'][0], p['group'][0])} ({p['type']})"


def end_to_end(Rc, Rb, metric, seed):
    """One split, one step: the CFA chain's choice against the single chain's best single model, on the same test items."""
    pc = "cfa" if "cfa" in Rc["picks"] else "best_single"
    bt = compare(Rc["_yB"], {"best_single": Rb["_preds"]["best_single"], "cfa": Rc["_preds"][pc]}, metric, Rc["_k"],
                 Rc["_sign"], seed)["cfa"]
    vc, vb = Rc["picks"][pc]["test"], Rb["picks"]["best_single"]["test"]
    return {"seed": seed, "cfa_chain": vc, "cfa_chain_pick": pick_text(Rc["picks"][pc]), "single_chain": vb,
            "single_chain_pick": pick_text(Rb["picks"]["best_single"]), "diff": float(Rc["_sign"] * (vc - vb)),
            "ci": bt["diff_vs_best_single"], "verdict": bt["verdict"]}


def summary(rows, ratio):
    d = np.array([r["diff"] for r in rows])
    out = {"n": len(rows), "one": rows[0], "cfa_ahead": int((d > 0).sum()), "ties": int((d == 0).sum()),
           "cfa_behind": int((d < 0).sum()), "mean_diff": float(d.mean()), "rows": rows}
    if len(rows) > 1:
        out["across"] = across_splits(d, ratio)
    return out


def ci_text(ci):
    return f"[{ci[0]:+.4f}, {ci[1]:+.4f}]"


def run_chain(pid, title, X, steps, outdir, *, groups=None, test_index=None, seed=0, repeats=None, paper=None, notes=(),
              split_label=None, split_y=None, split_by="step 1's answer", more=None):
    """Run a multi-step project. steps: dicts with name (folder, e.g. '1_diagnosis'), title, y (one value per row of X; any
    value outside the step's rows), task, metric, and optionally extra, rows (boolean mask), class_names, published,
    reproduced, notes, uses (names of the earlier steps whose scores it gets; default all). split_y: classes to stratify the split by (default step 1's answer), described by split_by.
    more(runs, seeds): a project's own end-to-end measure, returning (title, markdown lines, data) for the chain's report."""
    t0 = time.time()
    outdir = Path(outdir)
    first = steps[0]
    y1 = np.asarray(first["y"])
    official = test_index is not None
    ys_, ts_ = (y1, first["task"]) if split_y is None else (np.asarray(split_y), "multiclass")
    te0 = np.sort(np.asarray(test_index)) if official else np.sort(split(ys_, ts_, groups, seed=seed)[1])
    if repeats is None:
        small = len(y1) <= SMALL or (first["task"] != "regression" and np.bincount(y1.astype(int)).min() <= SMALL_CLASS)
        repeats = N_EXTRA if small and not official else 0
    seeds = [seed] + list(range(seed + 1, seed + 1 + repeats))
    runs = {}
    for s in seeds:
        te = te0 if s == seed else np.sort(split(ys_, ts_, groups, seed=s)[1])
        runs[s] = {pick: chain_pass(X, steps, groups, te, s, pick, outdir) for pick in ("cfa", "best_single")}
        last_c, last_b = runs[s]["cfa"][0][-1], runs[s]["best_single"][0][-1]
        print(f"  split {s}: last step, CFA chain {last_c['picks'].get('cfa', last_c['picks']['best_single'])['test']:.4f}, "
              f"single chain {last_b['picks']['best_single']['test']:.4f}", flush=True)
    label = split_label or (f"The chain's split: {'the official split' if official else f'one random split (seed {seed})'}, made "
                            f"once (stratified by {split_by}){'' if groups is None else ', whole groups on one side'}; the same "
                            "items are test items in every step")
    main, F = runs[seed]["cfa"]
    table, e2e_all = [], []
    for i, st in enumerate(steps):
        R0 = main[i]
        idx, Xs, ys, te_s = step_data(X, {c: F[c] for c in R0["_inputs"]}, st, te0)
        sub = outdir / st["name"]
        inputs = ", ".join(R0["_inputs"]) or "none (first step)"
        R = run_project(
            pid, f"{title}, step {i + 1} of {len(steps)}: {st['title']}", Xs, ys, st["task"], st["metric"], sub, phase=2,
            extra=st.get("extra", ()), groups=None if groups is None else np.asarray(groups)[idx], test_index=te_s,
            repeats=0, seed=seed, class_names=st.get("class_names"), paper=paper, published=st.get("published"),
            reproduced=st.get("reproduced"), split_label=label,
            notes=[f"Step {i + 1} of a {len(steps)}-step chain (the chain's RESULTS.md is one folder up). Scores passed on from "
                   f"earlier steps (CFA's choice of each): {inputs}. On the training part they are out-of-fold scores, on "
                   "the test part scores of models refit on the whole training part.", *st.get("notes", ()), *notes])
        ok = "cfa" in R0["picks"]
        if ok and abs(R["picks"]["cfa"]["test"] - R0["picks"]["cfa"]["test"]) > 1e-9:
            R["notes"].append("Warning: this report and the chain's own pass differ (the cached scores were not reused).")
        rows = [split_row(runs[s]["cfa"][0][i], runs[s]["cfa"][0][i]["_yB"], st["metric"], R0["_k"], s)
                for s in seeds if "cfa" in runs[s]["cfa"][0][i]["picks"]]
        if repeats and ok and len(rows) > 1:
            R["one_vs_many"] = one_vs_many(rows, R0["_ratio"])
            R["one_vs_many"]["skipped_seeds"] = [s for s in seeds if "cfa" not in runs[s]["cfa"][0][i]["picks"]]
            R["protocol"]["extra_splits"] = repeats
            figures.splits(R, f"{pid} step {i + 1}: one split or {R['one_vs_many']['n']}", sub / "figures" / "splits.png")
        E = summary([end_to_end(runs[s]["cfa"][0][i], runs[s]["best_single"][0][i], st["metric"], s) for s in seeds], R0["_ratio"])
        e2e_all.append(E)
        one = E["one"]
        lines = [f"Step {i + 1} of {len(steps)}. Scores passed on from earlier steps: {inputs}.", "",
                 "The whole chain was also run passing the best single model on at every step instead of CFA's choice. "
                 "Both chains, this step, same test items:", "",
                 "| Chain | Its pick at this step (chosen on training) | Test |", "|---|---|---|",
                 f"| CFA's choice passed on, CFA's choice here | {one['cfa_chain_pick']} | {one['cfa_chain']:.4f} |",
                 f"| best single passed on, best single here | {one['single_chain_pick']} | {one['single_chain']:.4f} |", "",
                 f"Difference (+ = the CFA chain better), 95% interval {ci_text(one['ci'])}: **{one['verdict']}**."]
        if E["n"] > 1:
            a = E["across"]
            lines += ["", f"Over {E['n']} splits (each with its own chain): the CFA chain ahead in {E['cfa_ahead']}, behind in "
                          f"{E['cfa_behind']}, mean difference {E['mean_diff']:+.4f}; corrected resampled t-test {pval(a['p'])}: "
                          f"**{a['verdict']}**."]
        R["sections"] = [{"title": "In the chain", "lines": lines}]
        R["chain"] = {"step": i + 1, "of": len(steps), "inputs": R0["_inputs"], "end_to_end": E}
        rewrite(R, sub)
        b, c = R["picks"]["best_single"], R["picks"].get("cfa")
        O = R.get("one_vs_many")
        table.append({"step": i + 1, "name": st["name"], "title": st["title"], "rows": int(len(idx)), "train": R["n_train"],
                      "test": R["n_test"], "metric": st["metric"], "inputs": R0["_inputs"], "best_single": b["test"],
                      "best_single_pick": pick_text(b), "cfa": None if c is None else c["test"],
                      "cfa_pick": None if c is None else pick_text(c),
                      "ci": None if c is None else R["bootstrap"]["cfa"]["diff_vs_best_single"],
                      "verdict": R["bootstrap"]["cfa"]["verdict"] if c else "CFA not possible",
                      "splits": None if not O else {"n": O["n"], "cfa_ahead": O["cfa_ahead"], "p": O["across"]["p"],
                                                    "verdict": O["across"]["verdict"]}})
    extra = more(runs, seeds) if more else None
    write_chain(pid, title, outdir, steps, table, e2e_all, label, repeats, paper, notes, t0, extra)
    return runs


def write_chain(pid, title, outdir, steps, table, e2e_all, label, repeats, paper, notes, t0, extra=None):
    minutes = round((time.time() - t0) / 60, 2)
    L = [f"# {pid}: {title}", "", f"Run {time.strftime('%Y-%m-%d %H:%M')} ({minutes} min). A chain of {len(steps)} steps; each step "
         "is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) "
         "with its own folder and RESULTS.md.", ""]
    if paper:
        L += [f"Paper to compare with: {paper}", ""]
    L += ["## What was done, in order", "",
          f"1. **Split.** {label}.",
          "2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's "
          "choice and the best single model chosen on the training part.",
          "3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its "
          "out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on "
          "the whole training part (stacked generalisation, Wolpert 1992).",
          "4. **Later steps.** Ordinary projects with these extra inputs" + (" (some steps use only some items; see the table)." if any(
              s.get("rows") is not None for s in steps) else "."),
          f"5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at "
          f"every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, "
          f"{NB:,} resamples)."]
    if repeats:
        L.append(f"6. **Extra splits** (small data set). Steps 1-5 repeated on {repeats} more random splits (seeds 1-{repeats}), "
                 "the whole chain each time; the one-split and the eleven-split answers are both recorded.")
    L += ["", "## Each step (CFA's choice passed on)", "",
          "| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |",
          "|---|---|---|---|---|---|---|---|"]
    for t in table:
        s = t["splits"]
        L.append(f"| [{t['step']}. {t['title']}]({t['name']}/RESULTS.md) | {t['train']:,} / {t['test']:,} | {M.NAMES[t['metric']]} | "
                 f"{t['best_single_pick']} {t['best_single']:.4f} | " + (f"{t['cfa_pick']} {t['cfa']:.4f} | {ci_text(t['ci'])} | " if t["cfa"] is not None
                                                                          else "- | - | ") + f"{t['verdict']} | "
                 + (f"CFA ahead in {s['cfa_ahead']} of {s['n']}; corrected t-test {pval(s['p'])}, {s['verdict']} |" if s else "one split only |"))
    L += ["", "## End to end: the chain passing CFA's choice on against the chain passing the best single model on", "",
          "| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |", "|---|---|---|---|---|---|"]
    for t, E in zip(table, e2e_all):
        o = E["one"]
        L.append(f"| {t['step']}. {t['title']} | {o['cfa_chain_pick']} {o['cfa_chain']:.4f} | {o['single_chain_pick']} {o['single_chain']:.4f} | "
                 f"{ci_text(o['ci'])} | {o['verdict']} | " + (f"CFA chain ahead in {E['cfa_ahead']} of {E['n']}; corrected t-test p = "
                                                              f"{E['across']['p']:.3f}, {E['across']['verdict']} |" if E["n"] > 1 else "one split only |"))
    L += ["", "Step 1 is the same in both chains, so its end-to-end row repeats its own comparison."]
    if extra:
        L += ["", f"## {extra[0]}", ""] + extra[1]
    if notes:
        L += ["", "## Notes", ""] + [f"- {n}" for n in notes]
    (outdir / "RESULTS.md").write_text("\n".join(L) + "\n")
    (outdir / "chain.json").write_text(json.dumps({"id": pid, "title": title, "steps": table, "end_to_end": e2e_all,
                                                   "split": label, "extra_splits": repeats, "minutes": minutes,
                                                   "more": None if not extra else {"title": extra[0], "data": extra[2]}}, indent=1))
    last, E = table[-1], e2e_all[-1]
    print(f"chain done in {minutes} min: last step, CFA {last['cfa'] if last['cfa'] is None else round(last['cfa'], 4)} vs best "
          f"single {last['best_single']:.4f} ({last['verdict']}); end to end {ci_text(E['one']['ci'])}: {E['one']['verdict']}")

"""Steps 3-5 of cfa/same_model.py: choose three versions of one model on the training part, fuse them with CFA, compare with
the best version on the test part. Writes projects/SAME_MODEL.md and projects/same_model.csv (one row per table, model,
kind of three and split). Results of each table are kept in data/_same_model/report/ until its scores change.

How different are three versions (on the training part, out of fold, the mean over their three pairs):
  error correlation   Pearson correlation of their errors (target minus calibrated probability, or minus the prediction)
  rank correlation    Spearman correlation of their scores (how alike they rank the items)
  CD                  cognitive diversity, as in every project"""
from __future__ import annotations

import csv
import itertools
import json
import warnings

import numpy as np
from scipy import stats

from . import metrics as M
from . import tables
from .core import Outcome, Scales, chance_level, logistic_1d, search, softmax, softmax_fit
from .gains import error_cut
from .models import LABEL
from .run import across_splits, compare
from .same_model import NAME, POOL, STORE, TEXT, splits_of
from .metrics import pval

KINDS = {"different": "the best version and the two whose mistakes are least alike (at least half its skill)",
         "top3": "the three best versions, however alike", "seeds": "the best version trained from three random starts (control)"}
OUT = tables.ROOT / "projects"
CACHE = STORE / "report"


def errors(z, y, task, k):
    """A version's errors on the training part, after the same last step for every version (so scales do not matter)."""
    if task == "regression":
        xm, ym = z.mean(), y.mean()
        b = ((z - xm) * (y - ym)).sum() / max(((z - xm) ** 2).sum(), 1e-12)
        return ym + b * (z - xm) - y
    if task == "multiclass":
        L = np.log(np.clip(z / np.maximum(z.sum(1, keepdims=True), 1e-12), 1e-3, None))
        a, b = softmax_fit(L, y)
        return (np.eye(k)[y] - softmax(a * L + b)).ravel()
    a, b = logistic_1d(z, y.astype(float))
    return y - 1 / (1 + np.exp(-np.clip(a + b * z, -50, 50)))


def mean_pairs(C, cols):
    return float(np.mean([C[a, b] for a, b in itertools.combinations(cols, 2)]))


def one_split(SA, SB, names, yA, yB, task, metric, k, cluster=None, boot=False):
    o, sc = Outcome(task, metric, yA, yB, k), Scales(SA, SB)
    s, V = o.sign, len(names)
    base = [j for j, n in enumerate(names) if n.endswith("#0")]
    val = {(j, f): o.run(sc.fused([j], f, "A"), sc.fused([j], f, "B")) for j in base for f in ("ASC", "ARC")}
    bench = max(val, key=lambda key: s * val[key][0])             # the best version, in score or rank form, chosen on A
    b = bench[0]
    best = {j: max(s * val[j, "ASC"][0], s * val[j, "ARC"][0]) for j in base}
    skill = {j: best[j] - s * chance_level(o, task, metric, yA, k)[0] for j in base}
    order = sorted(base, key=lambda j: -best[j])
    FA = sc.score["A"]
    E = np.stack([errors(FA[:, j], yA, task, k) for j in range(V)])
    C = np.nan_to_num(np.corrcoef(E), nan=1.0)
    F = FA.transpose(0, 2, 1).reshape(-1, V) if FA.ndim == 3 else FA
    if len(F) > 200000:
        F = F[np.random.default_rng(0).choice(len(F), 200000, replace=False)]
    Rk = np.nan_to_num(stats.spearmanr(F).statistic, nan=1.0)
    ok = [j for j in base if j != b and skill[j] > 0 and skill[j] >= 0.5 * skill[b]]
    if len(ok) >= 2:
        pair = min(itertools.combinations(ok, 2), key=lambda p: mean_pairs(C, [b, *p]))
    else:                                                         # too few with half the skill: the best of the rest
        pair = (ok + [j for j in order if j != b and j not in ok and skill[j] > 0])[:2]
    trios = {"different": [b, *pair], "top3": order[:3]}
    sv = max(base, key=lambda j: s * val[j, "ASC"][0])            # the version same_model.py trained three times
    v = names[sv].split("#")[0]
    if all(f"{v}#{r}" in names for r in range(3)):
        trios["seeds"] = [names.index(f"{v}#{r}") for r in range(3)]
    out = {"best_version": names[b], "best_form": bench[1], "best_test": val[bench][1], "best_choose": val[bench][0],
           "n_half_skill": len(ok) + 1, "versions": {names[j]: {"choose": max(val[j, "ASC"][0], val[j, "ARC"][0], key=lambda x: s * x),
                                                                "test": val[j, "ASC"][1]} for j in base}, "trios": {}}
    for kind, cols in trios.items():
        cols = list(dict.fromkeys(cols))
        if len(cols) < 2:
            continue
        R = search(SA[:, cols], SB[:, cols], yA, yB, task, metric, [names[j] for j in cols], n=3, k=k)
        if "cfa" not in R["picks"]:
            continue
        c = R["picks"]["cfa"]
        row = {"versions": [names[j] for j in cols], "error_corr": mean_pairs(C, cols), "rank_corr": mean_pairs(Rk, cols),
               "cd": mean_pairs(sc.cd, cols), "cfa_choice": f"{c['type']} of {'+'.join(c['group'])}", "cfa_test": c["test"],
               "cfa_choose": c["choose"], "diff": float(s * (c["test"] - val[bench][1]))}
        if boot:
            bt = compare(yB, {"best_single": val[bench][2], "cfa": R["_preds"]["cfa"]}, metric, k, s, 0, cluster)["cfa"]
            row["ci"], row["verdict"] = bt["diff_vs_best_single"], bt["verdict"]
        out["trios"][kind] = row
    return out


def table_result(name, fam):
    f = STORE / f"{name}__{fam}.npz"
    keep = CACHE / f"{name}__{fam}.json"
    if keep.exists() and keep.stat().st_mtime > f.stat().st_mtime:
        return json.loads(keep.read_text())
    t = tables.read(tables.load_all()[name])
    y, task, metric = t["y"], t["task"], t["metric"]
    k = int(y.max()) + 1 if task != "regression" else 2
    z = np.load(f)
    names = [str(n) for n in z["names"]]
    res = {"name": name, "fam": fam, "id": t["id"], "title": t["title"], "folder": t["folder"], "metric": metric, "task": task,
           "rows": len(y), "splits": []}
    for s, tr, te in splits_of(t, extra=fam == "nn"):
        if f"A{s}" not in z.files:
            continue
        cl = None if t["groups"] is None else np.asarray(t["groups"])[te]
        r = one_split(z[f"A{s}"].astype(float), z[f"B{s}"].astype(float), names, y[tr], y[te], task, metric, k, cl, boot=s == 0)
        res["splits"].append({"seed": int(s), "ratio": len(te) / len(tr), **r})
    CACHE.mkdir(parents=True, exist_ok=True)
    keep.write_text(json.dumps(res))
    return res


def over_splits(res, kind):
    d = [sp["trios"][kind]["diff"] for sp in res["splits"] if kind in sp["trios"]]
    if len(d) < 11:
        return None
    return {"ahead": int(sum(x > 0 for x in d)), "n": len(d), "mean": float(np.mean(d)), **across_splits(np.array(d), res["splits"][0]["ratio"])}


def short(v):
    return {"beat the best single model": "beat", "worse than the best single model": "worse"}.get(v, v)


def main():
    warnings.filterwarnings("ignore")
    rows, csv_rows = {}, []
    for fam in POOL:
        for f in sorted(STORE.glob(f"*__{fam}.npz"), key=lambda p: p.stat().st_size):
            name = f.name[: -len(f"__{fam}.npz")]
            r = table_result(name, fam)
            rows.setdefault(fam, []).append(r)
            for sp in r["splits"]:
                for kind, tr in sp["trios"].items():
                    csv_rows.append({"table": name, "model": fam, "measure": r["metric"], "seed": sp["seed"], "three": kind, "best_version": sp["best_version"],
                                     "best_test": sp["best_test"], "versions": "+".join(tr["versions"]), "cfa_choice": tr["cfa_choice"],
                                     "cfa_test": tr["cfa_test"], "gain": tr["diff"], "error_corr": tr["error_corr"], "rank_corr": tr["rank_corr"], "cd": tr["cd"],
                                     "ci_low": tr.get("ci", [None, None])[0], "ci_high": tr.get("ci", [None, None])[1], "verdict": tr.get("verdict", "")})
    with open(OUT / "same_model.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(csv_rows[0]))
        w.writeheader()
        w.writerows(csv_rows)
    L = ["# Three versions of one model, fused by CFA", "",
         "Generated by `cfa/same_model_report.py` from the scores of `cfa/same_model.py`. Question: does CFA over three versions of the same",
         "model, with very different hyperparameters, beat the best version? Everything is chosen on the training part (out-of-fold scores):",
         "the best version (what tuning the hyperparameters would pick: the benchmark), the three versions, and CFA's combination (the best of",
         "24: three pairs and the triple, six combination types). Each is scored once on the test part.", "",
         "Three kinds of three versions:", ""] + [f"- **{k}**: {v}." for k, v in KINDS.items()] + [
         "", "How different the three are (training part, mean over their three pairs): error correlation (Pearson correlation of their",
         "errors after calibration), rank correlation (Spearman correlation of their scores) and cognitive diversity (CD). Lower",
         "correlation and higher CD mean more different mistakes and rankings. \"Error removed\" is the share of the best version's error",
         "that CFA took away. Over all tables, the Wilcoxon signed-rank test of the error removed (Demsar 2006, zero differences split).",
         "Small tables (neural network) were also run on ten more splits: corrected resampled t-test (Nadeau & Bengio 2003).", "",
         "## Summary", "",
         "| Model | Three versions | Tables | Error corr. | Rank corr. | CD | CFA ahead / tied / behind | Beat / no gain / worse (95% CI) |"
         " Median error removed | Wilcoxon p | Over 11 splits: beat / no gain / worse |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for fam, rs in rows.items():
        for kind in KINDS:
            main_ = [r["splits"][0]["trios"][kind] | {"m": r["metric"], "b": r["splits"][0]["best_test"]} for r in rs if r["splits"] and kind in r["splits"][0]["trios"]]
            if not main_:
                continue
            d = np.array([x["diff"] for x in main_])
            cut = np.array([e for e in (error_cut(x["m"], x["b"], x["cfa_test"]) for x in main_) if e is not None])
            p = stats.wilcoxon(cut, zero_method="zsplit").pvalue if len(cut) > 5 and np.any(cut != 0) else float("nan")
            v = [short(x.get("verdict")) for x in main_]
            ov = [o for o in (over_splits(r, kind) for r in rs) if o]
            ovs = f"{sum(short(o['verdict']) == 'beat' for o in ov)} / {sum(o['verdict'] == 'no gain shown' for o in ov)} / {sum(short(o['verdict']) == 'worse' for o in ov)} of {len(ov)}" if ov else "-"
            L.append(f"| {NAME[fam]} | {kind} | {len(main_)} | {np.mean([x['error_corr'] for x in main_]):.2f} | {np.mean([x['rank_corr'] for x in main_]):.2f} | "
                     f"{np.mean([x['cd'] for x in main_]):.3f} | {(d > 0).sum()} / {(d == 0).sum()} / {(d < 0).sum()} | {v.count('beat')} / {v.count('no gain shown')} / {v.count('worse')} | "
                     f"{np.median(cut) * 100:+.1f}% | {p:.3f} | {ovs} |")
    L += ["", "## The versions", ""]
    for fam in rows:
        L += [f"**{NAME[fam]}.** " + "; ".join(f"`{v}`: {TEXT[fam][v]}" for v in POOL[fam]) + ".", ""]
    for fam, rs in rows.items():
        L += [f"## {NAME[fam]}, table by table (main split)", "",
              "| Project | Measure | Best version (test) | Three different versions | Error corr. (seeds) | CFA's choice (test) | Gain (95% CI) | Verdict | Error removed |"
              " Top three: gain | Seeds: gain | Over 11 splits (different) |", "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        for r in sorted(rs, key=lambda r: (r["id"], r["name"])):
            if not r["splits"] or "different" not in r["splits"][0]["trios"]:
                continue
            sp = r["splits"][0]
            t, tt, ts = sp["trios"]["different"], sp["trios"].get("top3"), sp["trios"].get("seeds")
            e = error_cut(r["metric"], sp["best_test"], t["cfa_test"])
            o = over_splits(r, "different")
            sub = r["name"].split("__")[2] if r["name"].count("__") > 1 else ""
            seeds = f" ({ts['error_corr']:.2f})" if ts else ""
            cut = "-" if e is None else f"{e * 100:+.1f}%"
            top = f"{tt['diff']:+.4f}" if tt else "-"
            sd = f"{ts['diff']:+.4f}" if ts else "-"
            ovs = f"{o['ahead']} of 11, mean {o['mean']:+.4f}, {pval(o['p'])}" if o else "-"
            L.append(f"| [{r['id']}{' ' + sub if sub else ''}]({r['folder'].removeprefix('projects/')}/RESULTS.md) | {M.NAMES[r['metric']]} | "
                     f"{sp['best_version'].split('#')[0]} {sp['best_test']:.4f} | {', '.join(x.split('#')[0] for x in t['versions'])} | {t['error_corr']:.2f}{seeds} | "
                     f"{t['cfa_choice'].replace('#0', '')} {t['cfa_test']:.4f} | {t['diff']:+.4f} [{t['ci'][0]:+.4f}, {t['ci'][1]:+.4f}] | {short(t['verdict'])} | "
                     f"{cut} | {top} | {sd} | {ovs} |")
        L.append("")
    (OUT / "SAME_MODEL.md").write_text("\n".join(L) + "\n")
    print(f"projects/SAME_MODEL.md: {sum(len(v) for v in rows.values())} tables x models")


if __name__ == "__main__":
    main()

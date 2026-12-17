"""BIO-17: the accuracy (GDT_TS) of each server model of a CASP14 target, from the global scores of the accuracy-estimation
(EMA, "QA") groups of CASP14, stage 2 (up to 150 server models per target).

In run order:
  1. download the stage-2 accuracy estimates (one archive per group of targets) and the official result tables
  2. items: one target and one server model; the target value is the model's GDT_TS from the official table of the whole target
     (for a target with one domain, that domain's table)
  3. systems: the estimation groups that scored at least 90% of the items; a group's global score is taken from its QMODE 1
     file, else from its QMODE 2 file; a missing score is the mean of the groups that scored the model
  4. groups: the targets; the measure is computed inside each target and averaged (scales and ranks inside each target too):
       pearson/  Pearson correlation of estimated and observed GDT_TS (the assessment's first measure)
       top1/     GDT_TS of the model scored highest (the assessment's loss is the best model's GDT_TS minus this)
     80% of the targets choose, 20% test; ten more random splits of the targets; and every target scored by choices made on
     other targets (five folds), to set beside the groups' own averages
Run: .venv/bin/python -I projects/Biology/BIO-17_protein_model_accuracy_from_many_quality/run.py"""
import json
import re
import tarfile
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.grouped import Groups, crossfit, run_grouped
from cfa.run import index

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
BASE = "https://predictioncenter.org/download_area/CASP14/"
PARTS = ["QA2_T11_", "QA2_T102_", "QA2_T103_", "QA2_T104_", "QA2_T105_", "QA2_T106_", "QA2_T107_", "QA2_T108_", "QA2_T109_"]


def estimates():
    store = HERE.parents[2] / "data" / "BIO-17" / "estimates.pkl"
    if store.exists():
        return pd.read_pickle(store)
    rows = []
    for part in PARTS:
        with tarfile.open(fetch(f"{BASE}predictions/QA/{part}.tar.gz", "BIO-17")) as t:
            for m in t.getmembers():
                k = re.fullmatch(r"\./(T\d+)/T\d+(QA\d+)_(\d)", m.name)
                if not (m.isfile() and k):
                    continue
                for line in t.extractfile(m).read().decode(errors="replace").splitlines():
                    f = line.split()
                    if len(f) >= 2 and f[0].startswith(k.group(1) + "TS"):
                        try:
                            rows.append((k.group(1), f[0], k.group(2), int(k.group(3)), float(f[1])))
                        except ValueError:                           # "X": no score
                            pass
    E = pd.DataFrame(rows, columns=["target", "model", "group", "qmode", "score"])
    E = E.sort_values("qmode").drop_duplicates(["target", "model", "group"])      # QMODE 1 first, else QMODE 2
    E.to_pickle(store)
    return E


def observed():
    """GDT_TS of the whole target: its own table when it has several domains, else its one domain's table (which is the
    whole evaluated chain)."""
    rows = []
    with tarfile.open(fetch(f"{BASE}results/tables/casp14.res_tables.T.tar.gz", "BIO-17")) as t:
        files = {m.name: m for m in t.getmembers() if m.isfile()}
        whole = {n[:-4] for n in files if re.fullmatch(r"T\d+\.txt", n)}
        doms = pd.Series([n for n in files if re.fullmatch(r"T\d+-D\d+\.txt", n)])
        one = {n for n in doms if n.split("-")[0] not in whole and (doms.str.split("-").str[0] == n.split("-")[0]).sum() == 1}
        for name in sorted({w + ".txt" for w in whole} | one):
            for line in t.extractfile(files[name]).read().decode(errors="replace").splitlines():
                f = line.split()
                if len(f) > 4 and f[0].isdigit():
                    rows.append((name.split("-")[0].removesuffix(".txt"), f[1].split("-")[0], float(f[3]) / 100))   # T1030TS427_5-D1 -> T1030TS427_5
    return pd.DataFrame(rows, columns=["target", "model", "gdt_ts"]).drop_duplicates(["target", "model"])


E, O = estimates(), observed()
wide = E.pivot_table(index=["target", "model"], columns="group", values="score")
wide = wide.join(O.set_index(["target", "model"]), how="inner")
y = wide.pop("gdt_ts").to_numpy()
cover = wide.notna().mean()
keep = sorted(cover[cover >= 0.9].index)
X = wide[keep].apply(lambda c: c.fillna(wide[keep].mean(1)))
filled = 1 - wide[keep].notna().to_numpy().mean()
g = wide.index.get_level_values(0).to_numpy()
n_t = len(np.unique(g))
print(f"{len(y):,} models of {n_t} targets; {len(keep)} of {wide.shape[1]} estimation groups kept (90% of the items); filled {filled:.1%}")
X = X.reset_index(drop=True)
for metric, sub in (("q_pearson", "pearson"), ("q_top1", "top1")):
    G = Groups(X.to_numpy(float), y, g, metric)
    own = {c: float(G.value(X[c].to_numpy(float)[G.order]).mean()) for c in keep}
    top = sorted(own, key=own.get, reverse=True)[:5]
    cf, picks = crossfit(G, keep)
    rep = {f"{c} alone, mean over all {n_t} targets": round(v, 4) for c, v in sorted(own.items(), key=lambda kv: -kv[1])[:5]}
    rep |= {"best single group, chosen on other targets (five folds), mean over all targets": round(float(cf["best_single"].mean()), 4),
            "CFA's choice, chosen on other targets (five folds), mean over all targets": round(float(cf["cfa"].mean()), 4)}
    if metric == "q_top1":
        best = np.array([y[g == t].max() for t in G.ids])
        rep |= {"the best model of each target (no estimate can do better), mean GDT_TS": round(float(best.mean()), 4),
                "loss of CFA's choice (best model minus the model it ranks first), chosen on other targets": round(float((best - cf["cfa"]).mean()), 4),
                "loss of the best single group, chosen on other targets": round(float((best - cf["best_single"]).mean()), 4)}
    run_grouped("BIO-17", f"Accuracy of CASP14 server models from {len(keep)} estimation groups ({sub})", X, y, g, metric, HERE / sub,
                ready=f"Global accuracy estimates of {len(keep)} CASP14 estimation (EMA) groups for each stage-2 server model; a missing estimate "
                      f"({filled:.1%} of them) is the mean of the groups that scored the model.",
                unit="targets", G=G,
                paper="Kwon S., Won J., Kryshtafovych A., Seok C. (2021). Assessment of protein model structure accuracy estimation in CASP14: "
                      "old and new challenges. Proteins 89(12), 1940-1948",
                reproduced=rep,
                notes=["GDT_TS of the whole target from the official result tables (the one domain's table for single-domain targets).",
                       "A group's global score is taken from its QMODE 1 file, else from its QMODE 2 file.",
                       f"Five folds of the targets, choices: {'; '.join(p['cfa'] for p in picks)}."])
index(HERE, "BIO-17: accuracy of CASP14 server models from the estimation groups")

"""BIO-21: the accuracy (lDDT) of each predicted structure of a CASP16 assembly target, from the global scores of the
accuracy-estimation (EMA, "QA") groups of CASP16.

A second round for the design of BIO-17 (CASP14), on the task CASP has moved the category to: CASP15 narrowed accuracy
estimation to quaternary structure and CASP16 kept it there, so the targets here are complexes and oligomers rather than
single chains. In run order:
  1. download every target's accuracy estimates (one archive per target and submission) and the official complex result table
  2. items: one target and one predicted structure; the target value is that structure's lDDT from the official table
  3. systems: the estimation groups that scored at least 90% of the items; a group's global score is the first number of its
     QMODE 1 or QMODE 2 record; a missing score is the mean of the groups that scored the structure
  4. groups: the targets; the measure is computed inside each target and averaged (scales and ranks inside each target too):
       pearson/  Pearson correlation of estimated and observed lDDT (the assessment's first measure)
       top1/     lDDT of the structure scored highest (the assessment's loss is the best structure's lDDT minus this)
     80% of the targets choose, 20% test; ten more random splits of the targets; and every target scored by choices made on
     other targets (five folds), to set beside the groups' own averages
Run: .venv/bin/python -I projects/Biology/BIO-21_protein_model_accuracy_from_the_casp16_a/run.py"""
import json
import re
import tarfile
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.data import UA
from cfa.grouped import Groups, crossfit, run_grouped
from cfa.run import index

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
BASE = "https://predictioncenter.org/download_area/CASP16/"
STORE = HERE.parents[2] / "data" / "BIO-21"


def archives():
    """Every assembly target's QA archive (the complexes H* and the oligomeric forms T*o; the single-chain T* are few)."""
    with urllib.request.urlopen(urllib.request.Request(BASE + "predictions/QA/", headers=UA), timeout=90) as r:
        names = re.findall(r'href="([^"]+\.tar\.gz)"', r.read().decode(errors="replace"))
    return sorted(n for n in names if re.match(r"^(H\d+|T\d+[a-z]+)\.QA_\d\.tar\.gz$", n))


def estimates():
    """target, model, group, qmode, score - one row per estimate."""
    store = STORE / "estimates.pkl"
    if store.exists():
        return pd.read_pickle(store)
    rows = []
    for name in archives():
        with tarfile.open(fetch(f"{BASE}predictions/QA/{name}", "BIO-21", name)) as t:
            for m in t.getmembers():
                k = re.fullmatch(r"\./([HT]\d+)/[HT]\d+(QA\d+)_(\d)", m.name)
                if not (m.isfile() and k):
                    continue
                qmode = 0
                for line in t.extractfile(m).read().decode(errors="replace").splitlines():
                    f = line.split()
                    if len(f) >= 2 and f[0] == "QMODE":
                        qmode = int(f[1])
                    elif len(f) >= 2 and f[0].startswith(k.group(1) + "TS"):
                        try:
                            rows.append((k.group(1), f[0].rstrip("o"), k.group(2), qmode, float(f[1])))
                        except ValueError:                           # "X": no score for this structure
                            pass
    E = pd.DataFrame(rows, columns=["target", "model", "group", "qmode", "score"])
    E = E.sort_values("qmode").drop_duplicates(["target", "model", "group"])      # QMODE 1 first, else QMODE 2
    STORE.mkdir(parents=True, exist_ok=True)
    E.to_pickle(store)
    return E


def observed():
    """lDDT of every predicted assembly, from CASP16's official complex table (whitespace columns, one row per structure)."""
    path = fetch(BASE + "results/tables/CASP16_prot_oligo.scores.csv", "BIO-21", "oligo.scores.txt")
    lines = path.read_text(errors="replace").splitlines()
    head = [c for c in next(l.split() for l in lines if l.startswith("#")) if c != "#"]
    col = head.index("lDDT") + 1                                     # a data row starts with its rank, so the header shifts by one
    rows = []
    for l in lines:
        f = l.split()
        if len(f) > col and f[0].isdigit() and "TS" in f[1]:
            try:                                                 # the table keeps the oligomer suffix the QA files also carry
                rows.append((f[1].split("TS")[0], f[1].rstrip("o"), float(f[col])))
            except ValueError:
                pass
    return pd.DataFrame(rows, columns=["target", "model", "lddt"]).drop_duplicates(["target", "model"])


E, O = estimates(), observed()
wide = E.pivot_table(index=["target", "model"], columns="group", values="score")
wide = wide.join(O.set_index(["target", "model"]), how="inner")
y = wide.pop("lddt").to_numpy()
cover = wide.notna().mean()
keep = sorted(cover[cover >= 0.9].index)
X = wide[keep].apply(lambda c: c.fillna(wide[keep].mean(1)))
filled = 1 - wide[keep].notna().to_numpy().mean()
g = wide.index.get_level_values(0).to_numpy()
n_t = len(np.unique(g))
print(f"{len(E):,} estimates; {len(y):,} structures of {n_t} targets joined to the official table; "
      f"{len(keep)} of {wide.shape[1]} estimation groups kept (90% of the items); filled {filled:.1%}")
print(f"lDDT: {y.min():.3f} to {y.max():.3f}, mean {y.mean():.3f}; structures per target "
      f"{int(np.bincount(np.unique(g, return_inverse=True)[1]).min())} to {int(np.bincount(np.unique(g, return_inverse=True)[1]).max())}")
X = X.reset_index(drop=True)
for metric, sub in (("q_pearson", "pearson"), ("q_top1", "top1")):
    G = Groups(X.to_numpy(float), y, g, metric)
    own = {c: float(G.value(X[c].to_numpy(float)[G.order]).mean()) for c in keep}
    cf, picks = crossfit(G, keep)
    rep = {f"{c} alone, mean over all {n_t} targets": round(v, 4) for c, v in sorted(own.items(), key=lambda kv: -kv[1])[:5]}
    rep |= {"best single group, chosen on other targets (five folds), mean over all targets": round(float(cf["best_single"].mean()), 4),
            "CFA's choice, chosen on other targets (five folds), mean over all targets": round(float(cf["cfa"].mean()), 4)}
    if metric == "q_top1":
        best = np.array([y[g == t].max() for t in G.ids])
        rep |= {"the best structure of each target (no estimate can do better), mean lDDT": round(float(best.mean()), 4),
                "loss of CFA's choice (best structure minus the one it ranks first), chosen on other targets": round(float((best - cf["cfa"]).mean()), 4),
                "loss of the best single group, chosen on other targets": round(float((best - cf["best_single"]).mean()), 4)}
    run_grouped("BIO-21", f"Accuracy of CASP16 assembly models from {len(keep)} estimation groups ({sub})", X, y, g, metric, HERE / sub,
                ready=f"Global accuracy estimates of {len(keep)} CASP16 estimation (EMA) groups for each predicted assembly; a missing "
                      f"estimate ({filled:.1%} of them) is the mean of the groups that scored the structure.",
                unit="targets", G=G,
                paper="Fadini A., Kryshtafovych A. and others (2025). Highlights of model quality assessment in CASP16. Proteins "
                      "(doi 10.1002/prot.70035); the predictions fused here are the groups' own submissions to CASP16",
                reproduced=rep,
                notes=["CASP15 narrowed the accuracy-estimation category to quaternary structure and CASP16 kept it there, so the "
                       "targets are complexes and oligomers; BIO-17 ran the same design on CASP14's single chains, where the "
                       "observed accuracy was GDT_TS. Here it is lDDT, the unit CASP16's estimates are given in.",
                       "A group's global score is the first number of its QMODE 1 record, else of its QMODE 2 record. CASP16's new "
                       "QMODE 3 (pick the best five of thousands of MassiveFold structures) names PDB files rather than CASP "
                       "structures, so those submissions are skipped.",
                       f"Five folds of the targets, choices: {'; '.join(p['cfa'] for p in picks)}."])
index(HERE, "BIO-21: accuracy of CASP16 assembly models from the estimation groups")

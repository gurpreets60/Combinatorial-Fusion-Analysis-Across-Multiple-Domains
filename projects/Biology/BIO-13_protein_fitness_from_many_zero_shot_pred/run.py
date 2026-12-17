"""BIO-13: which variants of a protein work best in the lab? ProteinGym v1.3: 217 deep mutational scans (experiments that measure
thousands of variants of one protein), scored by 95 published predictors that never saw the measurements. The predictors are the
scoring systems; nothing is trained here.
Measure: the Spearman correlation between score and measurement inside each experiment, averaged over the experiments. At most
5,000 variants per experiment, drawn at random (a few experiments have up to 500,000).
  main run     80% of the proteins to choose, 20% to test, ten more random splits (experiments on one protein stay together)
  their set-up every experiment, every variant, averaged as the leaderboard does (first per protein, then per kind of function);
               CFA's choice for a protein is made on the other four fifths of the proteins
Paper: Notin et al. (2023), ProteinGym. Numbers: the leaderboard file in its repository.
Run: .venv/bin/python -I projects/Biology/BIO-13_*/run.py"""
import io
import json
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.grouped import Groups, crossfit, run_grouped

HERE = Path(__file__).resolve().parent
CAP = 5000
ref = pd.read_csv(fetch("https://raw.githubusercontent.com/OATML-Markslab/ProteinGym/main/reference_files/DMS_substitutions.csv", "BIO-13")).set_index("DMS_id")
store = Path(__file__).resolve().parents[3] / "data" / "BIO-13" / "all.pkl"
if not store.exists():                                             # 1. the 217 files as one table (5 GB of text, read once)
    z = zipfile.ZipFile(fetch("https://marks.hms.harvard.edu/proteingym/ProteinGym_v1.3/zero_shot_substitutions_scores.zip", "BIO-13"))
    drop = {"mutant", "mutated_sequence", "DMS_score_bin", "DMS_bin_score"}
    D = [pd.read_csv(io.BytesIO(z.read(n)), usecols=lambda c: c not in drop).astype(np.float32).assign(assay=n.removesuffix(".csv"))
         for n in z.namelist() if n.endswith(".csv")]
    D = pd.concat(D, ignore_index=True)
    D["assay"] = D.assay.astype("category")
    D.to_pickle(store)
D = pd.read_pickle(store)
systems = [c for c in D.columns if c != "assay" and not c.startswith("DMS_")]
miss = D[systems].isna().mean()
out = list(miss[miss > 0.05].index)
systems = [c for c in systems if c not in out]
D[systems] = D[systems].fillna(D.groupby("assay", observed=True)[systems].transform("median")).fillna(D[systems].median())
print(f"{len(D):,} variants, {D.assay.nunique()} experiments, {len(systems)} predictors; left out (more than 5% of the variants unscored): {out}")


def leaderboard(v, ids):
    """Their average: experiments of one protein and kind of function first, then proteins, then the five kinds."""
    d = pd.DataFrame({"v": v, "p": ref.UniProt_ID[ids].to_numpy(), "t": ref.coarse_selection_type[ids].to_numpy()})
    return d.groupby(["p", "t"]).v.mean().groupby("t").mean().mean()


# 2. their set-up: every variant of every experiment (about 10 minutes, kept in full.json)
kept = store.with_name("full.json")
if not kept.exists():
    full = Groups(D[systems].to_numpy(np.float32), D.DMS_score, D.assay.astype(str), "q_spearman")
    S = D[systems].to_numpy(np.float32)[full.order]
    single = {c: float(leaderboard(full.value(S[:, j]), full.ids)) for j, c in enumerate(systems)}
    print(f"{time.strftime('%H:%M:%S')} every predictor scored")
    cf, picks = crossfit(full, systems, ref.UniProt_ID[full.ids].to_numpy())
    kept.write_text(json.dumps({"single": single, "cf": {k: v.tolist() for k, v in cf.items()}, "picks": picks, "ids": full.ids.tolist()}))
    del S, full
K = json.loads(kept.read_text())
single, picks, ids, cf = K["single"], K["picks"], np.array(K["ids"]), {k: np.array(v) for k, v in K["cf"].items()}
top = sorted(single, key=single.get, reverse=True)[:8]
prot = ref.UniProt_ID[ids].to_numpy()
theirs = {p: float(leaderboard(v, ids)) for p, v in cf.items()}
print({c: round(single[c], 3) for c in top}, theirs, picks)
PUB = {"AIDO Protein-RAG, 16 billion parameters (not in the score files)": 0.518, "VenusREM": 0.518, "ProSST (K = 2048)": 0.507, "S3F-MSA": 0.496, "GEMME": 0.455}
d = cf["cfa"] - cf["best_single"]
rng = np.random.default_rng(0)
u = np.unique(prot)
rows = {p: np.flatnonzero(prot == p) for p in u}
boot = []
for _ in range(1000):                                             # their standard error: proteins drawn with replacement
    i = np.concatenate([rows[p] for p in rng.choice(u, len(u))])
    boot.append(leaderboard(cf["cfa"][i], ids[i]) - leaderboard(cf["best_single"][i], ids[i]))
lo, hi = np.percentile(boot, [2.5, 97.5])
SEC = {"title": "In the leaderboard's own set-up", "lines": [
    "Every variant of all 217 experiments, averaged as the leaderboard does. For each fifth of the proteins, the choices were made on the other four fifths.", "",
    "| | Average Spearman |", "|---|---|", *[f"| {c} (ours; leaderboard file: {PUB.get(c, '-')}) | {single[c]:.3f} |" for c in top],
    f"| Best single predictor, chosen on the other proteins | {theirs['best_single']:.4f} |", f"| **CFA's choice, chosen on the other proteins** | **{theirs['cfa']:.4f}** |", "",
    f"CFA minus the best single: {theirs['cfa'] - theirs['best_single']:+.4f}, 95% interval [{lo:+.4f}, {hi:+.4f}] (1,000 resamples of the proteins); "
    f"better in {(d > 0).sum()} of {len(d)} experiments. CFA's choice per fifth: " + "; ".join(p["cfa"] for p in picks) + "."]}

# 3. the main run: at most 5,000 variants per experiment
keep = np.sort(np.concatenate([rng.choice(i, min(len(i), CAP), replace=False) for i in D.groupby("assay", observed=True).indices.values()]))
E = D.iloc[keep].reset_index(drop=True)
del D
run_grouped("BIO-13", "Protein fitness, 95 published predictors", E[systems], E.DMS_score, E.assay.astype(str), "q_spearman", HERE, unit="experiments",
            ready=f"The scores of {len(systems)} published predictors, as ProteinGym collected them.", blocks=ref.UniProt_ID.to_dict(),
            paper="Notin P. et al. (2023). ProteinGym: large-scale benchmarks for protein design and fitness prediction. NeurIPS Datasets and Benchmarks; leaderboard v1.3",
            published={f"leaderboard, {k}": v for k, v in PUB.items()},
            reproduced={f"{c}, every variant, the leaderboard's average": round(single[c], 3) for c in top}
            | {"best single predictor, chosen on other proteins, the leaderboard's average": round(theirs["best_single"], 4),
               "CFA's choice, chosen on other proteins, the leaderboard's average": round(theirs["cfa"], 4)},
            why_splits="ten more random splits of the proteins", sections=[SEC],
            notes=[f"At most {CAP:,} variants per experiment in this run.", "Left out because they leave more than 5% of the variants unscored: " + (", ".join(out) or "none") + "."])

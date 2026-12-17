"""BIO-19: the measured binding affinity (pK) of a protein-ligand complex from the predictions of 17 published scoring
models, on the CASF-2016 core set (285 complexes).

Combinatorial fusion's home ground in chemistry: Yang, Chen, Shen, Kristal and Hsu (2005) fused docking scoring functions
and set the lab's two conditions for when fusion helps (each system must perform well, and they must differ). The scores
here are not ours: a reproducibility audit (Eaves, Needs and Woldring, Michigan State University) re-ran 17 published
pipelines on the same 285 complexes and released every per-complex prediction under CC0.

In run order:
  1. download the audit's per-complex predictions and its bootstrap summary of each model's own scoring power
  2. items: the complexes every one of the 17 models scored; systems: the 17 models' predicted pK
  3. choose on the training part (80%), test once on the remaining 20%; 285 complexes is small data, so ten more splits
     are run and the corrected resampled t-test is given
  4. measure: Pearson correlation of predicted and measured pK (CASF's "scoring power"), and RMSE in pK units
  5. besides the best single model, each model's published correlation and the audit's reproduction are listed
Run: .venv/bin/python -I projects/Biology/BIO-19_protein_ligand_binding_affinity_from_17/run.py"""
import json
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.core import search
from cfa.units import section

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
REPO = "https://raw.githubusercontent.com/WoldringLabMSU/PLBAP_Reproducibility/main/"

P = pd.read_csv(fetch(REPO + "2026-04-02_CASF2016_AllModels_PredsAndTimes.csv", "BIO-19"))
B = pd.read_csv(fetch(REPO + "analysis/results/performance_bootstrap_summary.csv", "BIO-19"))
lit = pd.read_csv(fetch(REPO + "plbap_reports.csv", "BIO-19"))
wide = P.pivot_table(index="pdbid", columns="Model", values="pK_predicted")
truth = P.groupby("pdbid").pK_true.first()
secs = P.groupby("Model").t_tot_s.sum().to_dict()
full = wide.dropna()                                                  # complexes every model scored
y = truth.reindex(full.index).to_numpy(float)
print(f"{len(wide)} complexes x {wide.shape[1]} models; {len(full)} complexes scored by all "
      f"({wide.isna().sum().sum()} predictions missing); pK from {y.min():.2f} to {y.max():.2f}")

# the published correlation of each model (from its own paper) and the audit's reproduction of it
pcc = B[B.metric == "pcc"].set_index("Model").value
key = {m: next((s for s in lit.model_name if s.lower().replace("_", "").replace("-", "") == m.lower().replace("_", "").replace("-", "")), None)
       for m in full.columns}
rep = lit.set_index("model_name").reported__pearson_r
published = {f"{m} (published)": float(rep[key[m]]) for m in full.columns if key[m] in rep.index and pd.notna(rep[key[m]])}
reproduced = {f"{m} (the audit's rerun, all 285)": round(float(pcc[m]), 4) for m in full.columns if m in pcc.index}

run_project("BIO-19", "Binding affinity (pK) of CASF-2016 complexes, 17 published scoring models", full.reset_index(drop=True), y,
            "regression", "pearson", HERE, extra=("rmse",),
            ready="The predicted pK of 17 published protein-ligand scoring models, re-run on the same complexes by the "
                  "reproducibility audit; higher = stronger predicted binding. Nothing is trained here.",
            paper="Su M., Yang Q., Du Y., Feng G., Liu Z., Li Y. and Wang R. (2019). Comparative Assessment of Scoring Functions: "
                  "The CASF-2016 Update. Journal of Chemical Information and Modeling 59(2), 895-913; the predictions fused here are "
                  "from the audit of Eaves J.N., Needs A. and Woldring D.R., Reproducibility of Protein-Ligand Binding Affinity "
                  "Prediction Models on CASF-2016 (github.com/WoldringLabMSU/PLBAP_Reproducibility, CC0)",
            published=published, reproduced=reproduced,
            notes=["CASF calls the correlation of predicted and measured affinity the scoring power; it is the number every one of "
                   "these papers reports, so the published values are listed above beside the audit's rerun of the same pipelines.",
                   "The audit found that only 9 of the 17 reruns reproduced the published correlation; several models score far "
                   "lower here than in their papers. The fusion is over the reruns, which are the scores that exist per complex.",
                   "CASF-2016's 285 complexes come in 57 clusters of five by protein target, which the published cluster file (the "
                   "PDBbind site answers scripts with HTTP 403) would be needed to rebuild; the bootstrap here draws complexes, not "
                   "clusters, so a cluster's five complexes can fall on both sides of a split.",
                   "Predictions are already in the target's units (pK), so the second comparison below fuses them in their own units: "
                   "score combinations are weighted means of the predicted pK."])

z, R = np.load(HERE / "arrays.npz"), json.loads((HERE / "results.json").read_text())
Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "pearson", R["names"], {}, None)
Lu = Lu[:next((i for i, l in enumerate(Lu) if l.startswith("| Against")), len(Lu))]      # no benchmark of its own to add
(HERE / "units.json").write_text(json.dumps(U, indent=1))
# every complex scored by choices made on the other complexes (five folds), so CFA can be set beside the published
# correlations, which are all over the whole core set
S17 = full.to_numpy(float)
fold = np.random.default_rng(0).permutation(len(S17)) % 5
pred = {p: np.empty(len(S17)) for p in ("best_single", "cfa")}
picks = []
for f in range(5):
    b, a = np.flatnonzero(fold == f), np.flatnonzero(fold != f)
    Rf = search(S17[a], S17[b], y[a], y[b], "regression", "pearson", list(full.columns), n=6)
    for q in pred:
        pred[q][b] = Rf["_preds"][q]
    picks.append(f"{Rf['picks']['cfa']['type']} of {'+'.join(Rf['picks']['cfa']['group'])}")
r = {q: float(np.corrcoef(y, v)[0, 1]) for q, v in pred.items()}
best_pub = max(published.items(), key=lambda kv: kv[1])
best_rerun = max(reproduced.items(), key=lambda kv: kv[1])
Lx = ["", "## Every complex, scored by choices made on the other complexes", "",
      f"The published correlations are over the whole core set, so here every one of the {len(S17)} complexes is scored by a "
      "choice made on the other four fifths (five folds), as in BIO-13 and CYB-15.", "",
      "| Over all complexes | Pearson correlation |", "|---|---|",
      f"| Best single model, chosen on the other folds | {r['best_single']:.4f} |",
      f"| CFA's choice, chosen on the other folds | {r['cfa']:.4f} |",
      f"| Best of the audit's reruns ({best_rerun[0].split(' (')[0]}) | {best_rerun[1]:.4f} |",
      f"| Best published value ({best_pub[0].split(' (')[0]}, from its own paper) | {best_pub[1]:.4f} |", "",
      "CFA's choice per fold: " + ", ".join(picks) + "."]
(HERE / "crossfit.json").write_text(json.dumps({"pearson": r, "picks": picks, "best_rerun": best_rerun, "best_published": best_pub}, indent=1))
with open(HERE / "RESULTS.md", "a") as f:
    f.write("\n".join(Lu + Lx) + "\n")
print("\n".join(Lu[2:] + Lx))

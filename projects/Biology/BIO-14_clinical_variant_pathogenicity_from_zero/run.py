"""BIO-14: is a human protein variant pathogenic or benign (ClinVar)? ProteinGym v1.3, clinical substitutions: 62,727 variants
in 2,525 genes, each scored by published predictors. The predictors are the scoring systems; nothing is trained here.
  zero_shot/  the 13 predictors that never learned from clinical labels: five protein models built on alignments or language
              models (PoET, TranceptEVE, GEMME, EVE, ESM-1b) and eight older tools (SIFT, PROVEAN, PrimateAI, ...)
  all/        those and 17 predictors trained on clinical labels (some of the same variants may be in their training data, so
              their scores are optimistic; kept as a second look, not as the result)
Measure, as on the leaderboard: the AUC inside each gene, averaged over the genes that have both classes.
Paper: Notin et al. (2023), ProteinGym. Numbers: the leaderboard file in its repository.
Run: .venv/bin/python -I projects/Biology/BIO-14_*/run.py"""
import io
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.grouped import Groups, run_grouped
from cfa.run import index

HERE = Path(__file__).resolve().parent
B = "https://marks.hms.harvard.edu/proteingym/ProteinGym_v1.3"
G = "https://raw.githubusercontent.com/OATML-Markslab/ProteinGym/main"
ZERO = ["PoET", "TranceptEVE_L", "GEMME", "EVE", "ESM1b", "Provean", "SIFT", "SIFT4G", "MutationAssessor", "MutPred", "PrimateAI", "LIST-S2", "LRT"]
PUB = {"PoET": 0.920, "TranceptEVE_L": 0.920, "GEMME": 0.919, "EVE": 0.914, "ESM1b": 0.892, "Provean": 0.886, "SIFT": 0.878, "SIFT4G": 0.877,
       "MutationAssessor": 0.877, "MutPred": 0.875, "PrimateAI": 0.855, "LIST-S2": 0.842, "LRT": 0.805}

# 1. every gene's file into one table
z = zipfile.ZipFile(fetch(f"{B}/zero_shot_clinical_substitutions_scores.zip", "BIO-14"))
D = pd.concat([pd.read_csv(io.BytesIO(z.read(n))).drop(columns=["Unnamed: 0", "protein", "protein_sequence", "mutated_sequence"], errors="ignore")
               .assign(gene=n.removesuffix(".csv")) for n in z.namelist()], ignore_index=True)
D["y"] = (D.DMS_bin_score == "Pathogenic").astype(int)
both = D.groupby("gene").y.transform("nunique") == 2
print(f"{len(D):,} variants in {D.gene.nunique():,} genes; {D[both].gene.nunique():,} genes have both classes ({both.sum():,} variants)")
D = D[both].reset_index(drop=True)
systems = [c for c in D.columns if c not in ("gene", "y", "mutant", "DMS_bin_score")]

# 2. every score points the same way (higher = more pathogenic) and has no gaps
rep, X = {}, {}
for c in systems:
    s = D[c]
    ok = s.notna()
    v = D[ok].groupby("gene").y.transform("nunique") == 2          # as on the leaderboard: genes with both classes among the scored variants
    d = D[ok][v]
    auc = Groups(d[[c]].to_numpy(), d.y, d.gene, "q_auc").value(d[c].to_numpy()[np.argsort(d.gene.to_numpy(), kind="stable")]).mean()
    sign = 1 if auc >= 0.5 else -1                                 # the files mix "higher = fitter" and "higher = damaging"
    rep[c] = max(auc, 1 - auc)
    s = s * sign
    X[c] = s.fillna(s.groupby(D.gene).transform("median")).fillna(s.median())   # a missing score: the predictor's middle score in that gene
X = pd.DataFrame(X)
print("per-gene AUC, ours against the leaderboard:", {c: (round(rep[c], 3), PUB.get(c)) for c in systems})

PAPER = "Notin P. et al. (2023). ProteinGym: large-scale benchmarks for protein design and fitness prediction. NeurIPS Datasets and Benchmarks; leaderboard v1.3"
for sub, cols, title in (("zero_shot", ZERO, "Variant pathogenicity, 13 predictors without clinical labels"),
                         ("all", systems, "Variant pathogenicity, all 30 predictors (17 trained on clinical labels)")):
    run_grouped("BIO-14", title, X[cols], D.y, D.gene, "q_auc", HERE / sub, unit="genes", paper=PAPER,
                ready=f"The scores of {len(cols)} published predictors, as ProteinGym collected them.",
                published={f"leaderboard, {c}": PUB[c] for c in ZERO[:5]},
                reproduced={f"{c}, over every gene with both classes": round(rep[c], 3) for c in ZERO[:5]},
                notes=["A variant that a predictor did not score gets that predictor's middle score in the gene (its median), so every "
                       "combination is tested on the same variants. Share of variants scored: "
                       + ", ".join(f"{c} {D[c].notna().mean():.0%}" for c in cols) + "."]
                + (["The 17 predictors trained on clinical labels may have seen some of these variants, so this run is optimistic."] if sub == "all" else []))
index(HERE, "BIO-14: clinical variant pathogenicity (ProteinGym)")

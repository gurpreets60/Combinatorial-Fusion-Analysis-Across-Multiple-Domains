"""CHM-10: the formation energy (eV/atom) of a candidate inorganic crystal, from the predictions of 82 machine-learned
energy models submitted to Matbench Discovery (Riebesell et al. 2025, Nature Machine Intelligence).

Every model was trained by its own authors on the Materials Project and asked for one energy per material of the WBM test
set, so the 82 systems are ready-made scores of the same materials in the same physical units. In run order:
  1. download each model's prediction file (one gzipped CSV per model, material_id and e_form_per_atom) and the WBM summary
     (the DFT formation energy and the energy above the convex hull of every material)
  2. keep the materials every one of the 82 models predicted, and leave out the few where any model's relaxation diverged
  3. one random 80/20 split: the first part chooses the combination, the second is scored once
  4. the usual CFA run (scaled scores and a fitted line), then the same fusion in the models' own units (weighted means of
     the predicted energies), the design that suits predictions already in the target's units
  5. the benchmark's own question: is the material on the hull? Predicted energy above the hull = the DFT value plus the
     model's energy error, as Matbench Discovery computes it; F1, precision, recall and the discovery acceleration factor
  6. every material scored by choices made on the other four fifths (five folds), the leaderboard's own setting
Run: .venv/bin/python -I projects/Others/CHM-10_crystal_stability_from_many_machine_lear/run.py"""
import json
import re
import urllib.request
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.core import search
from cfa.data import UA
from cfa.units import UnitOutcome, UnitScales, section

HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data" / "CHM-10"
ART = "https://api.figshare.com/v2/articles/"
TRUTH = "https://ndownloader.figshare.com/files/71653870"      # wbm/2026-11-19-wbm-summary.csv.gz
MARGIN = 5.0            # eV/atom outside the DFT range: a diverged relaxation, not a prediction


def figshare(article):
    with urllib.request.urlopen(urllib.request.Request(ART + article, headers=UA), timeout=90) as r:
        return json.load(r)["files"]


def predictions():
    """One column per model variant, one row per material: the newest submitted prediction file of each."""
    store = DATA / "wide.pkl"
    if store.exists():
        return pd.read_pickle(store)
    best = {}
    for f in figshare("28187990"):
        m = re.match(r"^models/([^/]+)/([^/]+)/(?:[^/]+/)?(\d{4}-\d{2}-\d{2})-discovery\.csv\.gz$", f["name"])
        if m:
            key = m.group(2).replace(".", "-").lower()
            if key not in best or m.group(3) > best[key][0]:
                best[key] = (m.group(3), f["download_url"])
    cols = {name: pd.read_csv(fetch(url, "CHM-10", f"preds/{name}.csv.gz")).set_index("material_id").iloc[:, 0]
            for name, (_, url) in sorted(best.items())}
    W = pd.DataFrame(cols)
    W.to_pickle(store)
    return W


W = predictions()
truth = pd.read_csv(fetch(TRUTH, "CHM-10", "wbm-summary.csv.gz"),
                    usecols=["material_id", "e_form_per_atom_mp2020_corrected", "e_above_hull_mp2020_corrected_ppd_mp"]).set_index("material_id")
full = W.dropna()                                              # the materials every model predicted
y_all = truth.e_form_per_atom_mp2020_corrected.reindex(full.index)
lo, hi = y_all.min() - MARGIN, y_all.max() + MARGIN
diverged = ((full < lo) | (full > hi)).any(axis=1)
full, y = full[~diverged], y_all[~diverged].to_numpy(float)
hull = truth.e_above_hull_mp2020_corrected_ppd_mp.reindex(full.index).to_numpy(float)
stable = hull < 0
print(f"{len(W):,} materials x {W.shape[1]} models; every model predicted {int(W.notna().all(axis=1).sum()):,}; "
      f"{int(diverged.sum())} left out as diverged relaxations (outside [{lo:.2f}, {hi:.2f}] eV/atom); "
      f"{len(full):,} kept, {stable.mean():.1%} of them on the hull")
own = (full.sub(y, axis=0)).abs().mean().sort_values()
print("MAE eV/atom, the five best and the three worst of the 82 models:")
print(pd.concat([own.head(5), own.tail(3)]).round(4).to_string())

run_project("CHM-10", f"Formation energy of a candidate crystal, {full.shape[1]} machine-learned energy models",
            full.reset_index(drop=True), y, "regression", "mae", HERE, extra=("rmse",),
            ready=f"The predicted formation energy (eV/atom) of {full.shape[1]} models submitted to Matbench Discovery, one "
                  "per material of the WBM test set; each model was trained by its own authors on the Materials Project.",
            paper="Riebesell J., Goodall R.E.A., Benner P., Chiang Y., Deng B., Ceder G., Asta M., Lee A.A., Jain A. and "
                  "Persson K.A. (2025). A framework to evaluate machine learning crystal stability predictions. Nature "
                  "Machine Intelligence 7, 836-847 (doi 10.1038/s42256-025-01055-1). The predictions fused here are the "
                  "authors' own submissions, released on figshare.",
            published={"F1 of the stability decision, the paper's universal interatomic potentials": "0.57 to 0.82",
                       "discovery acceleration factor, the paper's best": "up to 6x"},
            reproduced={f"{k} (its own MAE on these materials, eV/atom)": round(v, 4) for k, v in own.head(5).items()},
            notes=["Matbench Discovery asks a classification question (is the material on the convex hull?) from a regression "
                   "prediction (its formation energy). This run fuses the energies, which is what the models produce, and the "
                   "stability decision is scored further down exactly as the benchmark computes it.",
                   f"Five models have a diverged relaxation among their predictions: the {int(diverged.sum())} materials where "
                   f"any model fell outside the DFT range by more than {MARGIN:.0f} eV/atom are left out, rather than any "
                   "model's numbers being clipped. The count hardly depends on the margin (31 materials at 2 eV/atom, 20 at "
                   "50), so this is not a tuned threshold. Two models (sevennet-0 and grace-2l-mptrj) still carry errors of "
                   "10^16 eV/atom and more from relaxations that ran away on materials that are kept; nothing is done about "
                   "them, and the selection's own test against the training mean is what drops them.",
                   "The 82 columns are model variants, not 82 independent ideas: several families submitted two or more "
                   "(DPA-3 and DPA-4 in eight variants, GRACE in five, Allegro, eSEN, MatRIS and SevenNet in two or three), "
                   "usually the same architecture trained on a different data set. Variants of one family should be alike, "
                   "which is what cognitive diversity is for.",
                   "WBM is one test set, not a train/test split: every model was trained on the Materials Project and none of "
                   "them saw these materials. The 80/20 split here only separates the materials that choose the combination "
                   "from the materials it is judged on."])

z, R = np.load(HERE / "arrays.npz"), json.loads((HERE / "results.json").read_text())
test = z["test"]
Lu, U = section(z["SA"], z["SB"], z["yA"], z["yB"], "mae", R["names"], {}, None)
Lu = Lu[:next((i for i, l in enumerate(Lu) if l.startswith("| Against")), len(Lu))]
(HERE / "units.json").write_text(json.dumps(U, indent=1))

# ------------------------------------------------- the benchmark's own question: is the material on the convex hull?
hull_te, stab_te, y_te = hull[test], stable[test], y[test]
share = float(stab_te.mean())


def stability(pred_energy):
    """F1, precision, recall and the discovery acceleration factor of 'predicted to lie on the hull'.
    As in Matbench Discovery: a model's predicted energy above the hull is the DFT value plus the model's energy error."""
    pred = (hull_te + (pred_energy - y_te)) < 0
    tp = int((pred & stab_te).sum())
    prec = tp / max(int(pred.sum()), 1)
    rec = tp / max(int(stab_te.sum()), 1)
    f1 = 0.0 if prec + rec == 0 else 2 * prec * rec / (prec + rec)
    return dict(f1=f1, precision=prec, recall=rec, daf=prec / share, mae=float(np.abs(pred_energy - y_te).mean()))


rows = {n: stability(full[n].to_numpy(float)[test]) for n in own.head(5).index}
single, cfa = U["best_single"], U.get("cfa")
rows[f"best single, chosen on the choosing part ({single['system']})"] = stability(full[single["system"]].to_numpy(float)[test])
if cfa:
    Su = search(z["SA"], z["SB"], z["yA"], z["yB"], "regression", "mae", R["names"], n=6,
                sc=UnitScales(z["SA"], z["SB"], z["yA"]), out=UnitOutcome("regression", "mae", z["yA"], z["yB"]))
    rows[f"CFA in the models' own units ({cfa['choice']})"] = stability(Su["_preds"]["cfa"])
L = ["", "## The benchmark's own question: is the material on the convex hull?", "",
     "Matbench Discovery scores a model by how well the energy it predicts separates the materials that lie on the convex hull "
     f"from those that do not. A model's predicted energy above the hull is the DFT value plus the model's energy error, as the "
     f"benchmark computes it. On the {len(test):,} test materials, {share:.1%} of which are on the hull (so a model without skill "
     f"that calls everything stable has precision {share:.3f} and a discovery acceleration factor of 1):", "",
     "| Energy | MAE (eV/atom) | F1 | Precision | Recall | Discovery acceleration |", "|---|---|---|---|---|---|"]
for name, m in rows.items():
    L.append(f"| {name} | {m['mae']:.4f} | {m['f1']:.4f} | {m['precision']:.4f} | {m['recall']:.4f} | {m['daf']:.2f} |")
L += ["", "The paper reports F1 between 0.57 and 0.82 for its universal interatomic potentials and a discovery acceleration "
          "factor of up to 6, on all of WBM rather than this test part."]
(HERE / "stability.json").write_text(json.dumps({"stable_share": share, "rows": rows}, indent=1))

# --------------------------------- every material scored by choices made on the others (five folds), as the leaderboard ranks
V = full.to_numpy(float)
fold = np.random.default_rng(0).permutation(len(V)) % 5
pred = {k: np.empty(len(V)) for k in ("best_single", "cfa")}
choices = []
for f in range(5):
    b, a = np.flatnonzero(fold == f), np.flatnonzero(fold != f)
    Rf = search(V[a], V[b], y[a], y[b], "regression", "mae", R["names"], n=6,
                sc=UnitScales(V[a], V[b], y[a]), out=UnitOutcome("regression", "mae", y[a], y[b]))
    for q in pred:
        pred[q][b] = Rf["_preds"][q]
    choices.append(f"{Rf['picks']['cfa']['type']} of {'+'.join(Rf['picks']['cfa']['group'])}")
cross = {k: float(np.abs(v - y).mean()) for k, v in pred.items()}
cross["best model's own MAE over the same materials"] = float(own.min())
Lc = ["", "## Every material, by choices made on the others", "",
      f"The leaderboard ranks a model over all of WBM, not over a test part, so the same is done here: five folds of the "
      f"{len(V):,} materials, and each fold's energy fused by a combination chosen on the other four. Both are in the models' "
      "own units (weighted means of the predicted energies).", "",
      "| Over all materials | MAE (eV/atom) |", "|---|---|",
      f"| best single model, chosen on the other folds | {cross['best_single']:.4f} |",
      f"| CFA's choice, chosen on the other folds | {cross['cfa']:.4f} |",
      f"| the best of the 82 models by its own MAE ({own.index[0]}) | {own.min():.4f} |", "",
      f"Choices, one per fold: {'; '.join(choices)}."]
(HERE / "crossfit.json").write_text(json.dumps({"mae": cross, "choices": choices}, indent=1))
print("\n".join(Lu + L + Lc))
with open(HERE / "RESULTS.md", "a") as f:
    f.write("\n".join(Lu + L + Lc) + "\n")

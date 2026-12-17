"""MAT-07: the signature of a knot from its hyperbolic invariants. 243,746 hyperbolic knots, each with eleven geometric
invariants (volume, Chern-Simons invariant, cusp volume, injectivity radius, short geodesic, translations, torsion degrees)
and its symmetry group; predict the signature, an even integer. This is the study that led to a theorem: a network found
that three of the invariants carry nearly all of the information, and the authors then proved that the "natural slope",
Re(longitudinal translation / meridional translation), is about twice the signature up to a correction term.
Two designs on the same split (cfa/views.py): the five models on every invariant pooled, and one model per kind of
invariant (the three the authors found salient, the rest of the geometry, the symmetry group) fused by CFA.
The authors' own rule, slope / 2 rounded to an even integer, is scored on the same test knots as a second reference.
Measure: accuracy (the signature exactly right), as in the paper; macro F1 also reported.
Run: .venv/bin/python -I projects/Mathematics/MAT-07_knot_signature_from_hyperbolic_invariant/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://storage.googleapis.com/maths_conjectures/knot_theory/knot_theory_invariants.csv",
                       "MAT-07"), index_col=0)
n_all = len(df)
# keep the signatures with enough knots to score a model out of fold: |signature| <= 10 (28 knots of 243,746 dropped)
counts = df["signature"].value_counts()
df = df[df["signature"].isin(counts[counts >= 50].index)].reset_index(drop=True)
sigs = sorted(df["signature"].unique())
y = df["signature"].map({s: i for i, s in enumerate(sigs)}).to_numpy()
classes = [f"signature {s:+d}" for s in sigs]

salient = ["longitudinal_translation", "meridinal_translation_imag", "meridinal_translation_real"]
geometry = ["chern_simons", "cusp_volume", "hyperbolic_adjoint_torsion_degree", "hyperbolic_torsion_degree",
            "injectivity_radius", "short_geodesic_imag_part", "short_geodesic_real_part", "volume"]
symmetry = [c for c in df.columns if c.startswith("Symmetry_")]
Xv = {"slope": df[salient], "geometry": df[geometry], "symmetry": df[symmetry].astype(float)}

# the paper's split: three quarters choose, an eighth validates, an eighth tests; the choosing and validating knots are
# the training part here (every choice is made on them, out of fold), and the test eighth is scored once
rs = np.random.RandomState(2)
tr, rest = train_test_split(np.arange(len(df)), random_state=rs)
val, te = train_test_split(rest, test_size=0.5, random_state=rs)
order = np.r_[np.sort(np.r_[tr, val]), np.sort(te)]
Xv = {k: v.iloc[order].reset_index(drop=True) for k, v in Xv.items()}
d = df.iloc[order].reset_index(drop=True)
y = y[order]
test = np.arange(len(d) - len(te), len(d))

# the authors' rule, scored on the same test knots: the natural slope halved, rounded to an even integer in range
slope = (d["longitudinal_translation"] / (d["meridinal_translation_real"] + 1j * d["meridinal_translation_imag"])).to_numpy()
lo, hi = min(sigs), max(sigs)
guess = np.clip(2 * np.round(slope.real / 2 / 2), lo, hi)
rule = float((guess[test] == d["signature"].to_numpy()[test]).mean())
rule_all = float((guess == d["signature"].to_numpy()).mean())

two_designs(
    "MAT-07", "Knot signature from hyperbolic invariants", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The paper's split: three quarters of the knots choose and an eighth validates (both the training part "
                "here), the last eighth is tested once",
    labels={"slope": "the three invariants the paper found salient: longitudinal translation and the two parts of the "
                     "meridional translation",
            "geometry": "the other eight geometric invariants: volume, Chern-Simons, cusp volume, injectivity radius, "
                        "the short geodesic and the two torsion degrees",
            "symmetry": "the knot's symmetry group, as indicators"},
    paper="Davies A., Juhasz A., Lackenby M., Tomasev N. et al. (2021). Advancing mathematics by guiding human intuition "
          "with AI. Nature 600, 70-74; data and protocol from the authors' knot_theory notebook "
          "(github.com/google-deepmind/mathematics_conjectures)",
    published={"Davies et al. 2021, their feedforward network on all invariants (their notebook: about 80%)": 0.80,
               "Davies et al. 2021, their network on the three salient invariants alone (their notebook: about the same)": 0.80,
               "Davies et al. 2021, the natural-slope rule, rounded (their notebook: above 70%)": 0.70},
    reproduced={"The authors' own rule on our test knots: the natural slope halved, rounded to an even signature: accuracy":
                f"accuracy {rule:.4f} (all {len(d):,} knots: {rule_all:.4f})"},
    notes=[f"{n_all:,} knots in the authors' file; the {n_all - len(df)} with a signature seen fewer than 50 times "
           f"(|signature| of 12 or 14) are left out so that every signature can be scored out of fold, which leaves "
           f"{len(df):,} knots and {len(sigs)} signatures. The commonest signature, 0, covers "
           f"{counts[0] / len(df):.1%} of them, which is the level a model without skill reaches.",
           "The paper's measure is the share of knots whose signature is predicted exactly, and the signature is always "
           "even, so this is a classification over the even integers, as in the authors' own network.",
           "The authors' rule is not fitted on anything: it is the theorem's approximation, slope/2, rounded. It is "
           "scored here on the same test knots as everything else, so the comparison is exact rather than quoted.",
           "The three views are the paper's own division: the three invariants its saliency analysis singled out, the "
           "rest of the geometry, and the symmetry group. If the paper is right that the three carry nearly all of the "
           "information, the other two views should add little, and CFA over the views should not beat the pooled "
           "design by much."])

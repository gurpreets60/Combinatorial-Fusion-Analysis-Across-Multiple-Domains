"""BIO-16: which of 100 plant species a leaf comes from, from three descriptors of it: shape (a contour signature),
margin (edge detail) and texture (the interior), 64 values each. Two designs on the same splits:
  - pooled: five models on all 192 values at once,
  - views: one model per descriptor, fused by CFA (the paper's own design: it integrates the three probabilistically).
Measure: accuracy. 1,584 leaves of 99 species, so small data: the main split and ten more.
Run: .venv/bin/python -I projects/Biology/BIO-16_plant_species_from_three_leaf_descriptor/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, unzip
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/241/one+hundred+plant+species+leaves+data+set.zip", "BIO-16"))
d = d / "100 leaves plant species"
F = {k: pd.read_csv(d / f"data_{k}_64.txt", header=None) for k in ("Sha", "Mar", "Tex")}
print({k: v.shape for k, v in F.items()})

# the files carry no leaf number, so leaves are paired by their place inside a species (see the notes). Acer Campestre is
# one row short in the texture file, so that species' order cannot be trusted and it is left out.
drop = {s for k in F for s, n in F[k][0].value_counts().items() if n != 16}
print(f"left out, not 16 leaves in every file: {sorted(drop)}")
order = {}
for k, v in F.items():
    v = v[~v[0].isin(drop)].copy()
    v["i"] = v.groupby(0).cumcount()
    order[k] = v.sort_values([0, "i"], kind="mergesort").reset_index(drop=True)
species = order["Sha"][0]
assert all((order[k][0] == species).all() for k in order), "the three files must hold the same species in the same order"
classes = sorted(species.unique())
y = species.map({c: i for i, c in enumerate(classes)}).to_numpy()
Xv = {name: order[k].iloc[:, 1:65].astype(float).set_axis([f"v{i}" for i in range(64)], axis=1).reset_index(drop=True)
      for name, k in (("shape", "Sha"), ("margin", "Mar"), ("texture", "Tex"))}
print(f"{len(y)} leaves, {len(classes)} species, {np.bincount(y).min()} to {np.bincount(y).max()} leaves each; "
      f"{', '.join(f'{v}: {x.shape[1]} inputs' for v, x in Xv.items())}")

two_designs("BIO-16", "Plant species from three leaf descriptors (99 species)", Xv, y, "multiclass", "accuracy", HERE,
            class_names=classes, extra=("macro_f1",),
            labels={"shape": "a normalised contour signature", "margin": "a histogram of edge detail", "texture": "a histogram of the interior"},
            paper="Mallah C., Cope J. and Orwell J. (2013). Plant Leaf Classification Using Probabilistic Integration of Shape, "
                  "Texture and Margin Features. Signal Processing, Pattern Recognition and Applications (SPPRA)",
            published={"The paper is behind a paywall and no open copy gives its accuracy on this set, so there is no published "
                       "number to compare with; the paper's design (integrating the three descriptors) is the design of the views "
                       "half of this project": "not checked"},
            notes=["The data set was made for fusion: three weak and different descriptors of the same leaf, 16 leaves per species.",
                   "The three files carry no leaf number, and the shape file lists the species in a different order from the other "
                   "two, so a leaf's three descriptors are paired by their place inside its species (each file grouped by species, "
                   "then position). If a file's order inside a species differs, the three views then describe three leaves of one "
                   "species rather than one leaf; every leaf of a species carries the same label, so the labels are right either way, "
                   "and each view's own model is unaffected (it is trained and tested on its own rows).",
                   "Acer Campestre has 15 rows in the texture file and 16 in the others (the readme says 1,600 rows for each "
                   "feature), so that species is left out: 99 species, 1,584 leaves.",
                   "Three leaves per species fall in the test part, so accuracy moves in steps of about 0.003.",
                   "The three descriptors are 192 numbers of one leaf in one file, so they can simply be pooled, and one model "
                   "given all of them does better (0.9937) than CFA over the three views (0.9874). Fusing views pays when the "
                   "views cannot be pooled, as with different sites, sensors or laboratories, or a system that publishes only "
                   "a score; it is not a way to beat a model that already sees everything."])

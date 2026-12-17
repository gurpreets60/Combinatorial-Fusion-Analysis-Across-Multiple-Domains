"""BIO-08: frog species from call recordings (Brazil). 7,195 call syllables cut from 60 recordings of 10 species, 22 MFCC
features each; predict the species. Syllables from one recording stay together: a split is by recording.
Measure: accuracy; macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/BIO-08_frog_species_from_call_recordings/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip", "BIO-08"))
df = pd.read_csv(d / "Frogs_MFCCs.csv")
classes = df["Species"].value_counts().index.tolist()
y = df["Species"].map({c: i for i, c in enumerate(classes)}).to_numpy()
rec = df["RecordID"].to_numpy()
X = df.drop(columns=["Family", "Genus", "Species", "RecordID"])

run_project(
    "BIO-08", "Frog species from call recordings", X, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    groups=rec, class_names=classes,
    paper="Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a hierarchical "
          "classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212",
    published={"Colonna et al. 2016: hierarchical classification of the same syllables; no open copy of its numbers could be checked": "not checked"},
    notes=["Syllables of one recording are near copies of each other, so splits and folds keep a recording whole (60 "
           "recordings; some species have only 3 to 5). A random split of syllables would test on recordings the models "
           "already heard. Papers that split syllables at random report accuracies near 99%; they are not comparable.",
           "Species with few recordings can be missing from a training fold; the models then give that species 0.",
           "68 syllables in the rarest species: small by the rarest-class rule, so 10 extra splits."])

"""MS-28: frogs in three linked steps (Brazil; 7,195 call syllables cut from 60 recordings, 22 MFCC features each).
  Step 1: family (4)
  Step 2: genus (8), with step 1's class scores as inputs
  Step 3: species (10), with the class scores of steps 1 and 2
Each step: accuracy, with macro F1 also reported. Syllables of one recording stay together (splits and folds by
recording); the split is stratified by species, so every level is spread over both parts where the recordings allow it.
Chain design: cfa/chain.py. Compare with the flat species project BIO-08.
Phase 2: five very different models, selection by the knee of cognitive diversity only; 68 syllables in the rarest family,
so 10 extra splits.
Run: .venv/bin/python -I projects/Biology/MS-28_frogs_family_then_genus_then_species/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, unzip
from cfa.chain import run_chain

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip", "BIO-08"))
df = pd.read_csv(d / "Frogs_MFCCs.csv")
codes = {}
for level in ("Family", "Genus", "Species"):
    names = df[level].value_counts().index.tolist()
    codes[level] = (df[level].map({c: i for i, c in enumerate(names)}).to_numpy(), names)
X = df.drop(columns=["Family", "Genus", "Species", "RecordID"])
steps = [{"name": f"{i}_{level.lower()}", "title": level.lower(), "y": codes[level][0], "task": "multiclass",
          "metric": "accuracy", "extra": ("macro_f1",), "class_names": codes[level][1],
          "published": {f"Colonna et al. 2016: {level.lower()} level of their hierarchical classifier; no open copy of the numbers could be checked": "not checked"}}
         for i, level in enumerate(("Family", "Genus", "Species"), 1)]
run_chain("MS-28", "Frogs: family, then genus, then species", X, steps, HERE, groups=df["RecordID"].to_numpy(),
          split_y=codes["Species"][0], split_by="species",
          paper="Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a "
                "hierarchical classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212",
          notes=["60 recordings; some genera and species have only 3 to 5, so a class can be missing from a training fold "
                 "(the models then give it 0) or from the test part.",
                 "Papers that split syllables at random report accuracies near 99%; splits by recording are much harder and "
                 "not comparable with them (see BIO-08).",
                 "Each step predicts its own level; the steps' answers are not forced to agree (a species may be predicted "
                 "under another genus than the one step 2 chose)."])

"""MED-22: erythemato-squamous skin disease (Ankara). 366 patients, 12 clinical inputs (erythema, scaling, borders, itching,
...; family history; age) and 22 from the skin biopsy (melanin incontinence, acanthosis, parakeratosis, ...), mostly graded
0-3; predict one of six diseases: psoriasis (112), seborrheic dermatitis (61), lichen planus (72), pityriasis rosea (49),
chronic dermatitis (52), pityriasis rubra pilaris (20).
Measure: accuracy, as in Güvenir et al. (1998); macro F1 also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-22_erythemato_squamous_skin_disease/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.reproduce import fmt, kfold

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/33/dermatology.zip", "MED-22"))
df = pd.read_csv(d / "dermatology.data", header=None, na_values="?")
df.columns = [f"a{i}" for i in range(1, 34)] + ["age", "disease"]
y = df.pop("disease").to_numpy() - 1
classes = ["psoriasis", "seborrheic dermatitis", "lichen planus", "pityriasis rosea", "chronic dermatitis",
           "pityriasis rubra pilaris"]

rep = {m: kfold(df, y, "multiclass", m, ["accuracy"], folds=10) for m in ("nb", "knn")}
run_project(
    "MED-22", "Erythemato-squamous skin disease", df, y, "multiclass", "accuracy", HERE, phase=2, extra=("macro_f1",),
    class_names=classes,
    paper="Güvenir H.A., Demiröz G., İlter N. (1998). Learning differential diagnosis of erythemato-squamous diseases "
          "using voting feature intervals. Artificial Intelligence in Medicine 13(3), 147-165",
    published={"Güvenir et al. 1998: VFI5 accuracy, as cited by a 2022 paper (the original and its set-up could not be checked)": 0.962},
    reproduced={f"our {m}, 10-fold cross-validation": fmt(r) for m, r in rep.items()},
    notes=["VFI5 (voting feature intervals) is not among our models; naive Bayes is the closest in spirit (each input votes "
           "on its own).",
           "Age is missing for 8 patients: filled with the training median.",
           "366 rows: small, so 10 extra splits."])

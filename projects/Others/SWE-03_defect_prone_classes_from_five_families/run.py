"""SWE-03: does a Java class have a defect after release? The bug prediction benchmark of D'Ambros, Lanza & Robbes: Eclipse JDT
Core (997 classes), PDE UI (1,497), Equinox (324), Lucene (691) and Mylyn (1,862), each class described by six families of
metrics taken from different sources (the code itself, its change log, its past defects, how its metrics moved over time).
Two designs per system: all metrics together (five models), or one scoring system per family.
Paper: D'Ambros, Lanza & Robbes (2012), Empirical Software Engineering 17, 531-577.
Run: .venv/bin/python -I projects/Others/SWE-03_*/run.py [system ...]"""
import io
import sys
import zipfile
from pathlib import Path

import pandas as pd

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
SYSTEMS = {"eclipse": "Eclipse JDT Core", "pde": "Eclipse PDE UI", "equinox": "Equinox", "lucene": "Lucene", "mylyn": "Mylyn"}
TARGETS = ["bugs", "nonTrivialBugs", "majorBugs", "criticalBugs", "highPriorityBugs"]
LABELS = {"process": "change log: versions, fixes, authors, lines added and removed", "defects": "past defects by severity and priority",
          "code": "size, coupling, inheritance and complexity of the last version", "entropy_changes": "how scattered the changes were",
          "churn_code": "how much the code metrics moved over the versions", "entropy_code": "how scattered those moves were"}


def table(b):
    """A file of the benchmark: ' ; ' between columns, one row per class."""
    d = pd.read_csv(io.BytesIO(b), sep=";", skipinitialspace=True)
    d.columns = [c.strip().rstrip(":") for c in d.columns]
    d = d[[c for c in d if c and not c.startswith("Unnamed")]]
    return d.assign(classname=d.classname.str.strip()).drop_duplicates("classname").set_index("classname")


def load(s):
    get = lambda f: fetch(f"http://bug.inf.usi.ch/data/{s}/{f}", "SWE-03", f"{s}_{f}").read_bytes()
    z = {f: zipfile.ZipFile(io.BytesIO(get(f))) for f in ("churn.zip", "entropy.zip")}
    ck = table(get("single-version-ck-oo.csv"))
    V = {"process": table(get("change-metrics.csv")), "defects": table(get("bug-metrics.csv")), "code": ck,
         "entropy_changes": table(get("complexity-code-change.csv")),
         "churn_code": table(z["churn.zip"].read("churn/churn.csv")), "entropy_code": table(z["entropy.zip"].read("entropy/ent.csv"))}
    V = {v: d.drop(columns=[c for c in TARGETS if c in d]).reindex(ck.index).reset_index(drop=True).astype(float) for v, d in V.items()}
    return V, (ck.bugs.to_numpy() > 0).astype(int)


PAPER = ("D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. "
         "Empirical Software Engineering 17(4-5), 531-577")
if __name__ == "__main__":
    for s in sys.argv[1:] or SYSTEMS:
        V, y = load(s)
        print(s, {v: x.shape for v, x in V.items()}, f"{y.sum()} of {len(y)} classes with a defect")
        two_designs("SWE-03", f"Defect-prone classes, {SYSTEMS[s]}", V, y, "binary", "auc", HERE / s, labels=LABELS, paper=PAPER, extra=("ap",))

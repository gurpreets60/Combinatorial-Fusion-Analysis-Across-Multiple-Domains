"""Re-render every project's RESULTS.md and figures from its saved results.json and arrays.npz (after a change to the report
or the figures; nothing is retrained). Sections that a project's own script added to its RESULTS.md are kept. Derived summaries of the extra splits are recomputed from the stored splits.
Run: .venv/bin/python -I -m cfa.refresh"""
import json
from pathlib import Path

import numpy as np

from . import figures
from .core import Outcome, chance_level
from .run import one_vs_many, report

ROOT = Path(__file__).resolve().parents[1]

for f in sorted([*(ROOT / "projects").glob("*/*/results.json"), *(ROOT / "projects").glob("*/*/*/results.json"),
                 *(ROOT / "projects").glob("*/*/*/*/results.json")]):
    R = json.loads(f.read_text())
    out = f.parent
    if R.get("chance_test") is None and (out / "arrays.npz").exists():      # added 2026-12-13: no skill on the test part
        z = np.load(out / "arrays.npz")
        R["chance_test"] = chance_level(Outcome(R["task"], R["metric"], z["yA"], z["yB"], R["k"]), R["task"], R["metric"], z["yA"], R["k"])[1]
    if R.get("one_vs_many"):
        skipped = R["one_vs_many"].get("skipped_seeds", [])               # set by the run, not by one_vs_many: keep it
        R["one_vs_many"] = one_vs_many(R["one_vs_many"]["rows"], R["n_test"] / R["n_train"])
        R["one_vs_many"]["skipped_seeds"] = skipped
        figures.splits(R, f"{R['id']}: one split or {R['one_vs_many']['n']}", out / "figures" / "splits.png")
    if "cfa" in R["picks"]:                                       # as in run.py: no figures when CFA was not possible
        figures.combos(R, f"{R['id']} {R['title']}", out / "figures" / "combos.png")
        figures.knee(R["selection"], f"{R['id']}: cognitive diversity of every pair (Xu et al.'s selection)", out / "figures" / "knee.png")
        figures.cd_grid(R, f"{R['id']}: cognitive diversity", out / "figures" / "cd.png")
        if (out / "arrays.npz").exists():
            figures.rsc(R, np.load(out / "arrays.npz")["rsc_six"], f"{R['id']}: rank-score functions of the selected models", out / "figures" / "rsc.png")
    f.write_text(json.dumps(R, indent=1))
    new = report(R)
    old = (out / "RESULTS.md").read_text() if (out / "RESULTS.md").exists() else ""
    heads = {h for h in new.split("\n") if h.startswith("## ")}
    kept = [sec for sec in old.split("\n## ")[1:] if "## " + sec.split("\n")[0] not in heads]   # sections a project's script added
    (out / "RESULTS.md").write_text(new.rstrip("\n") + "".join("\n\n## " + sec.rstrip("\n") for sec in kept) + "\n")
    print("refreshed", R["id"])

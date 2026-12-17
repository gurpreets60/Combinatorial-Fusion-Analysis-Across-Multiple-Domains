"""Every finished project's table (inputs, answer, split, measure), saved once, so that a new experiment can run on all of
them without repeating each project's data cleaning.

How: each project's own run.py is executed on a scratch copy of its folder with training, reproduction and report writing
switched off, and what it hands to run_project is kept. Each table is then checked against the saved run: the same training
and test rows, the same answers. Projects without a table of inputs (ready-made scores, one model per view) and multi-step
chains are left out: the chains' first steps use the same data as single-step projects.

  .venv/bin/python -I -m cfa.tables          writes data/_tables/<domain>__<project>[__<sub>].pkl"""
from __future__ import annotations

import pickle
import runpy
import shutil
import sys
import tempfile
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
STORE = ROOT / "data" / "_tables"


class Stop(Exception):
    """Raised by a switched-off step that a script cannot go on without."""


class Nothing:
    """What a switched-off step returns: any attribute, item, call or sum of it is again nothing; it prints as ''."""
    __getattr__ = __getitem__ = __call__ = __add__ = __radd__ = __sub__ = __rsub__ = __mul__ = __rmul__ = lambda self, *a, **k: self
    __lt__ = __gt__ = __le__ = __ge__ = lambda self, o: False
    __iter__ = lambda self: iter(())
    __len__ = lambda self: 0
    __float__ = lambda self: 0.0
    __format__ = lambda self, spec: ""
    __setitem__ = lambda self, k, v: None


def export(script: Path, scratch: Path):
    """The run_project calls of one run.py: [(sub-folder, what it was given)]."""
    import cfa
    from cfa import chain, figures, reproduce, run
    got = []
    copy = scratch / script.parent.relative_to(ROOT)               # the same place in a copy of the tree, the data linked
    copy.mkdir(parents=True, exist_ok=True)
    if not (scratch / "data").exists():
        (scratch / "data").symlink_to(ROOT / "data")
    shutil.copy(script, copy / "run.py")

    def keep(pid, title, X, y, task, metric, outdir, **kw):
        sub = Path(outdir).relative_to(copy).as_posix()
        got.append(("" if sub == "." else sub, {"id": pid, "title": title, "X": X, "y": np.asarray(y), "task": task, "metric": metric,
                                                **{k: kw.get(k) for k in ("groups", "test_index", "phase", "seed", "scorer", "published", "reproduced", "class_names")}}))
        return Nothing()

    def stop(*a, **k):
        raise Stop
    saved = [(cfa, "run_project", cfa.run_project)]
    cfa.run_project = keep
    for mod, names, f in ((run, ("run_project",), keep), (run, ("rewrite", "index"), lambda *a, **k: None), (chain, ("run_chain",), stop),
                          (reproduce, ("holdout", "kfold", "nx2", "ordered", "official", "rolling", "summary", "_cv"), lambda *a, **k: Nothing()),
                          (reproduce, ("fmt",), lambda *a, **k: "")):
        for n in names:
            saved.append((mod, n, getattr(mod, n)))
            setattr(mod, n, f)
    err = None
    try:
        runpy.run_path(str(copy / "run.py"))
    except (Exception, Stop) as e:
        err = e
    finally:
        for mod, n, f in saved:
            setattr(mod, n, f)
    return got, err


def check(t, folder: Path):
    """Same rows and answers as the saved run?"""
    from .run import split
    z = np.load(folder / "arrays.npz")
    if t["test_index"] is not None:
        te = np.asarray(t["test_index"])
        tr = np.setdiff1d(np.arange(len(t["y"])), te)
    else:
        tr, te = split(t["y"], t["task"], t["groups"], seed=t["seed"] or 0)
    return (np.array_equal(tr, z["train"]) and np.array_equal(te, z["test"]) and np.array_equal(t["y"][tr], z["yA"])
            and np.array_equal(t["y"][te], z["yB"]))


def load_all():
    """{name: table} of every saved table (name = domain__project[__sub])."""
    return {f.stem: f for f in sorted(STORE.glob("*.pkl"))}


def read(path):
    with open(path, "rb") as fh:                                # written by this module on this machine, never downloaded
        return pickle.load(fh)


def main():
    only = sys.argv[1:]
    STORE.mkdir(parents=True, exist_ok=True)
    n, bad = 0, []
    with tempfile.TemporaryDirectory() as tmp:
        for script in sorted((ROOT / "projects").glob("*/*/run.py")):
            folder = script.parent
            if only and not any(folder.name.startswith(o) for o in only):
                continue
            t0 = time.time()
            got, err = export(script, Path(tmp))
            for sub, t in got:
                d = folder / sub if sub else folder
                if t["scorer"] is not None or not (d / "arrays.npz").exists():
                    continue
                t.pop("scorer")
                t["folder"] = d.relative_to(ROOT).as_posix()
                if not check(t, d):
                    bad.append(t["folder"])
                    continue
                name = "__".join([folder.parent.name, folder.name] + ([sub.replace("/", "_")] if sub else []))
                with open(STORE / f"{name}.pkl", "wb") as fh:
                    pickle.dump(t, fh)
                n += 1
            why = "a chain, left out" if isinstance(err, Stop) else f"after the capture: {type(err).__name__} {err}"[:120] if err else ""
            print(f"{folder.name[:50]:50s} {len(got)} table(s) {time.time() - t0:5.1f} s  {why}", flush=True)
    print(f"{n} tables in {STORE}; not the same rows as the saved run: {bad or 'none'}")


if __name__ == "__main__":
    main()

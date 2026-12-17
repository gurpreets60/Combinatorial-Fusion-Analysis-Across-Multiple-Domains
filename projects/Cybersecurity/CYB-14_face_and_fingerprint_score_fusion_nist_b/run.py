"""CYB-14: is a pair of biometric samples from the same person? NIST BSSR1: similarity scores released by NIST for research on
score fusion (two commercial face matchers of 2002, C and G; one fingerprint matcher, V, on the left and the right index
finger). Every user sample is compared with every enrolled person.
  multimodal/   517 people, both face matchers and both fingers: 267,289 comparisons
  fingerprint/  6,000 people, left and right index finger
  face/         3,000 people with two samples each, face matchers C and G
Nothing is trained: the matchers' scores are the scoring systems. The paper's set-up is ours: half of the genuine and half of
the impostor scores at random to choose, the other half to test, 20 times; genuine accept rate at a false accept rate of
0.01%. The two big sets keep every genuine pair and 1 million impostor pairs drawn at random.
Paper: Nandakumar, Chen, Dass & Jain (2008); its numbers read in the first author's open thesis (Michigan State University).
Run: .venv/bin/python -I projects/Cybersecurity/CYB-14_*/run.py"""
import re
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip
from cfa.run import index

HERE = Path(__file__).resolve().parent
ROOT = unzip(fetch("https://www.nist.gov/system/files/documents/2017/01/09/bssr1.zip", "CYB-14"))
ROOT = next(ROOT.rglob("README.html")).parent


def people(xml):
    """(sample name, subject) of every entry, in file order."""
    return re.findall(r'name="([^"]+)" subject_id="([^"]+)"', xml.read_text())


def read(sims, names, n):
    """Scores of every user sample (row) against every enrolled person (column); kept as one array after the first read."""
    f = ROOT / ("_".join(sims.relative_to(ROOT).parts) + ".npy")
    if not f.exists():
        out = np.empty((len(names), n), np.float32)
        for i, s in enumerate(names):                            # a title (two words), how many scores, then one score a line
            out[i] = np.array((sims / s).read_bytes().split()[3:3 + n], dtype=float)
        np.save(f, out)
    return np.load(f)


def load(part, systems):
    """One row per comparison: the systems' scores, genuine or not, and the user. Every genuine pair; at most 1 million impostors."""
    cols, keep, who = {}, None, None
    for name, (tree, s) in systems.items():
        u, e = people(ROOT / part / "sets" / s / "users.xml"), people(ROOT / part / "sets" / s / "enrollees.xml")
        if keep is None:
            same = np.array([a[1] for a in u])[:, None] == np.array([b[1] for b in e])[None]
            g, imp = np.flatnonzero(same), np.flatnonzero(~same)
            if len(imp) > 1_000_000:
                imp = np.sort(np.random.default_rng(0).choice(imp, 1_000_000, replace=False))
            keep = np.sort(np.r_[g, imp])
            y, user = same.ravel()[keep].astype(int), keep // len(e)
            who = [a[1] for a in u], [b[1] for b in e]
        assert who == ([a[1] for a in u], [b[1] for b in e])      # every matcher compares the same people in the same order
        cols[name] = read(ROOT / part / "sims" / "dos" / tree, [a[0] for a in u], len(e)).ravel()[keep]
    return pd.DataFrame(cols), y, user


PAPER = ("Nandakumar K., Chen Y., Dass S.C., Jain A.K. (2008). Likelihood ratio-based biometric score fusion. IEEE Transactions on "
         "Pattern Analysis and Machine Intelligence 30(2), 342-347; numbers read in Nandakumar's open thesis (2008), Table 3.1")
RUNS = {
    "multimodal": ("Face and fingerprint (517 people, four matchers)", "fing_x_face",
                   {"face C": ("face/C", "dos"), "face G": ("face/G", "dos"), "left index": ("li/V", "dos"), "right index": ("ri/V", "dos")}, (0.853, 0.991)),
    "fingerprint": ("Two index fingers (6,000 people, one matcher)", "fing_x_fing",
                    {"left index": ("li/V", "dos/li"), "right index": ("ri/V", "dos/ri")}, (0.835, 0.914)),
    "face": ("Two face matchers (3,000 people)", "face_x_face", {"face C": ("face/C", "dos"), "face G": ("face/G", "dos")}, (0.712, 0.772))}
if __name__ == "__main__":
    for sub, (title, part, systems, (single, lr)) in RUNS.items():
        X, y, user = load(part, systems)
        print(sub, X.shape, y.sum(), "genuine")
        run_project("CYB-14", title, X, y, "binary", "gar4", HERE / sub, test_size=0.5, repeats=19, cluster=user, extra=("auc",),
                    ready=f"The similarity scores of {len(systems)} matchers, as NIST released them.",
                    why_splits="the paper's set-up: 20 random halves", paper=PAPER,
                    published={"Nandakumar et al. 2008, best single matcher (mean of 20 random halves)": single,
                               "... their likelihood-ratio fusion": lr},
                    notes=["The bootstrap draws whole user samples, since one sample takes part in many comparisons."]
                    + ([] if part == "fing_x_face" else ["All genuine pairs, and 1 million of the impostor pairs drawn at random."]))
    index(HERE, "CYB-14: face and fingerprint score fusion (NIST BSSR1)")

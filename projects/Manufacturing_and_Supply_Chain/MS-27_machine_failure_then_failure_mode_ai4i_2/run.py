"""MS-27: machine failure, then its failure mode (AI4I 2020, a synthetic data set modelled on a real milling process;
10,000 process records, 6 inputs: product quality type, air and process temperature, rotational speed, torque, tool wear).
  Step 1: failure or not (339 failures); measure F1 (the cut chosen on training), with AUC and average precision
  Step 2: which mode, for the 306 failures with exactly one known mode (heat dissipation 106, power 80, overstrain 78,
          tool wear 42), with step 1's score as an input; measure accuracy, with macro F1
End to end: of the test failures with one known mode, the share that step 1 flags as a failure and step 2 gives the right
mode, for the chain passing CFA's choice on and the chain passing the best single model on.
Chain design: cfa/chain.py. 339 failures: small, so 10 extra splits.
Run: .venv/bin/python -I projects/Manufacturing_and_Supply_Chain/MS-27_machine_failure_then_failure_mode_ai4i_2/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, unzip
from cfa.chain import run_chain

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip", "MFG-01"))
df = pd.read_csv(d / "ai4i2020.csv")
modes = ["HDF", "PWF", "OSF", "TWF"]                             # by frequency among single-mode failures
mode_names = ["heat dissipation", "power", "overstrain", "tool wear"]
failure = df["Machine failure"].to_numpy()
n_modes = df[modes + ["RNF"]].sum(axis=1).to_numpy()
one = (failure == 1) & (n_modes == 1) & (df["RNF"].to_numpy() == 0)
mode = np.where(one, df[modes].to_numpy().argmax(axis=1), 0)
strata = np.where(failure == 0, 0, np.where(one, 1 + mode, 5))   # no failure, each single mode, other failures
X = df.drop(columns=["UDI", "Product ID", "Machine failure", "TWF", "HDF", "PWF", "OSF", "RNF"])


def caught(runs, seeds):
    """Of the test failures with one known mode: flagged by step 1 (its labels, cut chosen on training) and given the right
    mode by step 2, in each chain."""
    data = []
    for s in seeds:
        row = {"seed": s}
        for pick in ("cfa", "best_single"):
            R1, R2 = runs[s][pick][0]
            p1 = R1["_preds"]["cfa" if pick == "cfa" and "cfa" in R1["picks"] else "best_single"]
            p2 = R2["_preds"]["cfa" if pick == "cfa" and "cfa" in R2["picks"] else "best_single"]
            flagged = p1[np.searchsorted(R1["_te"], R2["_te"])] == 1
            right = p2 == R2["_yB"]
            row[pick] = {"n": int(len(right)), "flagged": int(flagged.sum()), "flagged_and_right": int((flagged & right).sum())}
        data.append(row)
    one_split = data[0]
    pct = lambda r, key: f"{r[key]} ({100 * r[key] / r['n']:.0f}%)"
    lines = ["| Chain | Test failures with one known mode | Flagged as a failure by step 1 | ... and given the right mode by step 2 |",
             "|---|---|---|---|"]
    for pick, name in (("cfa", "CFA's choice at both steps"), ("best_single", "best single model at both steps")):
        r = one_split[pick]
        lines.append(f"| {name} | {r['n']} | {pct(r, 'flagged')} | {pct(r, 'flagged_and_right')} |")
    if len(data) > 1:
        share = lambda pick: np.array([r[pick]["flagged_and_right"] / r[pick]["n"] for r in data])
        c, b = share("cfa"), share("best_single")
        lines += ["", f"Over {len(data)} splits, flagged and given the right mode: CFA chain {100 * c.mean():.1f}% on average, single "
                      f"chain {100 * b.mean():.1f}%; the CFA chain ahead in {int((c > b).sum())}, level in {int((c == b).sum())}, "
                      f"behind in {int((c < b).sum())}."]
    return "End to end: failures caught with the right mode", lines, data


steps = [
    {"name": "1_failure", "title": "failure or not", "y": failure, "task": "binary", "metric": "f1", "extra": ("auc", "ap"),
     "published": {"Matzka 2020: introduces the data set and an explainable model; no open copy of its numbers could be checked": "not checked"}},
    {"name": "2_mode", "title": "failure mode (failures with one known mode)", "y": mode, "task": "multiclass", "metric": "accuracy",
     "extra": ("macro_f1",), "rows": one, "class_names": mode_names},
]
run_chain("MS-27", "Machine failure, then failure mode (AI4I 2020)", X, steps, HERE, split_y=strata,
          split_by="failure and failure mode", more=caught,
          paper="Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third "
                "International Conference on Artificial Intelligence for Industries (AI4I), 69-74",
          notes=["Left out of step 2: 24 failures with two or three modes, 9 failures with no recorded mode, and the random "
                 "failures (19 records, 18 of them not flagged as machine failures; random by design, so not predictable).",
                 "Step 2 learns and is judged on true failures; the end-to-end table joins it with step 1's labels.",
                 "The five mode columns are left out of the inputs: they are the answers.",
                 "Machine failures: 339 of 10,000 (3.4%): small by the rarest-class rule, so 10 extra splits."])

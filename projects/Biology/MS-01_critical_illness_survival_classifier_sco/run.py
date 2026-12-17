"""MS-01: critical-illness survival in two steps (SUPPORT, 9,105 seriously ill adults in five US hospitals, 1989-1994).
  Step 1: hospital death (25.9%) from what is known on study day 3: age, sex, disease group and class, other illnesses,
          education, income, race, coma score, the APACHE and SUPPORT physiology scores, day-3 vital signs and blood tests,
          activities of daily living. Measure AUC (average precision also reported). An ordinary phase-2 project.
  Step 2: a Cox model of survival time (follow-up up to 5.6 years, 68% died) with step 1's score plus age, sex and
          disease group, fitted on the training part (step 1's score out of fold there) and judged on the test part by
          Harrell's C. One Cox model takes CFA's choice, one the best single model, one no score (age, sex, disease group).
Published reference: the SUPPORT model's own 6-month survival estimate is in the file (surv6m); Knaus et al. (1995)
report a ROC area of 0.79 for surviving 180 days; we score that estimate on our test part.
9,105 rows and 2,360 deaths in hospital: not small, so one split.
Run: .venv/bin/python -I projects/Biology/MS-01_critical_illness_survival_classifier_sco/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score

from cfa import fetch, run_project
from cfa.core import refuse
from cfa.run import rewrite

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://archive.ics.uci.edu/static/public/880/data.csv", "MS-01", "data.csv"))
y = df["hospdead"].to_numpy()
later = ["death", "hospdead", "slos", "d.time", "charges", "totcst", "totmcst", "avtisst", "sfdm2", "dnr", "dnrday"]
models = ["surv2m", "surv6m", "prg2m", "prg6m"]                   # the SUPPORT model's and the physicians' estimates
X = df.drop(columns=["id"] + later + models)


def cox(Z, t, e, iters=50):
    """Cox proportional hazards (Breslow's ties) by Newton's method; returns the coefficients."""
    o = np.argsort(-t, kind="stable")
    Z, t, e = Z[o], t[o], e[o]
    last = np.searchsorted(-t, -t, side="right") - 1             # each item's risk set: everyone with time >= its time
    def parts(b):
        eta = Z @ b
        w = np.exp(eta - eta.max())
        S0, S1 = np.cumsum(w)[last], np.cumsum(w[:, None] * Z, 0)[last]
        S2 = np.cumsum(w[:, None, None] * Z[:, :, None] * Z[:, None, :], 0)[last]
        m = S1 / S0[:, None]
        ll = float((e * (eta - eta.max() - np.log(S0))).sum())
        g = (e[:, None] * (Z - m)).sum(0)
        H = (e[:, None, None] * (S2 / S0[:, None, None] - m[:, :, None] * m[:, None, :])).sum(0)
        return ll, g, H
    b = np.zeros(Z.shape[1])
    ll, g, H = parts(b)
    for _ in range(iters):
        step = np.linalg.solve(H + 1e-9 * np.eye(len(b)), g)
        for _ in range(30):                                       # halve the step until the likelihood rises
            nb = b + step
            nll, ng, nH = parts(nb)
            if nll >= ll - 1e-12:
                break
            step /= 2
        done = abs(nll - ll) < 1e-9
        b, ll, g, H = nb, nll, ng, nH
        if done:
            break
    return b


def cindex(t, e, risk, W=None):
    """Harrell's C: of the pairs where the earlier time ends in death, the share where that item has the higher risk (ties
    in risk count half). W: rows of item weights (bootstrap counts) give one C per row."""
    comp = ((t[:, None] < t[None, :]) & (e[:, None] == 1)).astype(float)
    conc = comp * ((risk[:, None] > risk[None, :]) + 0.5 * (risk[:, None] == risk[None, :]))
    if W is None:
        return float(conc.sum() / comp.sum())
    return ((W @ conc) * W).sum(1) / ((W @ comp) * W).sum(1)


R = run_project(
    "MS-01", "Critical-illness survival, step 1: hospital death (SUPPORT)", X, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Knaus W.A., Harrell F.E., Lynn J., Goldman L., Phillips R.S., Connors A.F., Dawson N.V., Fulkerson W.J., Califf R.M., "
          "Desbiens N., Layde P., Oye R.K., Bellamy P.E., Hakim R.B., Wagner D.P. (1995). The SUPPORT prognostic model: "
          "objective estimates of survival for seriously ill hospitalized adults. Annals of Internal Medicine 122(3), 191-203",
    notes=["Left out because they are known only later or are the answers: death, hospital death, length of stay, follow-up "
           "time, costs and charges, the average TISS score of days 3-25, functional disability at 2 months, the DNR order "
           "and its day. Left out as other models' answers: the SUPPORT model's 2- and 6-month survival estimates and the "
           "physicians' prognoses (the 6-month estimate is used below as the published reference).",
           "Missing values (urine 53%, glucose 49%, albumin 37%, ...): numbers get the training median, categories a "
           "'missing' level; Knaus et al. filled them with normal values instead."])
z = np.load(HERE / "arrays.npz")
tr, te = z["train"], z["test"]
t, e = df["d.time"].to_numpy(float), df["death"].to_numpy()
base = pd.get_dummies(df[["age", "sex", "dzgroup"]], columns=["sex", "dzgroup"], drop_first=True, dtype=float)
label = {"cfa": "Cox: CFA's choice (step 1 score) + age, sex, disease group",
         "best_single": "Cox: best single model (step 1 score) + age, sex, disease group",
         "none": "Cox: age, sex, disease group only",
         "support": "SUPPORT model's 6-month survival estimate (in the file)"}
risk = {}
for pick in ("cfa", "best_single", "none"):
    D = base.copy()
    if pick != "none":
        zA, zB = refuse(z["SA"], z["SB"], R, pick)
        s = np.empty(len(df))
        s[tr], s[te] = zA, zB
        D.insert(0, "step 1 score", s)
    A = D.to_numpy(float)
    mu, sd = A[tr].mean(0), A[tr].std(0)
    sd[sd == 0] = 1
    Zs = (A - mu) / sd
    risk[pick] = Zs[te] @ cox(Zs[tr], t[tr], e[tr])
risk["support"] = -df["surv6m"].to_numpy()[te]
tt, ee = t[te], e[te]
rng = np.random.default_rng(0)
W = np.stack([np.bincount(rng.integers(0, len(te), len(te)), minlength=len(te)) for _ in range(1000)]).astype(float)
C = {k: cindex(tt, ee, v) for k, v in risk.items()}
Cb = {k: cindex(tt, ee, v, W) for k, v in risk.items()}
known = ((ee == 1) & (tt <= 180)) | (tt > 180)                   # status at 180 days known (not lost to follow-up before)
dead180 = ((ee == 1) & (tt <= 180))[known]
auc180 = {k: float(roc_auc_score(dead180, v[known])) for k, v in risk.items()}
ci = lambda a: [float(np.percentile(a, 2.5)), float(np.percentile(a, 97.5))]
d1, d2 = ci(Cb["cfa"] - Cb["best_single"]), ci(Cb["best_single"] - Cb["none"])
verdict = lambda d: "beat" if d[0] > 0 else "worse" if d[1] < 0 else "no gain shown"
lines = [f"Cox models fitted on the {len(tr):,} training patients, judged on the {len(te):,} test patients "
         f"({int(ee.sum()):,} deaths during follow-up).", "",
         "| Survival model | Harrell's C (test) | 95% CI | ROC area, died within 180 days (test) |", "|---|---|---|---|"]
lines += [f"| {label[k]} | {C[k]:.4f} | [{ci(Cb[k])[0]:.4f}, {ci(Cb[k])[1]:.4f}] | {auc180[k]:.4f} |" for k in risk]
lines += ["", f"C with CFA's choice minus C with the best single model, 95% bootstrap interval [{d1[0]:+.4f}, {d1[1]:+.4f}]: "
              f"**{verdict(d1)}**.",
          f"C with the best single model's score minus C without a score: [{d2[0]:+.4f}, {d2[1]:+.4f}] ({verdict(d2)}).",
          "", f"Knaus et al. (1995) report a ROC area of 0.79 for surviving 180 days with the SUPPORT model (validation "
              f"patients); its estimate in the file scores {auc180['support']:.4f} on our test part."]
R["sections"] = [{"title": "Step 2: survival (Cox model)", "lines": lines}]
R["survival"] = {"c": C, "auc180": auc180, "c_diff_cfa_minus_single": d1, "c_diff_single_minus_none": d2, "verdict": verdict(d1)}
R["published"] = {"Knaus et al. 1995: SUPPORT model, ROC area for surviving 180 days (validation patients)": 0.79}
R["reproduced"] = {"the SUPPORT model's 6-month estimate in the file, our test part: ROC area for surviving 180 days":
                   f"{auc180['support']:.4f}"}
rewrite(R, HERE)
print(f"step 2: C with CFA's choice {C['cfa']:.4f}, best single {C['best_single']:.4f}, no score {C['none']:.4f}; difference "
      f"[{d1[0]:+.4f}, {d1[1]:+.4f}] {verdict(d1)}; SUPPORT estimate: C {C['support']:.4f}, 180-day ROC area {auc180['support']:.4f}")

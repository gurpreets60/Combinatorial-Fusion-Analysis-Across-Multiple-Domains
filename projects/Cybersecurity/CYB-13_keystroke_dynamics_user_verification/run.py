"""CYB-13: keystroke-dynamics user verification. 51 subjects each typed the password ".tie5Roanl" 400 times over eight
sessions; every typing is 31 timings (hold times, key-down to key-down, key-up to key-down). A detector is trained on one
subject's own typing and has to tell that subject's later typings from other people's.
Killourhy & Maxion (2009) compared 14 detectors on exactly this data and published the average equal-error rate of each.
Eleven of them are the scoring systems here (the two neural networks and the fuzzy-logic detector are left out; see notes),
and CFA combines them.
In run order, as in the paper:
  1. train    each detector on the subject's first 200 typings (sessions 1 to 4)
  2. score    the subject's remaining 200 typings (genuine) and the first five typings of each of the other 50 subjects
              (250 impostor attempts)
  3. measure  the equal-error rate inside each subject, averaged over subjects
Then CFA: which detectors and which combination is chosen on some subjects and tested on others, as it would have to be for
a new user. The paper's own number (0.096 for the best detector) is the benchmark.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-13_keystroke_dynamics_user_verification/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.svm import OneClassSVM

from cfa import fetch

HERE = Path(__file__).resolve().parent
df = pd.read_csv(fetch("https://www.cs.cmu.edu/~keystroke/DSL-StrongPasswordData.csv", "CYB-13"))
FEAT = [c for c in df.columns if c not in ("subject", "sessionIndex", "rep")]
SUBJECTS = sorted(df["subject"].unique())


def detectors(A):
    """Each of Killourhy & Maxion's detectors, trained on one subject's typings A (rows) and returning a function that gives
    a test matrix's anomaly scores (higher = more anomalous). Section numbers are theirs."""
    m, sd = A.mean(0), A.std(0, ddof=1)
    sd = np.where(sd > 0, sd, 1e-12)
    mad = np.abs(A - m).mean(0)                                   # average absolute deviation (5.5)
    mad = np.where(mad > 0, mad, 1e-12)
    Si = np.linalg.pinv(np.cov(A, rowvar=False))                  # 31 features from 200 typings: a pseudo-inverse
    keep = A[(np.abs(A - m) <= 3 * sd).all(1)]                    # the filtered mean (5.4)
    mf = keep.mean(0) if len(keep) else m
    svm = OneClassSVM(nu=0.5).fit(A)
    km = KMeans(n_clusters=3, n_init=10, random_state=0).fit(A)

    def maha(Y):
        D = Y - m
        return np.einsum("ij,jk,ik->i", D, Si, D)

    def nn_maha(Y):
        out = np.empty(len(Y))
        for i, y in enumerate(Y):
            D = A - y
            out[i] = np.einsum("ij,jk,ik->i", D, Si, D).min()
        return out

    norm = lambda Y: np.linalg.norm(m) * np.linalg.norm(Y, axis=1) + 1e-12
    return {"Euclidean": lambda Y: ((Y - m) ** 2).sum(1),
            "Euclidean (normed)": lambda Y: ((Y - m) ** 2).sum(1) / norm(Y),
            "Manhattan": lambda Y: np.abs(Y - m).sum(1),
            "Manhattan (filter)": lambda Y: np.abs(Y - mf).sum(1),
            "Manhattan (scaled)": lambda Y: (np.abs(Y - m) / mad).sum(1),
            "Mahalanobis": maha,
            "Mahalanobis (normed)": lambda Y: maha(Y) / norm(Y),
            "Nearest neighbour (Mahalanobis)": nn_maha,
            "Outlier count (z-score)": lambda Y: (np.abs(Y - m) / sd > 1.96).sum(1).astype(float),
            "SVM (one-class)": lambda Y: -svm.decision_function(Y),
            "k-means": lambda Y: km.transform(Y).min(1)}


rows, ys, gs, names = [], [], [], None
for s in SUBJECTS:
    own = df[df["subject"] == s]
    A = own[own["sessionIndex"] <= 4][FEAT].to_numpy(float)                       # the first 200 typings
    genuine = own[own["sessionIndex"] > 4][FEAT].to_numpy(float)                  # the remaining 200
    others = df[(df["subject"] != s) & (df["sessionIndex"] == 1) & (df["rep"] <= 5)]
    impostor = others[FEAT].to_numpy(float)                                      # 5 typings of each of the other 50
    Y = np.vstack([genuine, impostor])
    D = detectors(A)
    names = names or list(D)
    rows.append(np.column_stack([-f(Y) for f in D.values()]))                    # higher = more like the genuine user
    ys.append(np.r_[np.ones(len(genuine)), np.zeros(len(impostor))])
    gs.append(np.repeat(s, len(Y)))
X, y, g = pd.DataFrame(np.vstack(rows), columns=names), np.concatenate(ys), np.concatenate(gs)

PUBLISHED = {"Manhattan (scaled)": 0.096, "Nearest neighbour (Mahalanobis)": 0.100, "Outlier count (z-score)": 0.102,
             "SVM (one-class)": 0.102, "Mahalanobis": 0.110, "Mahalanobis (normed)": 0.110,
             "Manhattan (filter)": 0.136, "Manhattan": 0.153, "Euclidean": 0.171, "Euclidean (normed)": 0.215,
             "k-means": 0.372}

if __name__ == "__main__":
    from cfa.grouped import Groups, crossfit, run_grouped

    G = Groups(X.to_numpy(float), y, g, "q_eer")
    per = {n: G.value(X[n].to_numpy()[G.order]) for n in names}                   # each detector's EER per subject
    cf, picks = crossfit(G, names, n=6)
    T = pd.DataFrame(per | {"average of all eleven": G.value(G.score.sum(1)),
                            "best single, chosen on other subjects": cf["best_single"],
                            "CFA, chosen on other subjects": cf["cfa"]}, index=G.ids)
    T.to_csv(HERE / "by_subject.csv", float_format="%.4f")
    d = (T["best single, chosen on other subjects"] - T["CFA, chosen on other subjects"]).to_numpy()   # + = CFA better
    lo, hi = np.percentile(d[np.random.default_rng(0).integers(0, len(d), (1000, len(d)))].mean(1), [2.5, 97.5])
    ours = {n: float(np.mean(v)) for n, v in per.items()}
    best = min(ours, key=ours.get)
    sec = {"title": "All 51 subjects, as the paper counts them", "lines": [
        "The paper trains a detector on each subject in turn and averages the equal-error rate over the 51 subjects. "
        "Here every subject is scored by choices made on the other subjects (five folds), so no subject's labels were "
        "used for it, and the average is over the same 51 subjects.", "",
        "| Detector | Published EER (sd) | Ours, same set-up | Difference |", "|---|---|---|---|"]
        + [f"| {n} | {PUBLISHED[n]:.3f} | {ours[n]:.3f} | {ours[n] - PUBLISHED[n]:+.3f} |"
           for n in sorted(PUBLISHED, key=PUBLISHED.get)]
        + ["", f"| Combination | Mean EER over the 51 subjects |", "|---|---|",
           f"| The average of all eleven detectors, unselected | {T['average of all eleven'].mean():.4f} |",
           f"| Best single detector, chosen on the other subjects | {T['best single, chosen on other subjects'].mean():.4f} |",
           f"| CFA's choice, made on the other subjects | {T['CFA, chosen on other subjects'].mean():.4f} |", "",
           f"CFA minus the best single detector, over the 51 subjects: {d.mean():+.4f} "
           f"[{lo:+.4f}, {hi:+.4f}] (+ = CFA better, 1,000 resamples of the subjects). Our own best detector is "
           f"{best} at {ours[best]:.3f}, against the paper's best of 0.096."]}

    run_grouped("CYB-13", "Keystroke-dynamics user verification, eleven published detectors", X, y, g, "q_eer", HERE,
                unit="subjects", G=G, sections=[sec],
                ready="Eleven of the fourteen anomaly detectors of Killourhy & Maxion (2009), each trained on the "
                      "subject's own first 200 typings and nothing else.",
                paper="Killourhy K.S., Maxion R.A. (2009). Comparing anomaly-detection algorithms for keystroke "
                      "dynamics. DSN 2009, 125-134, Table 2",
                published={f"Killourhy & Maxion 2009, {n} (their average over 51 subjects)": v
                           for n, v in sorted(PUBLISHED.items(), key=lambda kv: kv[1])},
                reproduced={"Our versions of their detectors in their own set-up, averaged over the 51 subjects: EER":
                            ", ".join(f"{n} {ours[n]:.3f}" for n in sorted(ours, key=ours.get))},
                split_label="A split of the subjects: the choices are made on the training subjects and tested on the "
                            "rest, so the combination has never seen the test subjects' typing",
                notes=["The detectors are the paper's own, built to its descriptions. Three of the fourteen are left "
                       "out: the two neural networks (their training details are given only in part, and they are the "
                       "worst two detectors in the paper at 0.161 and 0.828) and the fuzzy-logic detector (0.221), "
                       "whose fuzzy sets the paper says it extended without saying how.",
                       "The covariance of 31 features from 200 typings is close to singular, so the Mahalanobis "
                       "detectors use a pseudo-inverse. The paper does not say what it used.",
                       "Each detector sees only the genuine user's own typing: no impostor data is used for training, "
                       "which is what makes this verification rather than classification.",
                       "The equal-error rate is the point where the share of impostors let in equals the share of "
                       "genuine typings turned away. It is computed inside each subject, from that subject's 200 "
                       "genuine and 250 impostor attempts, and averaged over subjects, as in the paper.",
                       "An impostor typed the password only five times, with no practice; the paper notes that a "
                       "practised impostor would be harder to catch.",
                       "All eleven detectors read the same 31 timings of the same typing: they differ in how they "
                       "measure distance, not in what they see. That is the opposite of CYB-14, where each matcher "
                       "read a different biometric and fusion gained a great deal. This project is the control for "
                       "that one."])

"""CYB-15: finding anomalies without labels. ADBench's 47 classical data sets; ten detectors that each look for something else,
fitted without any label. The detectors are the scoring systems.
In run order, as in the paper:
  1. sample   at most 10,000 rows per set (with at least 30 anomalies, or all of them)
  2. split    70% to fit the detectors, 30% to score, stratified; columns scaled from 0 to 1; five times
  3. score    each detector scores the 30%
Then CFA: the choices (which detectors, which combination, which single detector) are made on some data sets and tested on
others, as they would be for a new, unlabelled table. Measure: the AUC inside each test part, averaged.
Paper: Han et al. (2022), ADBench, Table D4. Settings: the PyOD defaults that the paper used.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-15_*/run.py"""
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist
from scipy.stats import rankdata, skew
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.ensemble import IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.neighbors import LocalOutlierFactor, NearestNeighbors
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.svm import OneClassSVM

HERE = Path(__file__).resolve().parent
STORE = Path(__file__).resolve().parents[3] / "data" / "CYB-15"
SETS = ("1_ALOI 2_annthyroid 3_backdoor 4_breastw 5_campaign 6_cardio 7_Cardiotocography 8_celeba 9_census 10_cover 11_donors 12_fault 13_fraud "
        "14_glass 15_Hepatitis 16_http 17_InternetAds 18_Ionosphere 19_landsat 20_letter 21_Lymphography 22_magic.gamma 23_mammography 24_mnist "
        "25_musk 26_optdigits 27_PageBlocks 28_pendigits 29_Pima 30_satellite 31_satimage-2 32_shuttle 33_skin 34_smtp 35_SpamBase 36_speech "
        "37_Stamps 38_thyroid 39_vertebral 40_vowels 41_Waveform 42_WBC 43_WDBC 44_Wilt 45_wine 46_WPBC 47_yeast").split()
REPEATS = 5


# The detectors: each takes the fitting rows A, the rows to score B and a seed; higher = more unusual.
def isolation_forest(A, B, seed):                                  # how few random cuts isolate the row
    return -IsolationForest(n_estimators=100, max_samples=min(256, len(A)), random_state=seed).fit(A).decision_function(B)


def knn(A, B, seed):                                               # distance to the fifth nearest row
    return NearestNeighbors(n_neighbors=min(5, len(A)), algorithm="brute").fit(A).kneighbors(B)[0][:, -1]


def lof(A, B, seed):                                               # density around the row against its neighbours' density
    return -LocalOutlierFactor(n_neighbors=min(20, len(A) - 1), novelty=True).fit(A).decision_function(B)


def ocsvm(A, B, seed):                                             # side of a boundary around the bulk
    return -OneClassSVM(gamma="auto", nu=0.5).fit(A).decision_function(B)


def pca(A, B, seed):                                               # distance from the component directions, small components count most
    s = StandardScaler().fit(A)
    p = PCA(random_state=seed).fit(s.transform(A))
    ok = p.explained_variance_ratio_ > 1e-12
    return (cdist(s.transform(B), p.components_[ok]) / p.explained_variance_ratio_[ok]).sum(1)


def cblof(A, B, seed):                                             # distance to the centre of the nearest large cluster
    k = KMeans(n_clusters=min(8, len(A) // 5), n_init=10, random_state=seed).fit(A)
    size = np.bincount(k.labels_, minlength=k.n_clusters)
    o = np.argsort(-size)
    cum = np.cumsum(size[o])
    cut = next((i for i in range(len(o) - 1) if cum[i] >= 0.9 * len(A) or size[o[i]] >= 5 * max(size[o[i + 1]], 1)), len(o) - 1)
    large = o[:cut + 1]
    d, own = cdist(B, k.cluster_centers_), k.predict(B)
    return np.where(np.isin(own, large), d[np.arange(len(B)), own], d[:, large].min(1))


def _histogram(a, b, bins=10, alpha=0.1, tol=0.5):                 # -log density of b under a histogram of a
    h, e = np.histogram(a, bins=bins, density=True)
    j, w = np.searchsorted(e, b, "left") - 1, (e[-1] - e[0]) / bins
    near = np.where(j < 0, e[0] - b <= w * tol, np.where(j >= bins, b - e[-1] <= w * tol, True))
    return -np.log2(np.where(near, h[np.clip(j, 0, bins - 1)], 0) + alpha)


def hbos(A, B, seed):                                              # rare values, one column at a time
    return sum(_histogram(A[:, j], B[:, j]) for j in range(A.shape[1]))


def loda(A, B, seed, cuts=100):                                    # rare values in random directions
    r, d, out = np.random.default_rng(seed), A.shape[1], 0
    for _ in range(cuts):
        w = np.zeros(d)
        use = r.choice(d, max(1, int(np.sqrt(d))), replace=False)
        w[use] = r.standard_normal(len(use))
        h, e = np.histogram(A @ w, bins=10)
        h = (h + 1e-12) / (h + 1e-12).sum()
        out = out - np.log(h[np.clip(np.searchsorted(e[1:-1], B @ w), 0, 9)])
    return out


def _tails(A, B):                                                  # -log share of rows at or below, at or above, and the skewed side
    X = np.vstack([A, B])
    n = len(X)
    lo, hi = -np.log(rankdata(X, "max", axis=0) / n), -np.log(rankdata(-X, "max", axis=0) / n)
    s = np.sign(np.nan_to_num(skew(X, axis=0)))
    side = lo * -np.sign(s - 1) + hi * np.sign(s + 1)
    return lo[len(A):], hi[len(A):], side[len(A):]


def copod(A, B, seed):                                             # extreme values, both tails averaged
    lo, hi, side = _tails(A, B)
    return np.maximum(side, (lo + hi) / 2).sum(1)


def ecod(A, B, seed):                                              # extreme values, the worse tail
    lo, hi, side = _tails(A, B)
    return np.maximum(side, np.maximum(lo, hi)).sum(1)


DETECTORS = {"isolation forest": isolation_forest, "nearest neighbours": knn, "local outlier factor": lof, "one-class SVM": ocsvm, "PCA": pca,
             "CBLOF": cblof, "HBOS": hbos, "LODA": loda, "COPOD": copod, "ECOD": ecod}
# Mean AUC over the 47 classical sets, from the paper's Table D4
PUB = dict(zip(DETECTORS, [0.7617, 0.6987, 0.6150, 0.6998, 0.7360, 0.7447, 0.7404, 0.6493, 0.7439, 0.7395]))


def job(a):
    name, r = a
    z = np.load(STORE / f"{name}.npz", allow_pickle=False)
    X, y, rng = np.nan_to_num(z["X"].astype(float)), z["y"].astype(int), np.random.default_rng(r)
    if len(y) > 10000:
        n1 = min(max(round(10000 * y.mean()), 30), int(y.sum()))
        i = np.r_[rng.choice(np.flatnonzero(y == 1), n1, replace=False), rng.choice(np.flatnonzero(y == 0), 10000 - n1, replace=False)]
        X, y = X[i], y[i]
    A, B, _, yB = train_test_split(X, y, test_size=0.3, stratify=y, random_state=r)
    s = MinMaxScaler().fit(A)
    A, B = s.transform(A), s.transform(B)
    return name, r, yB, np.column_stack([f(A, B, r) for f in DETECTORS.values()]).astype(np.float32)


if __name__ == "__main__":
    from cfa import fetch
    from cfa.grouped import Groups, crossfit, run_grouped
    f = STORE / "scores.npz"
    if not f.exists():
        for s in SETS:
            fetch(f"https://raw.githubusercontent.com/Minqi824/ADBench/main/adbench/datasets/Classical/{s}.npz", "CYB-15")
        with ProcessPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 6) as ex:
            out = list(ex.map(job, [(s, r) for s in SETS for r in range(REPEATS)]))
        np.savez_compressed(f, S=np.vstack([o[3] for o in out]), y=np.concatenate([o[2] for o in out]),
                            g=np.concatenate([[f"{o[0].split('_', 1)[1]}/{o[1]}"] * len(o[2]) for o in out]))
    z = np.load(f)
    X, y, g, names = pd.DataFrame(z["S"], columns=list(DETECTORS)), z["y"], z["g"].astype(str), list(DETECTORS)
    G = Groups(X.to_numpy(), y, g, "q_auc")
    sets = np.array([i.split("/")[0] for i in G.ids])
    by_set = lambda v: pd.Series(v).groupby(sets).mean()
    T = pd.DataFrame({n: by_set(G.value(X[n].to_numpy()[G.order])) for n in names})
    cf, picks = crossfit(G, names, sets)
    T["average of all ten"], T["best single, chosen on other sets"], T["CFA, chosen on other sets"] = by_set(G.value(G.score.sum(1))), by_set(cf["best_single"]), by_set(cf["cfa"])
    T.to_csv(HERE / "by_set.csv", float_format="%.4f")
    print(T.mean().round(4).to_dict(), [p["cfa"] for p in picks])
    d = (T["CFA, chosen on other sets"] - T["best single, chosen on other sets"]).to_numpy()
    lo, hi = np.percentile(d[np.random.default_rng(0).integers(0, len(d), (1000, len(d)))].mean(1), [2.5, 97.5])
    sec = {"title": "All 47 data sets", "lines": [
        "Mean AUC over the 47 sets, each set counting once. For each fifth of the sets, the choices were made on the other four fifths, so no label of a set was used for it.", "",
        "| | Mean AUC, 47 sets | Paper (Table D4) | Best of the ten in |", "|---|---|---|---|",
        *[f"| {n} | {T[n].mean():.4f} | {PUB[n]:.4f} | {(T[names].idxmax(axis=1) == n).sum()} sets |" for n in names],
        f"| average of all ten (scaled scores) | {T['average of all ten'].mean():.4f} | - | - |",
        f"| best single detector, chosen on the other sets | {T['best single, chosen on other sets'].mean():.4f} | - | - |",
        f"| **CFA's choice, chosen on the other sets** | **{T['CFA, chosen on other sets'].mean():.4f}** | - | - |",
        f"| the best detector of each set, if its labels were known | {T[names].max(axis=1).mean():.4f} | - | - |", "",
        f"CFA minus the best single detector: {d.mean():+.4f}, 95% interval [{lo:+.4f}, {hi:+.4f}] (1,000 resamples of the sets); better on {(d > 0).sum()}, worse on {(d < 0).sum()} of {len(d)} sets. "
        "CFA's choices: " + "; ".join(p["cfa"] for p in picks) + ". Every set: `by_set.csv`."]}
    run_grouped("CYB-15", "Anomalies without labels, ten detectors, 47 data sets", X, y, g, "q_auc", HERE, unit="scored parts (five per data set)", G=G, sections=[sec],
                blocks=dict(zip(G.ids, sets)), ready="Ten unsupervised detectors (PyOD's default settings), fitted without labels.",
                paper="Han S., Hu X., Huang H., Jiang M., Zhao Y. (2022). ADBench: anomaly detection benchmark. NeurIPS Datasets and Benchmarks",
                published={f"ADBench, {n}, mean AUC over the 47 sets": v for n, v in PUB.items()},
                reproduced={f"{n}, mean AUC over the 47 sets (paper {PUB[n]:.3f})": round(float(T[n].mean()), 3) for n in names}
                | {k: round(float(T[k].mean()), 4) for k in ("average of all ten", "best single, chosen on other sets", "CFA, chosen on other sets")}
                | {"best single detector, chosen on other sets": round(float(T["best single, chosen on other sets"].mean()), 4),
                   "CFA's choice, chosen on other sets": round(float(T["CFA, chosen on other sets"].mean()), 4)},
                why_splits="ten more random splits of the data sets",
                notes=["Five 70/30 splits of each of the 47 sets; a set's five test parts stay on the same side of the split.",
                       "The paper enlarges sets below 1,000 rows by drawing rows again; here they keep their size, so no row is scored by a detector that was fitted on a copy of it."])

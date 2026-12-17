"""Items that come in groups: a query's documents, a gene's variants, a data set's rows. The measure is computed inside each
group and averaged over the groups, and so are the scales and the ranks, as in CFA's first use, the fusion of retrieval
systems (Hsu & Taksa 2005). The scoring systems are ready-made; nothing is trained.

In run order:
  1. split     the groups: 80% to choose, 20% to test (or the official test groups); a group is never divided
  2. scale     inside each group: each system's scores from 0 to 1, and its ranks (share of the group at or below)
  3. choose    on the training groups: as in core.search (chance level, Xu et al.'s selection, six types, the best single system);
               a system's performance is its mean measure over the training groups, the cognitive diversity of two systems is
               the root mean square difference of their rank-score functions, every group counting the same
  4. test      each candidate once on the test groups
  5. compare   paired bootstrap of the test groups; ten more random splits of the groups, corrected t-test
  6. report    the same files as run.run_project
"""
from __future__ import annotations

import json
import time
from datetime import datetime
from pathlib import Path

import numba as nb
import numpy as np

from . import figures, metrics as M
from .core import RANK, search
from .run import N_EXTRA, SMALL, compare, one_vs_many, report, split, split_row, verdict_line

KIND = {"q_auc": 0, "q_spearman": 1, "q_ndcg10": 2, "q_ap": 3, "q_top1": 4, "q_nse": 5, "q_pearson": 6, "q_owa": 7,
        "q_eer": 8}


@nb.njit(cache=True)
def _ranks(x):
    """Average ranks, 1 = lowest."""
    o, r, i = np.argsort(x), np.empty(len(x)), 0
    while i < len(x):
        k = i
        while k + 1 < len(x) and x[o[k + 1]] == x[o[i]]:
            k += 1
        for q in range(i, k + 1):
            r[o[q]] = (i + k) / 2 + 1
        i = k + 1
    return r


@nb.njit(parallel=True)          # no cache: cached parallel functions can share internal names and call each other's loops
def scale(S, start):
    """Per group and system: scores from 0 to 1, ranks as a share of the group, and the rank-score function (scaled scores
    from high to low)."""
    score, rank, rsc = np.empty(S.shape, np.float32), np.empty(S.shape, np.float32), np.empty(S.shape, np.float32)
    for g in nb.prange(len(start) - 1):
        a, b = start[g], start[g + 1]
        for j in range(S.shape[1]):
            x = S[a:b, j].copy()
            lo, hi = x.min(), x.max()
            f = (x - lo) / (hi - lo if hi > lo else 1.0)
            score[a:b, j] = f
            rank[a:b, j] = _ranks(x) / (b - a)
            rsc[a:b, j] = np.sort(f)[::-1]
    return score, rank, rsc


@nb.njit(parallel=True)          # no cache: cached parallel functions can share internal names and call each other's loops
def by_group(z, y, start, kind, ideal):
    """The measure inside every group. y: 0/1 (AUC, average precision), ranks of the target (Spearman), relevance (NDCG) or
    the target itself (top1: the target of the item scored highest; NSE: 1 - squared error / the target's variance in the
    group, with z in the target's units)."""
    out = np.empty(len(start) - 1)
    for g in nb.prange(len(start) - 1):
        a, b = start[g], start[g + 1]
        s, t = z[a:b].copy(), y[a:b].copy()
        if kind == 0:
            P = t.sum()
            out[g] = ((_ranks(s) * t).sum() - P * (P + 1) / 2) / (P * (len(t) - P))
        elif kind == 1:
            r = _ranks(s)
            r, t = r - r.mean(), t - t.mean()
            d = np.sqrt((r * r).sum() * (t * t).sum())
            out[g] = (r * t).sum() / d if d > 0 else 0.0
        elif kind == 4:
            out[g] = t[np.argmax(s)]
        elif kind == 5:
            d = ((t - t.mean()) ** 2).sum()
            out[g] = 1.0 - ((s - t) ** 2).sum() / d if d > 0 else 0.0
        elif kind == 7:                                           # M4's OWA, y and z already divided by the series' MASE scale x Naive2's MASE
            sm, ae = 0.0, 0.0
            for i in range(len(t)):
                d = abs(s[i]) + abs(t[i])
                sm += 2 * abs(s[i] - t[i]) / d if d > 0 else 0.0
                ae += abs(s[i] - t[i])
            out[g] = 0.5 * (ideal[g] * sm + ae) / len(t)        # ideal: 100 / Naive2's sMAPE
        elif kind == 6:
            a_, b_ = s - s.mean(), t - t.mean()
            d = np.sqrt((a_ * a_).sum() * (b_ * b_).sum())
            out[g] = (a_ * b_).sum() / d if d > 0 else 0.0
        elif kind == 8:                                           # equal-error rate: the cut where misses and false alarms agree
            P = t.sum()                                           # t: 1 for a genuine attempt, 0 for an impostor
            Q = len(t) - P
            if P == 0 or Q == 0:
                out[g] = 0.5
            else:
                o = np.argsort(-s, kind="mergesort")              # the most genuine-looking attempt first
                gen, imp, gap, val = 0.0, 0.0, 1.0, 0.5           # a cut above every score: no miss, every genuine rejected
                for i in range(len(o)):
                    if t[o[i]] > 0:
                        gen += 1
                    else:
                        imp += 1
                    miss, fa = imp / Q, (P - gen) / P             # impostors let in, genuine attempts turned away
                    d = abs(miss - fa)
                    if d < gap:
                        gap, val = d, (miss + fa) / 2
                out[g] = val
        else:
            o = np.argsort(-s, kind="mergesort")
            if kind == 2:
                v = 0.0
                for i in range(min(10, len(o))):
                    v += t[o[i]] / np.log2(i + 2)
                out[g] = v / ideal[g]
            else:
                hit, v = 0.0, 0.0
                for i in range(len(o)):
                    if t[o[i]] > 0:
                        hit += 1
                        v += hit / (i + 1)
                out[g] = v / ideal[g]
    return out


class Groups:
    """The systems' scores of every item, sorted by group, with scales, ranks and rank-score functions inside each group."""

    def __init__(self, S, y, g, metric, ideal=None):
        """ideal: {group: the value a perfect list would have} for NDCG@10 (best DCG) and average precision (number of relevant
        items) when some relevant items are missing from the list; computed from y when not given."""
        self.ids, inv = np.unique(g, return_inverse=True)
        o = np.argsort(inv, kind="stable")
        self.start = np.r_[0, np.cumsum(np.bincount(inv))]
        self.order, self.metric, self.kind = o, metric, KIND[metric]
        y = np.asarray(y, float)[o]
        self.score, self.rank, self.rsc = scale(np.asarray(S, float)[o], self.start)
        self.n = np.diff(self.start)
        if self.kind == 1:
            y = np.concatenate([_ranks(y[a:b]) for a, b in zip(self.start, self.start[1:])])
        self.y = y
        if ideal is not None:
            self.ideal = np.array([ideal[i] for i in self.ids], float)
        elif self.kind == 2:
            disc = 1 / np.log2(np.arange(10) + 2)
            self.ideal = np.array([(np.sort(y[a:b])[::-1][:10] * disc[:b - a]).sum() for a, b in zip(self.start, self.start[1:])])
        else:
            self.ideal = np.add.reduceat(y > 0, self.start[:-1]).astype(float)

    def value(self, z):
        return by_group(np.asarray(z, float), self.y, self.start, self.kind, self.ideal)

    def cd(self, gtr):
        w = np.zeros(len(self.n))
        w[gtr] = 1 / (self.n[gtr] * len(gtr))                    # every training group counts the same
        wi = np.repeat(w, self.n)
        G = (self.rsc * wi[:, None]).T @ self.rsc
        d = np.diag(G)
        return np.sqrt(np.maximum(d[:, None] + d[None] - 2 * G, 0.0))


class _Scales:
    """What core.search needs: fused scores (of every item, once) and the cognitive diversity on the training groups."""

    def __init__(self, G, gtr):
        self.G, self.cd = G, G.cd(gtr)
        a, b = G.start[gtr[0]], G.start[gtr[0] + 1]
        self.rsc = G.rsc[a:b]

    def fused(self, cols, method, part, ds=None, perf=None):
        if part == "B":
            return None
        cols = list(cols)
        w = np.ones(len(cols))
        if method not in ("ASC", "ARC"):
            v = (ds if method in ("WSCDS", "WRCDS") else perf)[cols]
            w = 1.0 / v if method in RANK else v
        return (self.G.rank if method in RANK else self.G.score)[:, cols] @ (w / w.sum()).astype(np.float32)


class _Outcome:
    """Mean of the groups' values: on the training groups, on the test groups, and the test groups' own values."""

    def __init__(self, G, gtr, gte):
        self.G, self.gtr, self.gte, self.sign = G, gtr, gte, 1.0 if M.HIGHER[G.metric] else -1.0

    def run(self, z, _=None):
        v = self.G.value(z)
        return float(v[self.gtr].mean()), float(v[self.gte].mean()), v[self.gte]

    def chance(self):
        return self.run(np.random.default_rng(0).random(self.G.start[-1]))[:2]


def split_blocks(blocks, test_size, seed):
    """Split of the groups; groups of the same block (two experiments on one protein) stay on the same side."""
    u, inv = np.unique(blocks, return_inverse=True)
    a, b = split(np.zeros(len(u)), "regression", None, test_size, seed)
    return np.flatnonzero(np.isin(inv, a)), np.flatnonzero(np.isin(inv, b))


def crossfit(G, names, blocks=None, n=6, k=5, seed=0):
    """Every group scored by choices made on the other groups (k folds of the blocks): the values of the best single system and
    of CFA's choice for all groups, to set beside a paper's average over the same groups."""
    blocks = np.arange(len(G.ids)) if blocks is None else np.asarray(blocks)
    u, inv = np.unique(blocks, return_inverse=True)
    fold = np.random.default_rng(seed).permutation(len(u)) % k
    out, picks = {p: np.empty(len(G.ids)) for p in ("best_single", "cfa")}, []
    for f in range(k):
        b = np.flatnonzero(fold[inv] == f)
        R = search_groups(G, np.flatnonzero(fold[inv] != f), b, names, n)
        for p in out:
            out[p][b] = R["_preds"][p]
        picks.append({p: f"{R['picks'][p]['type']} of {'+'.join(R['picks'][p]['group'])}" for p in out})
    return out, picks


def search_groups(G, gtr, gte, names, n=6):
    sc, out = getattr(G, "scales_cls", _Scales), getattr(G, "outcome_cls", _Outcome)   # other kinds of groups (units.py) bring their own
    return search(None, None, None, None, "ranking", G.metric, names, n=n, sc=sc(G, gtr), out=out(G, gtr, gte))


def run_grouped(pid, title, X, y, g, metric, outdir, *, ready, unit="groups", test_groups=None, ideal=None, seed=0, repeats=None,
                why_splits=None, test_size=0.2, n_select=6, paper=None, published=None, reproduced=None, notes=(), split_label=None, sections=(),
                blocks=None, G=None):
    """X: DataFrame, one column per ready-made system (higher = more relevant), one row per item; y: the item's target; g: its
    group. unit: what a group is, in the plural ("genes", "queries"). blocks: {group: block}; groups of a block stay together.
    G: the Groups of these arguments, when already built. Other arguments: see run.run_project."""
    t0 = time.time()
    outdir = Path(outdir)
    (outdir / "figures").mkdir(parents=True, exist_ok=True)
    names = list(X.columns)
    G = G or Groups(X.to_numpy(float), y, g, metric, ideal)
    N = len(G.ids)
    B = np.arange(N) if blocks is None else np.array([blocks[i] for i in G.ids])
    if repeats is None:
        repeats = N_EXTRA if N <= SMALL and test_groups is None else 0
    if test_groups is not None:
        gte = np.flatnonzero(np.isin(G.ids, np.asarray(list(test_groups))))
        gtr = np.setdiff1d(np.arange(N), gte)
    else:
        gtr, gte = split_blocks(B, test_size, seed)
    print(f"{pid}: {len(gtr):,} training and {len(gte):,} test {unit}, {len(X):,} items, {len(names)} systems, measure {metric}")
    R = search_groups(G, gtr, gte, names, n_select)
    yB = np.zeros(len(gte))
    possible = "cfa" in R["picks"]
    row = split_row(R, yB, metric, 2, seed, None if blocks is None else B[gte]) if possible else None
    preds, rsc, sign = R.pop("_preds"), R.pop("_rsc"), R.pop("_sign")
    cB = None if blocks is None else B[gte]                      # the bootstrap draws whole blocks
    R["bootstrap"] = compare(yB, preds, metric, 2, sign, seed, cB)
    if repeats and possible:
        rows, skipped = [row], []
        for s in range(seed + 1, seed + 1 + repeats):
            a, b = split_blocks(B, test_size, s)
            S = search_groups(G, a, b, names, n_select)
            if "cfa" in S["picks"]:
                rows.append(split_row(S, np.zeros(len(b)), metric, 2, s, None if blocks is None else B[b]))
            else:
                skipped.append(s)
        R["one_vs_many"] = {**one_vs_many(rows, len(gte) / len(gtr)), "skipped_seeds": skipped}
    R.update({"id": pid, "title": title, "phase": "ready-made", "n_rows": int(len(X)), "n_train": len(gtr), "n_test": len(gte),
              "n_inputs": len(names), "k": 2, "seconds": dict.fromkeys(names, 0.0), "class_names": None, "paper": paper, "extra": {},
              "published": published or {}, "reproduced": reproduced or {}, "notes": list(notes), "sections": list(sections),
              "protocol": {"official_split": test_groups is not None, "split_label": split_label, "extra_splits": repeats, "ready": ready,
                           "unit": unit, "test_size": test_size, "clusters": None if blocks is None else int(len(np.unique(cB))), "models": names, "n_select": n_select,
                           "small_rule": why_splits or f"ten more random splits of the {unit}", "selection": f"Xu et al., {n_select} kept"},
              "run_at": datetime.now().strftime("%Y-%m-%d %H:%M"), "minutes": round((time.time() - t0) / 60, 2)})
    (outdir / "results.json").write_text(json.dumps(R, indent=1))
    np.savez_compressed(outdir / "arrays.npz", test=gte, train=gtr, **{f"pred_{k.replace(':', '_')}": v for k, v in preds.items()})
    if possible:
        figures.combos(R, f"{pid} {title}", outdir / "figures" / "combos.png")
        figures.rsc(R, rsc, f"{pid}: rank-score functions of the selected systems, one of the {unit}", outdir / "figures" / "rsc.png")
        figures.knee(R["selection"], f"{pid}: cognitive diversity of every pair (Xu et al.'s selection)", outdir / "figures" / "knee.png")
        figures.cd_grid(R, f"{pid}: cognitive diversity", outdir / "figures" / "cd.png")
    if R.get("one_vs_many"):
        figures.splits(R, f"{pid}: one split or {R['one_vs_many']['n']}", outdir / "figures" / "splits.png")
    (outdir / "RESULTS.md").write_text(report(R))
    print(f"done in {R['minutes']} min: {verdict_line(R)}")
    return R

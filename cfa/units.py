"""CFA for ready-made forecasts that are already in the target's units (forecasting teams, professional forecasters).

The usual last step for a number (core.Outcome) fits a least-squares line from the fused, min-max scaled score to the
target on the training part. When the level of the target shifts between the training and the test period (an epidemic
wave, a recession), a line fitted on earlier years moves every forecast the wrong way. Here no line is fitted:
  score combinations   the weighted mean of the forecasts themselves, with CFA's weights (equal, diversity strength,
                       performance)
  rank combinations    the fused rank (0 to 1) read off the training part's distribution of the target (its quantile)
  single systems       the forecast itself (score form), or its rank read off the same distribution (rank form)
The cognitive diversity, the selection and every choice are as in core.search, on the training part."""
from __future__ import annotations

import numba as nb
import numpy as np

from .core import RANK, Outcome, Scales


class UnitScales(Scales):
    def __init__(self, SA, SB, yA):
        super().__init__(SA, SB)
        self.raw, self.ysorted = {"A": SA, "B": SB}, np.sort(yA)

    def fused(self, cols, method, part, ds=None, perf=None):
        z = super().fused(cols, method, part, ds, perf)
        if method in RANK:                                          # a share of the training part -> the target there
            return np.quantile(self.ysorted, np.clip(z, 0, 1))
        cols = list(cols)
        if method == "ASC":
            w = np.ones(len(cols))
        else:
            w = (ds if method == "WSCDS" else perf)[cols]
        return self.raw[part][:, cols] @ (w / w.sum())


class UnitOutcome(Outcome):
    """No last step: the fused forecast is the forecast."""

    def outputs(self, zA, zB):
        return zA, zB


def section(SA, SB, yA, yB, metric, names, outside, cluster):
    """Markdown lines and numbers: the best single system and CFA's choice in the forecasts' own units, against each other
    and against outside benchmarks ({name: forecasts on the test items}: a hub's ensemble, a survey's consensus, an official
    forecast) on the test items each benchmark covers."""
    from . import metrics as M
    from .core import search
    from .run import compare
    S = search(SA, SB, yA, yB, "regression", metric, names, n=6, sc=UnitScales(SA, SB, yA), out=UnitOutcome("regression", metric, yA, yB))
    sign = 1.0 if M.HIGHER[metric] else -1.0
    head = ["", "## In the forecasts' own units (no fitted line)", ""]
    b = S["picks"]["best_single"]
    best = {"system": b["group"][0], "form": b["type"], "test": b["test"]}
    if "cfa" not in S["picks"]:                                   # fewer than two systems beat the training mean here
        return head + [f"In their own units, fewer than two systems beat the training mean on the training part, so CFA is not possible "
                       f"there. The best single system, chosen on training: {b['group'][0]} ({b['type']}), test {M.NAMES[metric]} {b['test']:.4f}."], \
            {"cfa": None, "best_single": best}
    c = S["picks"]["cfa"]
    ps, pc = S["_preds"]["best_single"], S["_preds"]["cfa"]
    own = compare(yB, {"best_single": ps, "cfa": pc}, metric, 2, sign, cluster=cluster)["cfa"]
    iv = lambda d: f"[{d[0]:+.4f}, {d[1]:+.4f}]"
    name = M.NAMES[metric]
    L = head + [
         "The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts "
         "between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted "
         "means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), "
         "and everything is again chosen on the training part (`cfa/units.py`).", "",
         f"CFA's choice minus the best single system, in the forecasts' own units, on all {len(yB):,} test items: {sign * (c['test'] - b['test']):+.4f} "
         f"{iv(own['diff_vs_best_single'])}: {own['verdict']}. Best single system, chosen on training: {b['group'][0]} ({b['type']}), "
         f"{b['test']:.4f}; CFA's choice: {c['type']} of {'+'.join(c['group'])}, {c['test']:.4f}.", "",
         f"| Against | Items | {name} of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |",
         "|---|---|---|---|---|---|"]
    out = {"best_single": best, "cfa": {"choice": f"{c['type']} of {'+'.join(c['group'])}", "test": c["test"]}, "cfa_vs_best_single": own, "outside": {}}
    for ext_name, ext in outside.items():
        ok = ~np.isnan(ext)
        vs = compare(yB[ok], {"best_single": ext[ok], "single": ps[ok], "cfa": pc[ok]}, metric, 2, sign, cluster=cluster[ok])
        val = lambda p: float(M.measure(metric, yB[ok], p[ok], M.ones(int(ok.sum())), 2)[0])
        v = {"ext": val(ext), "single": val(ps), "cfa": val(pc)}
        L.append(f"| {ext_name} | {ok.sum():,} | {v['ext']:.4f} | {sign * (v['single'] - v['ext']):+.4f} {iv(vs['single']['diff_vs_best_single'])} | "
                 f"{sign * (v['cfa'] - v['ext']):+.4f} {iv(vs['cfa']['diff_vs_best_single'])} | {vs['cfa']['verdict'].replace('the best single model', ext_name)} |")
        out["outside"][ext_name] = {"items": int(ok.sum()), "values": v, "single": vs["single"], "cfa": vs["cfa"]}
    return L, out


# Items in groups (grouped.py) whose target is a quantity, such as each basin's daily river flow: the measure is computed
# inside each group (Nash-Sutcliffe efficiency), the cognitive diversity from the scales inside each group, and the fused
# output stays in the systems' own units.
from .grouped import Groups, _Outcome, _Scales                          # noqa: E402


class _GroupUnitScales(_Scales):
    def fused(self, cols, method, part, ds=None, perf=None):
        if part == "B":
            return None
        cols = list(cols)
        if method in ("ASC", "ARC"):
            w = np.ones(len(cols))
        else:
            v = (ds if method in ("WSCDS", "WRCDS") else perf)[cols]
            w = 1.0 / v if method in RANK else v
        w = w / w.sum()
        G = self.G
        if method not in RANK:                                     # weighted mean of the systems' own outputs
            return G.raw[:, cols] @ w
        r = G.rank[:, cols] @ w.astype(np.float32)                 # fused rank, read off the group's pooled outputs of these systems
        return _qmap(G.raw, np.array(cols), r.astype(float), G.start)


@nb.njit(parallel=True)          # no cache: cached parallel functions can share internal names and call each other's loops
def _qmap(raw, cols, r, start):
    """Each item's fused rank (0 to 1) read off its group's pooled outputs of the systems cols (linear, as np.quantile)."""
    out = np.empty(len(r))
    k = len(cols)
    for g in nb.prange(len(start) - 1):
        a, b = start[g], start[g + 1]
        pool = np.empty((b - a) * k)
        for i in range(b - a):
            for j in range(k):
                pool[i * k + j] = raw[a + i, cols[j]]
        pool.sort()
        n = len(pool)
        for i in range(a, b):
            pos = min(max(r[i], 0.0), 1.0) * (n - 1)
            lo = int(np.floor(pos))
            hi = min(lo + 1, n - 1)
            out[i] = pool[lo] + (pos - lo) * (pool[hi] - pool[lo])
    return out


class _GroupUnitOutcome(_Outcome):
    def chance(self):                    # a no-skill output when given (Naive 2), else the group's own mean (NSE 0)
        return self.run(self.G.base)[:2] if self.G.base is not None else (0.0, 0.0)


class UnitGroups(Groups):
    """Groups whose systems' outputs are in the target's units (no scaling of the output). base: a no-skill output per item."""
    scales_cls, outcome_cls = _GroupUnitScales, _GroupUnitOutcome

    def __init__(self, S, y, g, metric="q_nse", ideal=None, base=None):
        super().__init__(S, y, g, metric, ideal)
        self.raw = np.asarray(S, float)[self.order]
        self.base = None if base is None else np.asarray(base, float)[self.order]

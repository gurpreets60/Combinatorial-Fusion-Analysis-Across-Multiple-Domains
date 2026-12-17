"""Figures in the thesis's style (~/MastersThesis-AgePrediction/analysis/68_single_figures.py).

  combos.png  every group of the six selected models on the test part: score combinations as red dots, rank combinations as
              blue triangles, the best single model as a dashed line, CFA's own choice ringed; one panel per weighting
              (the layout of Patten et al.'s figures)
  rsc.png     the rank-score characteristic functions of the six selected models (training part, out of fold)
  knee.png    the cognitive diversity of every pair, sorted, with the knee (Xu et al.'s selection)
  cd.png      the cognitive diversity of every pair of the models, as a grid
"""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from .core import WEIGHTING
from .metrics import HIGHER, NAMES
from .models import KIND, LABEL

INK, INK2, BASE, SURF, GRID = "#0b0b0b", "#52514e", "#c3c2b7", "#ffffff", "#e1e0d9"
BLUE, RED = "#2a78d6", "#d03b3b"
KCOL = {"linear": "#2a78d6", "probabilistic": "#7a5c3e", "additive": "#eb6834", "kernel": "#1baf7a", "neighbours": "#eda100",
        "single tree": "#8a8a8a", "bagged trees": "#e87ba4", "boosted trees": "#008a17", "neural network": "#6a4ce2"}
plt.rcParams.update({"font.family": "sans-serif", "font.size": 8.5, "axes.titlesize": 9.2, "axes.titleweight": "bold", "axes.edgecolor": BASE,
                     "axes.labelcolor": INK2, "text.color": INK, "xtick.color": INK2, "ytick.color": INK2, "axes.grid": True, "grid.color": GRID,
                     "grid.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False, "axes.facecolor": SURF, "figure.facecolor": SURF,
                     "legend.frameon": False, "lines.linewidth": 1.8, "savefig.bbox": "tight", "savefig.dpi": 200})


def lab(m):
    return LABEL.get(m, m)


def combos(R, title, path: Path):
    metric = R["metric"]
    up = HIGHER[metric]
    best, cfa = R["picks"]["best_single"], R["picks"].get("cfa")
    C = R["combos"]
    groups = list(dict.fromkeys(c["letters"] for c in C))
    val = {(c["letters"], c["type"]): c["test"] for c in C}
    x = np.arange(len(groups))
    size = np.array([len(g) for g in groups])
    better = (lambda v: v > best["test"]) if up else (lambda v: v < best["test"])
    fig, axes = plt.subplots(3, 1, figsize=(10.2, 8.4), sharex=True, sharey=True)
    fig.subplots_adjust(hspace=0.36, top=0.9, bottom=0.14)
    kmax = size.max()
    for ax, (name, sm, rm) in zip(axes, WEIGHTING):
        s = np.array([val[(g, sm)] for g in groups])
        r = np.array([val[(g, rm)] for g in groups])
        edge = np.cumsum([np.sum(size == k) for k in range(2, kmax + 1)])
        for k, (a, b) in zip(range(2, kmax + 1), zip(np.r_[0, edge[:-1]], edge)):
            if k % 2 == 1:
                ax.axvspan(a - 0.5, b - 0.5, color="#f4f3ef", lw=0, zorder=0)
            ax.text((a + b - 1) / 2, 1.02, f"{k}" if b - a < 3 else f"{k} models", transform=ax.get_xaxis_transform(), ha="center",
                    fontsize=7.2, color=INK2)
        ax.axhline(best["test"], color=INK2, lw=1.1, ls=(0, (4, 2)), zorder=2, label="best single model")
        d = 0.17
        ax.scatter(x - d, s, s=24, marker="o", color=RED, edgecolor=SURF, lw=0.5, zorder=4, label="score combination")
        ax.scatter(x + d, r, s=30, marker="^", color=BLUE, edgecolor=SURF, lw=0.5, zorder=3, label="rank combination")
        if cfa and cfa["type"] in (sm, rm):
            gi = groups.index(cfa["letters"]) + (-d if cfa["type"] == sm else d)
            ax.scatter([gi], [cfa["test"]], s=150, facecolor="none", edgecolor=INK, lw=1.2, zorder=5, label="CFA's choice (made on the training part)")
        ns, nr = int(better(s).sum()), int(better(r).sum())
        ax.set_title(f"{name}: {ns} of {len(groups)} score and {nr} of {len(groups)} rank combinations beat the best single model on the test part",
                     loc="left", pad=16, fontsize=8.8)
        ax.set(ylabel=f"{NAMES[metric]}\n{'up' if up else 'down'} = better", xlim=(-0.8, len(x) - 0.2))
        allv = np.r_[s, r, best["test"]]
        pad = 0.08 * max(np.ptp(allv), 1e-9)
        ax.set_ylim(allv.min() - pad, allv.max() + pad)
        ax.grid(axis="x", visible=False)
        ax.text(1.0, best["test"], " best single", transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=7.6, color=INK2, clip_on=False)
    axes[-1].set_xticks(x, groups, rotation=90, fontsize=6.6)
    axes[-1].set_xlabel("model combination", fontsize=8.5)
    key = ";  ".join(f"{R['letters'][m]} = {lab(m)}" for m in R["six"])
    bname = f"{lab(best['group'][0])} ({'rank' if best['type'] == 'ARC' else 'score'}), {best['test']:.4f}"
    fig.suptitle(f"{title}. Best single model (chosen on the training part): {bname}.\n{key}", x=0.01, ha="left", fontsize=8.6, color=INK2, y=0.985)
    h, l = [], []
    for ax in axes:
        for a, b in zip(*ax.get_legend_handles_labels()):
            if b not in l:
                h.append(a), l.append(b)
    fig.legend(h, l, loc="lower center", ncol=4, bbox_to_anchor=(0.5, 0.0), fontsize=8)
    fig.savefig(path)
    plt.close(fig)


def rsc(R, rsc_six, title, path: Path):
    fig, ax = plt.subplots(figsize=(6.4, 4.0))
    n = len(rsc_six)
    x = np.arange(1, n + 1)
    styles = ["-", (0, (5, 2)), (0, (1, 1.6)), (0, (7, 2, 1.5, 2)), (0, (2.5, 2.5)), (0, (8, 3))]
    for i, m in enumerate(R["six"]):
        ax.plot(x, rsc_six[:, i], color=KCOL[KIND.get(m, "linear")], ls=styles[i % len(styles)], lw=1.7, label=f"{R['letters'][m]}  {lab(m)}")
    ax.set(xlabel=f"rank: the {n:,} training items, from the highest score (left) to the lowest", ylabel="normalised score", xlim=(1, n), ylim=(-0.02, 1.02))
    ax.set_title(title, loc="left")
    ax.legend(fontsize=7.6, loc="upper right")
    fig.savefig(path)
    plt.close(fig)


def knee(sel, title, path: Path):
    y = np.array(sel["curve"])
    kn = sel["knee_rank"]
    x = np.arange(1, len(y) + 1)
    fig, ax = plt.subplots(figsize=(6.4, 3.6))
    ax.plot(x, y, color=BLUE, lw=1.1, marker="o", ms=3, mew=0, label="pairs, sorted by cognitive diversity")
    ax.plot([kn, kn], [0, y[kn - 1]], color=RED, lw=1.0, ls=(0, (1.5, 1.8)))
    ax.plot([kn], [y[kn - 1]], marker="o", ms=7, color=RED, mec=SURF, ls="none", label=f"knee (Kneedle): pair {kn} of {len(y)}")
    ax.set(xlabel="pair of eligible models, from most to least diverse", ylabel="cognitive diversity", xlim=(0.5, len(y) + 0.5), ylim=(0, y.max() * 1.08))
    ax.set_title(title, loc="left")
    ax.legend(fontsize=7.6)
    fig.savefig(path)
    plt.close(fig)


def cd_grid(R, title, path: Path):
    names = R["names"]
    cd = np.array(R["cd"])
    fig, ax = plt.subplots(figsize=(5.6, 4.8))
    im = ax.imshow(cd, cmap="Blues")
    ax.set_xticks(range(len(names)), names, rotation=90)
    ax.set_yticks(range(len(names)), names)
    ax.grid(False)
    for i in range(len(names)):
        for j in range(len(names)):
            ax.text(j, i, f"{cd[i, j]:.2f}", ha="center", va="center", fontsize=6, color=INK if cd[i, j] < 0.6 * cd.max() else SURF)
    fig.colorbar(im, ax=ax, shrink=0.8, label="cognitive diversity")
    ax.set_title(title, loc="left")
    fig.savefig(path)
    plt.close(fig)


def splits(R, title, path: Path):
    """One split or eleven: left, each split's test value for the best single model and CFA's choice; right, their
    difference with that split's own 95% bootstrap interval (what a single-split study would have reported)."""
    O = R["one_vs_many"]
    rows = O["rows"]
    x = np.arange(len(rows))
    seeds = [str(r["seed"]) for r in rows]
    met = NAMES[R["metric"]]
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.2, 3.7))
    for xi, r in zip(x, rows):
        a.plot([xi, xi], [r["best_single"], r["cfa"]], color=BASE, lw=1.0, zorder=1)
    a.scatter(x, [r["best_single"] for r in rows], marker="s", s=30, color=INK2, zorder=3, label="best single model")
    a.scatter(x, [r["cfa"] for r in rows], marker="o", s=30, color=RED, zorder=4, label="CFA's choice")
    a.set(xticks=x, xlabel="split (seed; 0 = the main split)", ylabel=f"{met} on the test part\n{'up' if HIGHER[R['metric']] else 'down'} = better")
    a.set_xticklabels(seeds)
    a.legend(fontsize=7.6)
    a.set_title("Each split's answer", loc="left")
    d = np.array([r["diff"] for r in rows])
    lo, hi = np.array([r["ci"][0] for r in rows]), np.array([r["ci"][1] for r in rows])
    col = [BLUE if l > 0 else RED if h < 0 else INK2 for l, h in zip(lo, hi)]
    b.axhline(0, color=INK2, lw=1.0, ls=(0, (4, 2)), zorder=1)
    b.vlines(x, lo, hi, color=BASE, lw=2.2, zorder=2)
    b.scatter(x, d, s=30, c=col, zorder=3)
    b.set(xticks=x, xlabel="split (seed; 0 = the main split)", ylabel="CFA minus best single\n+ = CFA better")
    b.set_xticklabels(seeds)
    vs = O["verdicts"]
    b.set_title(f"With its own 95% interval: beat {vs['beat the best single model']}, no gain shown {vs['no gain shown']}, "
                f"worse {vs['worse than the best single model']}", loc="left", fontsize=8.6)
    fig.suptitle(title, x=0.01, ha="left", fontsize=9.2, weight="bold")
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)

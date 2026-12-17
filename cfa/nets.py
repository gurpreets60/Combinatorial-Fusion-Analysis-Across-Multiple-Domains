"""Many copies of one neural network, trained side by side on the GPU: one copy per fold and split, each with its own rows,
weights, mini-batches and early stopping. A small data set's 66 fits (11 splits x (5 folds + 1 refit)) take about as long
as one fit.

VARIANTS: the same model (a feed-forward network) with very different hyperparameters: depth, width, activation, dropout,
weight decay, optimiser, learning rate, batch size, and when training stops. `base` is the panel's network (models.TorchMLP)."""
from __future__ import annotations

import math

import numpy as np
import torch

from .models import DEV

BASE = dict(hidden=(256, 128), act="relu", drop=0.1, in_drop=0.0, lr=1e-3, wd=1e-4, opt="adamw", batch=1.0, epochs=300,
            patience=25, residual=False, periodic=False, fixed=False)
VARIANTS = {
    "base": {},                                                                          # 2 layers, the panel's network
    "small_smooth": dict(hidden=(16,), act="tanh", drop=0.0, lr=3e-3, wd=0.3),           # 16 units, strong weight decay
    "wide": dict(hidden=(2048,), drop=0.0, lr=3e-4, wd=0.0),                             # one layer of 2,048 units, nothing to hold it back
    "deep": dict(hidden=(128,) * 8, act="silu", drop=0.0, wd=1e-2, residual=True),       # 8 residual layers
    "dropout": dict(hidden=(512, 512, 512), drop=0.5, in_drop=0.2, wd=1e-3),             # half the units and a fifth of the inputs dropped
    "periodic": dict(periodic=True),                                                     # sines and cosines of the inputs first (Gorishniy et al. 2022)
    "sgd": dict(hidden=(100, 50), act="tanh", drop=0.0, opt="sgd", lr=0.03, wd=0.0),     # plain gradient descent with momentum
    "overfit": dict(hidden=(128, 128), drop=0.0, lr=3e-3, wd=0.0, batch=0.25, epochs=60, fixed=True),   # small batches, no early stopping
}
TEXT = {"base": "two layers (256, 128), ReLU, dropout 0.1, AdamW, early stopping",
        "small_smooth": "one layer of 16 tanh units, weight decay 0.3",
        "wide": "one layer of 2,048 ReLU units, no dropout, no weight decay, learning rate 0.0003",
        "deep": "eight residual layers of 128 SiLU units, weight decay 0.01",
        "dropout": "three layers of 512, half of the units and a fifth of the inputs dropped",
        "periodic": "sines and cosines of every input first, then (256, 128)",
        "sgd": "two tanh layers (100, 50), gradient descent with momentum, no weight decay",
        "overfit": "two layers of 128, batches four times smaller, learning rate 0.003, 60 epochs without early stopping"}
ACT = {"relu": torch.relu, "tanh": torch.tanh, "silu": torch.nn.functional.silu, "sigmoid": torch.sigmoid}


class Layer(torch.nn.Module):
    """M linear maps at once: (M, B, a) -> (M, B, b), with nn.Linear's starting weights."""

    def __init__(self, M, a, b, g):
        super().__init__()
        r = 1.0 / math.sqrt(a)
        self.W = torch.nn.Parameter((torch.rand(M, a, b, generator=g, device=DEV) * 2 - 1) * r)
        self.b = torch.nn.Parameter((torch.rand(M, 1, b, generator=g, device=DEV) * 2 - 1) * r)

    def forward(self, x):
        return torch.baddbmm(self.b, x, self.W)


class Norm(torch.nn.Module):
    """Layer normalisation, one scale and shift per copy and unit."""

    def __init__(self, M, a):
        super().__init__()
        self.s, self.t = torch.nn.Parameter(torch.ones(M, 1, a, device=DEV)), torch.nn.Parameter(torch.zeros(M, 1, a, device=DEV))

    def forward(self, x):
        return (x - x.mean(-1, keepdim=True)) / (x.std(-1, keepdim=True, unbiased=False) + 1e-5) * self.s + self.t


class Net(torch.nn.Module):
    def __init__(self, M, d, out, c, g):
        super().__init__()
        self.c, self.act = c, ACT[c["act"]]
        if c["periodic"]:                                        # 16 trainable frequencies per input (fewer for wide data)
            f = max(1, min(16, 4096 // max(d, 1) // 2))
            self.freq = torch.nn.Parameter(torch.randn(M, 1, d, f, generator=g, device=DEV) * 0.3)
            d = d * 2 * f
        sizes = [d, *c["hidden"]]
        self.layers = torch.nn.ModuleList(Layer(M, a, b, g) for a, b in zip(sizes, sizes[1:]))
        self.norms = torch.nn.ModuleList(Norm(M, b) for b in sizes[1:]) if c["residual"] else None
        self.out = Layer(M, sizes[-1], out, g)
        self.g = g

    def drop(self, x, p):
        if not self.training or p == 0:
            return x
        return x * (torch.rand(x.shape, generator=self.g, device=DEV) >= p) / (1 - p)

    def forward(self, x):
        x = self.drop(x, self.c["in_drop"])
        if self.c["periodic"]:
            z = 2 * math.pi * x[..., None] * self.freq
            x = torch.cat([torch.sin(z), torch.cos(z)], -1).flatten(2)
        for i, l in enumerate(self.layers):
            h = l(x)
            if self.norms is not None:
                h = self.norms[i](h)
            h = self.drop(self.act(h), self.c["drop"])
            x = x + h if self.norms is not None and i > 0 else h
        return self.out(x)


def losses(z, y, mask, task):
    """Mean loss per copy over its valid rows. z (M, B, out), y (M, B), mask (M, B)."""
    if task == "multiclass":
        l = torch.nn.functional.cross_entropy(z.flatten(0, 1), y.flatten().long(), reduction="none").view(y.shape)
    elif task == "binary":
        l = torch.nn.functional.binary_cross_entropy_with_logits(z[..., 0], y, reduction="none")
    else:
        l = (z[..., 0] - y) ** 2
    return (l * mask).sum(1) / mask.sum(1).clamp(min=1)


def fit_predict(jobs, task, k, conf, seed=0, budget=4.0e9):
    """Train one copy per job and score its rows. jobs: [(X train, y train, [X to score, ...])]. Returns, per job, the list of
    scores: a number per row (binary: probability; regression: prediction) or a probability per class. The jobs are split
    into groups when they would need more than `budget` bytes of GPU memory (the rows, and five times the first layer's
    weights: the weights, their gradients, the optimiser's two averages and the best copy kept)."""
    c = {**BASE, **conf}
    wide = lambda d: d * (2 * max(1, min(16, 4096 // max(d, 1) // 2)) if c["periodic"] else 1) * c["hidden"][0]
    need = [4 * j[0].size + 20 * wide(j[0].shape[1]) for j in jobs]
    groups, cur, tot = [], [], 0
    for i, b in enumerate(need):
        if cur and tot + b > budget:
            groups.append(cur)
            cur, tot = [], 0
        cur.append(i)
        tot += b
    groups.append(cur)
    out = [None] * len(jobs)
    for gi, grp in enumerate(groups):
        for i, r in zip(grp, _group([jobs[i] for i in grp], task, k, c, seed + 1000 * gi)):
            out[i] = r
    return out


def _group(jobs, task, k, c, seed):
    M, d = len(jobs), max(j[0].shape[1] for j in jobs)
    g = torch.Generator(device=DEV).manual_seed(seed)
    rng = np.random.default_rng(seed)
    n = [len(j[0]) for j in jobs]
    N = max(n)
    X = torch.zeros(M, N, d, device=DEV)
    Y = torch.zeros(M, N, device=DEV)
    ym, ys = np.zeros(M), np.ones(M)
    tr, va = [], []
    for m, (Xm, y, _) in enumerate(jobs):
        X[m, :n[m], :Xm.shape[1]] = torch.as_tensor(np.asarray(Xm, np.float32))
        if task == "regression":
            ym[m], ys[m] = y.mean(), y.std() or 1.0
            y = (y - ym[m]) / ys[m]
        Y[m, :n[m]] = torch.as_tensor(np.asarray(y, np.float32))
        perm = rng.permutation(n[m])
        nv = max(int(0.1 * n[m]), 1)
        va.append(perm[:nv])
        tr.append(perm if c["fixed"] else perm[nv:])
    bs = 256 if N < 10000 else 1024 if N < 100000 else 4096
    bs = max(16, int(bs * c["batch"]))
    nt = np.array([len(t) for t in tr])
    S = int(np.ceil(nt.max() / bs))                              # steps per epoch, the same for every copy
    B = int(np.ceil(nt.max() / S))
    pos = np.full((M, S, B), -1)                                  # which places of a copy's shuffled rows make each batch
    for m in range(M):
        for s, p in enumerate(np.array_split(np.arange(nt[m]), S)):
            pos[m, s, :len(p)] = p
    pos = torch.as_tensor(pos, device=DEV)
    bmask, pos = (pos >= 0).float(), pos.clamp(min=0)
    T, V = torch.zeros(M, nt.max(), dtype=torch.long, device=DEV), torch.zeros(M, max(map(len, va)), dtype=torch.long, device=DEV)
    tmask, vmask = torch.zeros(M, nt.max(), device=DEV), torch.zeros(V.shape, device=DEV)
    for m in range(M):
        T[m, :nt[m]], tmask[m, :nt[m]] = torch.as_tensor(tr[m], device=DEV), 1.0
        V[m, :len(va[m])], vmask[m, :len(va[m])] = torch.as_tensor(va[m], device=DEV), 1.0
    ar = torch.arange(M, device=DEV)[:, None]
    net = Net(M, d, k if task == "multiclass" else 1, c, g)
    P = list(net.parameters())
    opt = (torch.optim.SGD(P, lr=c["lr"], momentum=0.9, weight_decay=c["wd"]) if c["opt"] == "sgd"
           else torch.optim.AdamW(P, lr=c["lr"], weight_decay=c["wd"], fused=DEV == "cuda"))
    best, keep = torch.full((M,), np.inf, device=DEV), [p.detach().clone() for p in P]
    wait, done = torch.zeros(M, device=DEV), torch.zeros(M, dtype=torch.bool, device=DEV)

    def val():
        with torch.no_grad():
            parts = [(losses(net(X[ar, V[:, i:i + 16384]]), Y[ar, V[:, i:i + 16384]], vmask[:, i:i + 16384], task),
                      vmask[:, i:i + 16384].sum(1)) for i in range(0, V.shape[1], 16384)]
            return sum(l * w for l, w in parts) / sum(w for _, w in parts)
    big = N > 20000                                              # big tables: many steps per epoch, so fewer epochs
    for ep in range(min(c["epochs"], 100) if big else c["epochs"]):
        net.train()
        r = torch.rand(M, T.shape[1], generator=g, device=DEV) + 2.0 * (1 - tmask)      # padding sorts last
        order = T.gather(1, r.argsort(1))
        for s in range(S):
            idx = order.gather(1, pos[:, s])
            opt.zero_grad(set_to_none=True)
            losses(net(X[ar, idx]), Y[ar, idx], bmask[:, s], task).sum().backward()      # a sum over copies: each learns alone
            if c["opt"] == "sgd":                                  # plain SGD can blow up: cap each copy's gradient length at 1
                norm = torch.sqrt(sum((p.grad ** 2).flatten(1).sum(1) for p in P))
                scale = (1.0 / norm.clamp(min=1.0))
                for p in P:
                    p.grad *= scale.view(-1, *([1] * (p.dim() - 1)))
            opt.step()
        if c["fixed"]:
            continue
        net.eval()
        v = val()
        better = (v < best - 1e-6) & ~done
        best = torch.where(better, v, best)
        for q, p in zip(keep, P):                                 # torch.where, not q[better] = p[better]: no wait for the GPU
            torch.where(better.view(-1, *([1] * (p.dim() - 1))), p.detach(), q, out=q)
        wait = torch.where(better, torch.zeros_like(wait), wait + 1)
        done |= wait > (10 if big else c["patience"])
        if bool(done.all()):
            break
    if not c["fixed"]:
        with torch.no_grad():
            for q, p in zip(keep, P):
                p.copy_(q)
    net.eval()
    res = [[] for _ in jobs]
    with torch.no_grad():
        for part in range(len(jobs[0][2])):
            sz = [len(j[2][part]) for j in jobs]
            out = []
            for i in range(0, max(sz), 16384):
                Z = torch.zeros(M, min(16384, max(sz) - i), d, device=DEV)
                for m, j in enumerate(jobs):
                    x = j[2][part][i:i + 16384]
                    if len(x):
                        Z[m, :len(x), :x.shape[1]] = torch.as_tensor(np.asarray(x, np.float32))
                z = net(Z)
                z = torch.softmax(z, -1) if task == "multiclass" else torch.sigmoid(z[..., 0]) if task == "binary" else z[..., 0]
                out.append(z.cpu().numpy())
            out = np.concatenate(out, 1).astype(float)
            for m in range(M):
                o = out[m, :sz[m]]
                res[m].append(o * ys[m] + ym[m] if task == "regression" else o)
    return res

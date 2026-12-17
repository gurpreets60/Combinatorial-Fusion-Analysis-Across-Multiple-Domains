"""TXT-11: which documents answer a query? Six small BEIR sets (scientific claims, nutrition, finance, arguments, citations,
COVID-19). Seven scoring systems, none trained here:
  two that count words          BM25; query likelihood (a language model of each document, Dirichlet smoothing)
  four small text encoders      MiniLM, BGE, E5, GTE: the cosine of the query's and the document's vectors
  one re-ranker                 MiniLM cross-encoder: reads the query and the document together
Each set in run order: score; keep each query's 100 best documents by every system but the re-ranker (the union is the query's
list, and every system scores all of it); choose on 80% of the queries, test on 20%, ten more random splits.
Measure: NDCG@10, averaged over the queries (BEIR's measure). Papers: Bruch, Gai & Ingber (2023), fusion of BM25 and MiniLM;
Thakur et al. (2021), BEIR.
Run: .venv/bin/python -I projects/Others/TXT-11_*/run.py [set ...]"""
import io
import json
import re
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.sparse as sp
import Stemmer
import torch
from transformers import AutoModel, AutoModelForSequenceClassification, AutoTokenizer
from transformers.utils.logging import disable_progress_bar

from cfa import fetch
from cfa.grouped import Groups, crossfit, run_grouped

disable_progress_bar()
HERE = Path(__file__).resolve().parent
SETS = {"scifact": "scientific claims (SciFact)", "nfcorpus": "nutrition questions (NFCorpus)", "fiqa": "financial questions (FiQA)",
        "arguana": "counter-arguments (ArguAna)", "scidocs": "citations (SCIDOCS)", "trec-covid": "COVID-19 questions (TREC-COVID)"}
HF = "https://huggingface.co/{}/resolve/main/{}"
#          repository, pooling, text before a query, text before a document, most tokens
ENC = {"MiniLM": ("sentence-transformers/all-MiniLM-L6-v2", "mean", "", "", 256), "BGE": ("BAAI/bge-small-en-v1.5", "cls", "Represent this sentence for searching relevant passages: ", "", 512),
       "E5": ("intfloat/e5-small-v2", "mean", "query: ", "passage: ", 512), "GTE": ("thenlper/gte-small", "mean", "", "", 512)}
RERANK = "cross-encoder/ms-marco-MiniLM-L6-v2"
STOP = set("a an and are as at be but by for if in into is it no not of on or such that the their then there these they this to was will with".split())
# Published NDCG@10: BM25 from the BEIR paper (Table 2); the encoders from their own model cards
PUB = {"BM25": dict(zip(SETS, [0.665, 0.325, 0.236, 0.315, 0.158, 0.656])), "BGE": dict(zip(SETS, [0.713, 0.343, 0.403, 0.596, 0.205, 0.759])),
       "E5": dict(zip(SETS, [0.689, 0.324, 0.374, 0.417, 0.178, 0.745])), "GTE": dict(zip(SETS, [0.727, 0.348, 0.394, 0.554, 0.214, 0.665]))}
# Bruch et al., Table 2: NDCG at 100 (SciFact, NFCorpus) or 1,000 (FiQA) of BM25, MiniLM, their weighted sum and reciprocal rank fusion
BRUCH = {"scifact": (100, 0.698, 0.681, 0.753, 0.730), "nfcorpus": (100, 0.268, 0.296, 0.327, 0.312), "fiqa": (1000, 0.315, 0.467, 0.496, 0.464)}


def load(s):
    z = zipfile.ZipFile(fetch(f"https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/{s}.zip", "TXT-11"))
    docs = [json.loads(l) for l in io.TextIOWrapper(z.open(f"{s}/corpus.jsonl"), "utf-8")]
    q = {d["_id"]: d["text"] for d in map(json.loads, io.TextIOWrapper(z.open(f"{s}/queries.jsonl"), "utf-8"))}
    rel = pd.read_csv(z.open(f"{s}/qrels/test.tsv"), sep="\t", dtype={"query-id": str, "corpus-id": str})
    rel = rel[rel.score > 0]
    qid = list(dict.fromkeys(rel["query-id"]))
    return [d["_id"] for d in docs], [(d.get("title", "") + " " + d["text"]).strip() for d in docs], qid, [q[i] for i in qid], rel


def words(texts, vocab=None):
    """Stemmed word counts, one row per text. Without a vocabulary one is built."""
    stem, memo, new = Stemmer.Stemmer("porter"), {}, vocab is None
    vocab = {} if new else vocab
    r, c = [], []
    for i, t in enumerate(texts):
        for w in re.findall(r"[a-z0-9]+", t.lower()):
            if w in STOP:
                continue
            if w not in memo:
                memo[w] = stem.stemWord(w)
            j = vocab.setdefault(memo[w], len(vocab)) if new else vocab.get(memo[w])
            if j is not None:
                r.append(i), c.append(j)
    return sp.csr_matrix((np.ones(len(r), np.float32), (r, c)), (len(texts), len(vocab))), vocab


def lexical(docs, queries, k1=0.9, b=0.4, mu=1000):
    T, vocab = words(docs)
    Q, _ = words(queries, vocab)
    n, length = T.shape[0], np.asarray(T.sum(1)).ravel()
    df = np.bincount(T.indices, minlength=T.shape[1])
    row = np.repeat(np.arange(n), np.diff(T.indptr))
    bm, ql = T.copy(), T.copy()
    bm.data = T.data / (T.data + k1 * (1 - b + b * length[row] / length.mean())) * np.log(1 + (n - df + 0.5) / (df + 0.5))[T.indices]
    share = np.asarray(T.sum(0)).ravel() / length.sum()
    ql.data = np.log1p(T.data / (mu * share[T.indices]))
    known = np.asarray(Q.sum(1)).ravel()
    return {"BM25": (Q @ bm.T).toarray().astype(np.float32),
            "query likelihood": ((Q @ ql.T).toarray() + known[:, None] * np.log(mu / (mu + length))[None]).astype(np.float32)}


def model_dir(repo):
    d = "TXT-11/models/" + repo.split("/")[1]
    for f in ("config.json", "model.safetensors", "tokenizer.json", "tokenizer_config.json", "vocab.txt"):
        p = fetch(HF.format(repo, f), d, f)
    return p.parent


@torch.no_grad()
def encode(name, texts, query):
    repo, pool, pq, pd_, most = ENC[name]
    d = model_dir(repo)
    tok = AutoTokenizer.from_pretrained(d, local_files_only=True)
    net = AutoModel.from_pretrained(d, local_files_only=True, use_safetensors=True, dtype=torch.float16).cuda().eval()
    pre, out = pq if query else pd_, np.empty((len(texts), net.config.hidden_size), np.float32)
    order = np.argsort([-len(t) for t in texts])
    for i in range(0, len(texts), 128):
        j = order[i:i + 128]
        t = tok([pre + texts[k] for k in j], padding=True, truncation=True, max_length=most, return_tensors="pt").to("cuda")
        h = net(**t).last_hidden_state.float()
        m = t["attention_mask"][..., None]
        v = h[:, 0] if pool == "cls" else (h * m).sum(1) / m.sum(1)
        out[j] = torch.nn.functional.normalize(v, dim=1).cpu().numpy()
    return out


@torch.no_grad()
def rerank(queries, docs, qi, di):
    d = model_dir(RERANK)
    tok = AutoTokenizer.from_pretrained(d, local_files_only=True)
    net = AutoModelForSequenceClassification.from_pretrained(d, local_files_only=True, use_safetensors=True, dtype=torch.float16).cuda().eval()
    order, out = np.argsort([-(len(docs[j]) + len(queries[i])) for i, j in zip(qi, di)]), np.empty(len(qi), np.float32)
    for a in range(0, len(qi), 256):
        k = order[a:a + 256]
        t = tok([queries[i] for i in qi[k]], [docs[j] for j in di[k]], padding=True, truncation=True, max_length=384, return_tensors="pt").to("cuda")
        out[k] = net(**t).logits[:, 0].float().cpu().numpy()
    return out


def ndcg(F, gain, ideal, k):
    """Mean NDCG@k of a full score matrix (queries x documents). gain: the same shape, sparse."""
    top = np.argsort(-F, axis=1, kind="stable")[:, :k]
    g = np.stack([gain[i].toarray().ravel()[t] for i, t in enumerate(top)])
    return float(((g / np.log2(np.arange(k) + 2)).sum(1) / ideal).mean())


def one(s):
    did, docs, qid, queries, rel = load(s)
    at, qt = {d: i for i, d in enumerate(did)}, {q: i for i, q in enumerate(qid)}
    best = rel.groupby("query-id").score.apply(lambda v: np.sort(v.to_numpy(float))[::-1])     # the perfect list counts every judged document,
    ideal = lambda k: np.array([(best[q][:k] / np.log2(np.arange(min(k, len(best[q]))) + 2)).sum() for q in qid])   # also one missing from the collection
    lost = int((~rel["corpus-id"].isin(at)).sum())
    rel = rel[rel["corpus-id"].isin(at)]
    gain = sp.csr_matrix((rel.score.to_numpy(float), (rel["query-id"].map(qt), rel["corpus-id"].map(at))), (len(qid), len(did)))
    store = Path(__file__).resolve().parents[3] / "data" / "TXT-11" / f"{s}_scores.npz"
    if not store.exists():
        F = lexical(docs, queries)
        for m in ENC:
            F[m] = encode(m, queries, True) @ encode(m, docs, False).T
        same = [(i, at[q]) for i, q in enumerate(qid) if q in at]      # ArguAna: the query itself is in the collection
        for f in F.values():
            for i, j in same:
                f[i, j] = f[i].min()
        keep = np.zeros((len(qid), len(did)), bool)
        for f in F.values():
            np.put_along_axis(keep, np.argpartition(-f, 100, axis=1)[:, :100], True, 1)
        for i, j in same:
            keep[i, j] = False
        qi, di = np.nonzero(keep)
        full = {m: ndcg(f, gain, ideal(10), 10) for m, f in F.items()}
        if s in BRUCH:                                              # their two systems, weighted sum (0.8 on the encoder) and rank fusion
            k, B, S = BRUCH[s][0], F["BM25"], F["MiniLM"]
            W = 0.8 * (S + 1) / (S.max(1, keepdims=True) + 1) + 0.2 * B / np.maximum(B.max(1, keepdims=True), 1e-9)
            r = lambda f: np.argsort(np.argsort(-f, axis=1, kind="stable"), axis=1) + 1
            full |= {"bruch": [ndcg(f, gain, ideal(k), k) for f in (B, S, W, 1 / (60 + r(B)) + 1 / (60 + r(S)))]}
        X = {m: f[qi, di] for m, f in F.items()} | {"re-ranker": rerank(queries, docs, qi, di)}
        np.savez(store, X=np.stack(list(X.values()), 1), names=list(X), qi=qi, di=di, full=json.dumps(full))
    z = np.load(store)
    names, qi, di, full = [str(n) for n in z["names"]], z["qi"], z["di"], json.loads(str(z["full"]))
    y = np.asarray(gain[qi, di]).ravel()
    X, best = pd.DataFrame(z["X"], columns=names), dict(enumerate(ideal(10)))
    G = Groups(X.to_numpy(), y, qi, "q_ndcg10", best)
    cf, picks = crossfit(G, names)
    mm = lambda c: G.score[:, names.index(c)]
    rrf = lambda cs: sum(1 / (60 + (1 - G.rank[:, names.index(c)]) * np.repeat(G.n, G.n) + 1) for c in cs)
    base = {"the plain sum of scaled scores of all seven": G.value(G.score.sum(1)), "reciprocal rank fusion of all seven": G.value(rrf(names)),
            "BM25 + MiniLM, reciprocal rank fusion": G.value(rrf(["BM25", "MiniLM"])), "BM25 + MiniLM, 0.2 and 0.8 of the scaled scores": G.value(0.2 * mm("BM25") + 0.8 * mm("MiniLM"))}
    rng = np.random.default_rng(0)
    d = cf["cfa"] - cf["best_single"]
    lo, hi = np.percentile(d[rng.integers(0, len(d), (1000, len(d)))].mean(1), [2.5, 97.5])
    sec = {"title": "All test queries (comparable with published numbers)", "lines": [
        "For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.", "", "| | NDCG@10 | Published |", "|---|---|---|",
        *[f"| {n} | {G.value(X[n].to_numpy()[G.order]).mean():.4f} | {PUB.get(n, {}).get(s, '-')} |" for n in names],
        *[f"| {k} | {v.mean():.4f} | - |" for k, v in base.items()],
        f"| best single system, chosen on the other queries | {cf['best_single'].mean():.4f} | - |", f"| **CFA's choice, chosen on the other queries** | **{cf['cfa'].mean():.4f}** | - |", "",
        f"CFA minus the best single: {d.mean():+.4f}, 95% interval [{lo:+.4f}, {hi:+.4f}]. CFA's choices: " + "; ".join(p["cfa"] for p in picks) + "."]}
    rep = {f"{n}, all test queries (published {PUB[n][s]})": round(full[n], 3) for n in PUB} | {k: round(float(v.mean()), 4) for k, v in base.items()} \
        | {"best single system, chosen on the other queries": round(float(cf["best_single"].mean()), 4), "CFA's choice, chosen on the other queries": round(float(cf["cfa"].mean()), 4)}
    pub = {f"BEIR / model cards, {n}": PUB[n][s] for n in PUB}
    if s in BRUCH:
        k, *v = BRUCH[s]
        what = ["BM25", "MiniLM", "their weighted sum (0.8 on the encoder)", "reciprocal rank fusion"]
        pub |= {f"Bruch et al., {w}, NDCG@{k}": x for w, x in zip(what, v)}
        rep |= {f"{w}, NDCG@{k} (published {x})": round(r, 3) for w, x, r in zip(what, v, full["bruch"])}
    print(s, {n: round(v, 3) for n, v in full.items() if n != "bruch"}, full.get("bruch"), {k: round(float(v.mean()), 4) for k, v in (base | cf).items()})
    run_grouped("TXT-11", f"Search: {SETS[s]}", X, y, qi, "q_ndcg10", HERE / s.replace("-", "_"), unit="queries", ideal=best, G=G, sections=[sec],
                ready="Two word-count scorers, four small text encoders and a re-ranker, all ready-made.", published=pub, reproduced=rep,
                paper="Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); "
                      "Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks",
                why_splits="ten more random splits of the queries",
                notes=[f"{len(qid):,} test queries with {np.diff(gain.indptr).mean():.1f} relevant documents on average, {len(did):,} documents; "
                       f"{len(qi) / len(qid):.0f} documents scored per query (the 100 best of each system but the re-ranker). "
                       + (f"{lost} relevant documents of the judgements are not in the collection; their queries count with what can be found, as in BEIR's own scoring. " if lost else "") +
                       "The perfect list that NDCG compares with uses every relevant document, also those outside the list."])


if __name__ == "__main__":
    for s in sys.argv[1:] or SETS:
        one(s)

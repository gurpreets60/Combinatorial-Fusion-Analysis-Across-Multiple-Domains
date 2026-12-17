"""TXT-17: which CORD-19 articles answer a COVID-19 topic, from the 126 runs 28 teams submitted to TREC-COVID round 5.

Combinatorial fusion's first published use was on retrieval systems (Hsu & Taksa 2005); this is that setting with the
competition's own entries as the scoring systems, and nothing run by us. In run order:
  1. download every round-5 run and the round's official relevance judgements
  2. items: one topic and one article; a topic's candidate list is the union of the top 100 articles of every run
  3. systems: the 126 runs. A run's score for an article is its place in that run's own top 100 (1 for its first article,
     falling to 0); an article the run did not return there gets 0, the bottom of its list, as CombSUM and CombMNZ do
  4. groups: the 50 topics; NDCG@10 is computed inside each topic and averaged, and the scales and ranks are taken inside
     each topic too; 80% of the topics choose, 20% test, ten more random splits, and every topic scored by choices made on
     the other folds of topics
  5. beside the best single run, the two standard fusion methods of the retrieval literature on the same test topics:
     CombSUM (the mean of the scaled scores) and reciprocal rank fusion (the sum of 1/(60+rank)), over the same runs
Run: .venv/bin/python -I projects/Others/TXT-17_fusing_the_trec_covid_participants_own_r/run.py"""
import gzip
import json
import re
import urllib.request
import warnings
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch
from cfa.data import UA
from cfa.grouped import Groups, crossfit, run_grouped
from cfa.run import compare, index

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
DATA = HERE.parents[2] / "data" / "TXT-17"
BASE = "https://ir.nist.gov/trec-covid/"
DEPTH = 100                     # how far down each run is read; NDCG@10 only needs the top, fusion gains from more


def runs():
    """{run name: DataFrame(topic, doc, rank)} - every round-5 submission, read to DEPTH."""
    store = DATA / f"runs_depth{DEPTH}.pkl"
    if store.exists():
        return pd.read_pickle(store)
    with urllib.request.urlopen(urllib.request.Request(BASE + "archive/archive-round5.html", headers=UA), timeout=90) as r:
        names = re.findall(r'href="(round5/[^"]+\.gz)"', r.read().decode(errors="replace"))
    out = {}
    for rel in sorted(names):
        name = rel.split("/")[-1][:-3]
        rows = []
        with gzip.open(fetch(BASE + "archive/" + rel, "TXT-17", f"runs/{name}.gz"), "rt", errors="replace") as f:
            for line in f:
                p = line.split()
                if len(p) >= 4 and p[0].isdigit():
                    rank = int(p[3])
                    if rank <= DEPTH:
                        rows.append((int(p[0]), p[2], rank))
        if rows:
            out[name] = pd.DataFrame(rows, columns=["topic", "doc", "rank"]).drop_duplicates(["topic", "doc"])
    pd.to_pickle(out, store)
    return out


R = runs()
qrels = pd.read_csv(fetch(BASE + "data/qrels-covid_d5_j0.5-5.txt", "TXT-17", "qrels_round5.txt"),
                    sep=r"\s+", names=["topic", "round", "doc", "rel"])
rel = qrels.groupby(["topic", "doc"]).rel.max().clip(lower=0)
print(f"{len(R)} runs; judgements: {len(rel):,} topic-article pairs, {int((rel > 0).sum()):,} relevant, "
      f"{qrels.topic.nunique()} topics")

long = pd.concat([d.assign(run=n) for n, d in R.items()], ignore_index=True)
long = long[long.topic.isin(rel.index.get_level_values(0).unique())]
long["score"] = (DEPTH - long["rank"] + 1) / DEPTH               # 1 for a run's first article, falling to 1/DEPTH
wide = long.pivot_table(index=["topic", "doc"], columns="run", values="score", fill_value=0.0)
y = rel.reindex(wide.index).fillna(0).to_numpy(float)            # an article nobody judged counts as not relevant
g = wide.index.get_level_values(0).to_numpy()
names = list(wide.columns)
print(f"{len(wide):,} items over {len(np.unique(g))} topics ({len(wide) // max(len(np.unique(g)), 1):,} articles a topic on "
      f"average); {len(names)} runs; judged {float((~np.isnan(rel.reindex(wide.index))).mean()):.1%} of the items")
X = wide.reset_index(drop=True)

G = Groups(X.to_numpy(float), y, g, "q_ndcg10")
own = {c: float(G.value(X[c].to_numpy(float)[G.order]).mean()) for c in names}
top = sorted(own, key=own.get, reverse=True)
cf, picks = crossfit(G, names)
rep = {f"{c} alone, mean NDCG@10 over all {len(G.ids)} topics": round(own[c], 4) for c in top[:5]}
rep |= {"best single run, chosen on other topics (five folds), mean over all topics": round(float(cf["best_single"].mean()), 4),
        "CFA's choice, chosen on other topics (five folds), mean over all topics": round(float(cf["cfa"].mean()), 4)}

run_grouped("TXT-17", f"COVID-19 topics answered by CORD-19 articles, {len(names)} TREC-COVID runs", X, y, g, "q_ndcg10", HERE,
            ready=f"The {len(names)} ranked lists submitted to TREC-COVID round 5 by 28 teams; a run's score for an article is "
                  f"its place in that run's own top {DEPTH}, and 0 for an article it did not return there.",
            unit="topics", G=G,
            paper="Voorhees E., Alam T., Bedrick S., Demner-Fushman D., Hersh W.R., Lo K., Roberts K., Soboroff I. and Wang L.L. "
                  "(2020). TREC-COVID: Constructing a Pandemic Information Retrieval Test Collection. ACM SIGIR Forum 54(1) "
                  "(doi 10.1145/3451964.3451965). The runs fused here are the teams' own submissions to round 5.",
            reproduced=rep,
            notes=[f"A run's score for an article it did not place in its top {DEPTH} is 0, the bottom of its list. This is the "
                   "convention of CombSUM and CombMNZ, the fusion methods this literature compares against, and both are run "
                   "below on the same test topics.",
                   "The 126 runs are not 126 independent ideas: a team could submit up to eight, and a team's runs usually differ "
                   "only in one setting, so many pairs should be close in cognitive diversity.",
                   "Round 5 is residual: the articles judged in rounds 1 to 4 were removed from the collection, so a run's list "
                   "holds only articles that had not been judged before. NDCG@10 here uses round 5's own judgements and counts an "
                   "unjudged article as not relevant, as the round's own evaluation does.",
                   "The best single system here is not a retrieval system: the UPrrf runs are themselves reciprocal rank fusions "
                   "of about a hundred runs, built by their team for the competition. So 'the best single system' already fuses "
                   "more systems than CFA selects from, which is the hardest benchmark in the catalogue: the comparison is "
                   "fusion against fusion, not fusion against one retrieval function.",
                   "Rounds 1 to 4 are archived the same way and can be added later; round 5 is the largest and the one the "
                   "overview paper reports on.",
                   f"NDCG@10 here is computed inside each topic's candidate list (the union of the runs' top {DEPTH}) and the "
                   "ideal ranking is taken from that same list, so these numbers sit above the round's official NDCG@10, which "
                   "takes the ideal from every judged article. Every system and every combination is scored the same way, so the "
                   "comparisons in this report are sound; the absolute values are not the competition's own."])

# -------------------------------------------- the retrieval literature's own fusion methods, on the same test topics
z = np.load(HERE / "arrays.npz")
res = json.loads((HERE / "results.json").read_text())
test_ids = np.asarray(G.ids)[z["test"]]                          # arrays.npz keeps the test groups' places in G.ids
mask = np.isin(g, test_ids)
if mask.any():
    Gt = Groups(X.to_numpy(float)[mask], y[mask], g[mask], "q_ndcg10")
    A = X.to_numpy(float)[mask][Gt.order]
    combsum = A.mean(1)
    rrf = np.zeros(len(A))                                        # reciprocal rank fusion: 1/(60 + rank) inside each topic
    start = 0
    for n in Gt.n:
        blk = A[start:start + n]
        order = np.argsort(-blk, axis=0)
        pos = np.empty_like(order)
        for j in range(blk.shape[1]):
            pos[order[:, j], j] = np.arange(n)
        rrf[start:start + n] = (1.0 / (60 + pos + 1) * (blk > 0)).sum(1)
        start += n
    best_run = top[0]
    series = {"best_single": X[best_run].to_numpy(float)[mask][Gt.order], "CombSUM": combsum, "reciprocal rank fusion": rrf}
    vals = {k: float(Gt.value(v).mean()) for k, v in series.items()}
    cfa_choice = res["picks"]["cfa"]
    vals["CFA's choice"] = cfa_choice["test"]
    L = ["", "## Against the fusion methods of the retrieval literature", "",
         f"On the {len(Gt.ids)} test topics, every method over the same {len(names)} runs. CombSUM is the mean of the runs' "
         "scores and reciprocal rank fusion the sum of 1/(60 + rank) over the runs that returned the article; neither chooses "
         "anything on the training topics, while CFA chooses its combination there.", "",
         "| Method | NDCG@10 |", "|---|---|"]
    for k in ("best_single", "CombSUM", "reciprocal rank fusion", "CFA's choice"):
        label = f"best single run ({best_run})" if k == "best_single" else (
            f"CFA's choice ({cfa_choice['type']} of {'+'.join(cfa_choice['group'])})" if k == "CFA's choice" else k)
        L.append(f"| {label} | {vals[k]:.4f} |")
    v_cfa, v_best, v_sum, v_rrf = vals["CFA's choice"], vals["best_single"], vals["CombSUM"], vals["reciprocal rank fusion"]
    L += ["", f"Taking all {len(names)} runs and averaging them, as CombSUM and reciprocal rank fusion do, is worse than the best "
              f"run by {v_best - v_sum:.4f} and {v_best - v_rrf:.4f}; "
              f"CFA, which picks {len(cfa_choice['group'])} runs out of the {len(names)} on the training topics, closes most of "
              f"that gap ({v_cfa - v_sum:+.4f} against CombSUM) but still does not reach the best run. "
              "The reason is in the names: the UPrrf runs are reciprocal rank fusions of about a hundred runs each, built by one "
              "team on the whole pool, so the benchmark CFA is measured against here is itself a fusion of more systems than CFA "
              "selects from."]
    (HERE / "fusion_baselines.json").write_text(json.dumps(vals, indent=1))
    print("\n".join(L))
    with open(HERE / "RESULTS.md", "a") as f:
        f.write("\n".join(L) + "\n")

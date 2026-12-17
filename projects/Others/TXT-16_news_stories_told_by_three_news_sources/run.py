"""TXT-16: the topic of a news story (business, entertainment, health, politics, sport, technology) from the words of the
story as three different newsrooms wrote it (3-Sources: the BBC, Reuters and The Guardian, February to April 2009).

The views differ in wording, not in sensor or feature type: the same event, written up by three newsrooms. In run order:
  1. download the data set (Greene & Cunningham 2009) and read the three term-document matrices
  2. keep the 169 stories all three sources reported, and the single ("disjoint") topic label of each
  3. each view's inputs: the source's own terms, as TF-IDF (log term frequency x inverse document frequency, L2 normalised)
  4. two designs on the same splits (cfa/views.py): the five models on all three sources' words pooled, and one model per
     source fused by CFA
  5. 169 stories is small data, so the main split (seed 0) and ten more are run, and the corrected resampled t-test is given
Run: .venv/bin/python -I projects/Others/TXT-16_news_stories_told_by_three_news_sources_3/run.py"""
import warnings
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import mmread

from cfa import fetch
from cfa.data import unzip
from cfa.views import two_designs

warnings.filterwarnings("ignore")
HERE = Path(__file__).resolve().parent
VIEWS = {"bbc": "BBC", "reuters": "Reuters", "guardian": "The Guardian"}


def tfidf(M):
    """log(1 + term frequency) x inverse document frequency, each row scaled to length 1."""
    T = np.log1p(M)
    idf = np.log(len(T) / np.maximum((M > 0).sum(0), 1))
    T = T * idf
    return T / np.maximum(np.linalg.norm(T, axis=1, keepdims=True), 1e-12)


d = unzip(fetch("http://mlg.ucd.ie/files/datasets/3sources.zip", "TXT-16")) / "3sources"
raw, docs = {}, {}
for v in VIEWS:
    raw[v] = np.asarray(mmread(d / f"3sources_{v}.mtx").todense()).T                 # stories x terms
    docs[v] = [l.strip() for l in (d / f"3sources_{v}.docs").read_text().split()]
labels = {}
for line in (d / "3sources.disjoint.clist").read_text().strip().splitlines():
    name, ids = line.split(":", 1)
    labels |= {i.strip(): name.strip() for i in ids.split(",")}
both = sorted(set.intersection(*(set(x) for x in docs.values())) & set(labels))
classes = sorted({labels[i] for i in both})
y = np.array([classes.index(labels[i]) for i in both])
Xv = {VIEWS[v]: pd.DataFrame(tfidf(raw[v][[docs[v].index(i) for i in both]]),
                             columns=[f"{v}_{j}" for j in range(raw[v].shape[1])]) for v in VIEWS}
print(f"{len(both)} stories in all three sources; classes {dict(zip(classes, np.bincount(y)))}; "
      f"inputs per view {{{', '.join(f'{v}: {x.shape[1]}' for v, x in Xv.items())}}}")

two_designs("TXT-16", "Topic of a news story from three newsrooms' words (3-Sources)", Xv, y, "multiclass", "accuracy", HERE,
            class_names=classes, extra=("macro_f1",),
            paper="Greene D. and Cunningham P. (2009). A Matrix Factorization Approach for Integrating Multiple Data Views. "
                  "Lecture Notes in Computer Science 5781, 423-438 (the data set's paper)",
            notes=["The paper clusters these stories (it reports normalised mutual information against the labels), so there is no "
                   "published classification accuracy to compare with; the comparison here is between the two designs and the best "
                   "single source.",
                   "Only the 169 stories every source reported are used. The data set's own point is that coverage differs: 194 "
                   "stories appeared in two sources and 53 in one, and those cannot be scored by all three systems.",
                   "The terms were stemmed, stop-word filtered and frequency filtered by the data set's authors; the only step here "
                   "is TF-IDF inside each view.",
                   "The test part is 34 stories, so accuracy moves in steps of 0.029 and every design here lands on the same value: "
                   "the result is a tie at a ceiling, not evidence either way. The eleven splits are the number to read."])

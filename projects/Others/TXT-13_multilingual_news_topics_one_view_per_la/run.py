"""TXT-13: the topic of a news story, with one view per language. 18,758 Reuters stories written in English, each also
machine-translated into French, German, Italian and Spanish and indexed in that language (Amini, Usunier & Goutte's
collection). Every story therefore has five descriptions of the same content, and the question is which of six topics it
is about.
Two designs on the same split (cfa/views.py), run twice: with the usual training part, and with only 500 labelled stories.
The paper's finding is that the translated views help when labels are scarce and stop helping once there are a few hundred
labelled stories, so the project is run in both regimes to see whether CFA behaves the same way.
Measure: accuracy; macro F1 also reported (the topics are unevenly represented).
Run: .venv/bin/python -I projects/Others/TXT-13_multilingual_news_topics_one_view_per_la/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.sparse import csr_matrix
from sklearn.decomposition import TruncatedSVD
from sklearn.model_selection import train_test_split

from cfa import fetch, untar, unzip
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
LANG = {"EN": "English, as written", "FR": "French translation", "GR": "German translation",
        "IT": "Italian translation", "SP": "Spanish translation"}
z = unzip(fetch("https://archive.ics.uci.edu/static/public/259/reuters+rcv1+rcv2+multilingual+multiview+text+"
                "categorization+test+collection.zip", "TXT-13"))
d = untar(z / "rcv1rcv2aminigoutte.tar.bz2") / "rcv1rcv2aminigoutte"


def read(path):
    """One indexed document per line: the topic, then feature:value pairs (SVM-light style)."""
    rows, cols, vals, lab, r = [], [], [], [], 0
    for ln in path.read_text().splitlines():
        t = ln.split()
        if not t:
            continue
        lab.append(t[0])
        for f in t[1:]:
            i, v = f.split(":")
            rows.append(r), cols.append(int(i)), vals.append(float(v))
        r += 1
    return csr_matrix((vals, (rows, cols)), shape=(r, max(cols) + 1)), np.array(lab)


S, labels = {}, None
for v in LANG:
    S[v], lab = read(d / v / f"Index_EN-{v}")               # the English stories, indexed in each language
    labels = lab if labels is None else labels
    assert (lab == labels).all()
topics = sorted(set(labels))
y = np.array([topics.index(t) for t in labels])


def latent(tr, k):
    """Each language's own latent space, fitted on the training stories only."""
    out = {}
    for v, X in S.items():
        svd = TruncatedSVD(n_components=k, random_state=0).fit(X[tr])
        out[v] = pd.DataFrame(svd.transform(X)).add_prefix("z")
    return out


paper = ("Amini M.R., Usunier N., Goutte C. (2009). Learning from multiple partially observed views - an application to "
         "multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36")
notes = [f"{len(y):,} stories written in English, each indexed in five languages after machine translation; the topics "
         f"are {', '.join(f'{t} ({(labels == t).sum():,})' for t in topics)}.",
         "Each language's own vocabulary is reduced to a latent space fitted on the training stories only, so the test "
         "stories shape neither the vocabulary nor the space.",
         "The paper's own numbers are not a benchmark for this project: it classifies one topic against the rest, with "
         "ten labelled stories per view, and reports accuracies from 0.559 (one language) to 0.860 (majority voting "
         "over the five). Its finding is about when the views help: 'when there are enough labeled examples (around "
         "500 for these 3 classes), the artificial views do not provide any additional useful information over the "
         "original-language examples'. That is why this project is run twice.",
         "The translated views are not independent information in the usual sense: they are the same story seen through "
         "a translation system. What differs between them is the indexing and the vocabulary of each language."]

tr, te = train_test_split(np.arange(len(y)), test_size=0.2, random_state=0, stratify=y)
two_designs("TXT-13", "Reuters news topic in five languages, plenty of labels", latent(np.sort(tr), 300), y,
            "multiclass", "accuracy", HERE / "all_labels", extra=("macro_f1",), class_names=topics,
            test_index=np.sort(te), labels=LANG, paper=paper, published={},
            split_label=f"A stratified split: {len(tr):,} stories choose, {len(te):,} test",
            notes=[*notes, "This run has the usual training part, the regime in which the paper reports that the "
                           "translated views add nothing."])

few, rest = train_test_split(np.arange(len(y)), train_size=500, random_state=0, stratify=y)
two_designs("TXT-13", "Reuters news topic in five languages, 500 labels", latent(np.sort(few), 100), y,
            "multiclass", "accuracy", HERE / "few_labels", extra=("macro_f1",), class_names=topics,
            test_index=np.sort(rest), labels=LANG, paper=paper, published={},
            split_label=f"A stratified split with few labels: 500 stories choose, {len(rest):,} test",
            notes=[*notes, "This run keeps only 500 labelled stories, the number at which the paper says the views "
                           "stop helping, so it sits at the crossover the paper describes."])

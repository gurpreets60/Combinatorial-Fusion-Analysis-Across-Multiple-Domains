"""TXT-09: newsgroup topic (20 Newsgroups). 18,846 Usenet posts from 20 groups, split by date as the collection intends
(11,314 posts from before the cut-off to choose, 7,532 after it to test); headers, signatures and quoted replies are removed,
so only the writer's own words are left.
Two designs on the same split (cfa/views.py): the five models on every representation pooled, and one model per
representation (words, character n-grams, surface statistics) fused by CFA.
Measure: accuracy; macro F1 also reported.
Run: .venv/bin/python -I projects/Others/TXT-09_newsgroup_topic_20_newsgroups/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.datasets import fetch_20newsgroups
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
DROP = ("headers", "footers", "quotes")
tr = fetch_20newsgroups(subset="train", remove=DROP, random_state=0)
te = fetch_20newsgroups(subset="test", remove=DROP, random_state=0)
text = list(tr.data) + list(te.data)
y = np.r_[tr.target, te.target]
classes = list(tr.target_names)
n_tr = len(tr.data)
test = np.arange(n_tr, len(text))


def lsa(vec, k=300):
    """TF-IDF then 300 latent dimensions, both fitted on the training posts only."""
    A = vec.fit_transform(text[:n_tr])
    svd = TruncatedSVD(n_components=k, random_state=0).fit(A)
    Z = np.vstack([svd.transform(A), svd.transform(vec.transform(text[n_tr:]))])
    return pd.DataFrame(Z).add_prefix("z")


def surface(docs):
    """What a post looks like, with no vocabulary at all."""
    out = []
    for s in docs:
        w = s.split()
        lens = [len(x) for x in w] or [0]
        out.append([len(s), len(w), float(np.mean(lens)), float(np.max(lens)),
                    sum(c.isupper() for c in s) / max(1, len(s)), sum(c.isdigit() for c in s) / max(1, len(s)),
                    s.count("?") , s.count("!"), s.count(":"), s.count("@"), s.count("$"), s.count("\n"),
                    len(set(w)) / max(1, len(w))])
    return pd.DataFrame(out, columns=["chars", "words", "mean_word_len", "max_word_len", "upper_share", "digit_share",
                                      "question_marks", "exclamations", "colons", "at_signs", "dollars", "lines",
                                      "distinct_word_share"])


Xv = {"words": lsa(TfidfVectorizer(sublinear_tf=True, min_df=2, stop_words="english", max_features=60000)),
      "chars": lsa(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=3, max_features=60000)),
      "surface": surface(text)}

two_designs(
    "TXT-09", "Newsgroup topic (20 Newsgroups)", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The collection's own split by date: 11,314 earlier posts choose, 7,532 later posts test",
    labels={"words": "word TF-IDF (60,000 words, English stop words removed) cut to 300 latent dimensions",
            "chars": "character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches spelling and morphology",
            "surface": "13 surface statistics of the post (length, word lengths, share of capitals and digits, punctuation, "
                       "lines, share of distinct words) with no vocabulary at all"},
    paper="Lang K. (1995). NewsWeeder: learning to filter netnews. Machine Learning Proceedings 1995, 331-339",
    published={},
    notes=["Lang's paper introduced this collection but measures a different task (filtering one reader's interesting "
           "articles, reported as precision in the top 10%), not 20-way topic accuracy, so there is no number of his to "
           "beat: ours is the first predictive number here.",
           "Headers, signatures and quoted replies are removed. With them, the group name and the sender's address make "
           "the task nearly trivial and published accuracies are much higher; the harder version is used here, as "
           "scikit-learn's own documentation recommends.",
           "Both TF-IDF vocabularies and both latent spaces are fitted on the 11,314 training posts only and applied "
           "unchanged to the test posts, so nothing about the test part shapes the representation. This is why a project "
           "on text needs an official split: with random splits repeated eleven times the representation would have to be "
           "built once over all the posts, and the test posts would have helped to choose the vocabulary.",
           "A post with nothing left after the removal (a few hundred are only a quoted reply) becomes an all-zero row; "
           "they are kept, since dropping them would change the official test set."])

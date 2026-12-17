"""TXT-03: news topic (AG News). 127,600 news titles and descriptions from more than 2,000 sources, in the four largest
categories: world, sports, business, science and technology. The collection's own split is kept (120,000 to choose,
7,600 to test, 1,900 of each class).
Two designs on the same split (cfa/views.py): the five models on every representation pooled, and one model per
representation (words, word pairs and triples, character n-grams, surface statistics) fused by CFA.
Measure: accuracy; the paper reports test error, which is one minus it. Macro F1 also reported.
Run: .venv/bin/python -I projects/Others/TXT-03_news_topic_ag_news/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
HF = "https://huggingface.co/datasets/fancyzhx/ag_news/resolve/main/data/"
parts = {s: pd.read_parquet(fetch(f"{HF}{s}-00000-of-00001.parquet", "TXT-03", f"{s}.parquet")) for s in ("train", "test")}
df = pd.concat([parts["train"], parts["test"]], ignore_index=True)
text, y = list(df["text"]), df["label"].to_numpy()
classes = ["world", "sports", "business", "science and technology"]
n_tr = len(parts["train"])
test = np.arange(n_tr, len(df))


def lsa(vec, k=300):
    """TF-IDF then latent dimensions, both fitted on the 120,000 choosing articles only."""
    A = vec.fit_transform(text[:n_tr])
    svd = TruncatedSVD(n_components=k, random_state=0).fit(A)
    return pd.DataFrame(np.vstack([svd.transform(A), svd.transform(vec.transform(text[n_tr:]))])).add_prefix("z")


def surface(docs):
    out = []
    for s in docs:
        w = s.split()
        lens = [len(x) for x in w] or [0]
        out.append([len(s), len(w), float(np.mean(lens)), float(np.max(lens)), len(set(w)) / max(1, len(w)),
                    sum(c.isupper() for c in s) / max(1, len(s)), sum(c.isdigit() for c in s) / max(1, len(s)),
                    sum(x[:1].isupper() for x in w) / max(1, len(w)), s.count("("), s.count("$"), s.count("%"),
                    s.count("#39;") + s.count("'")])
    return pd.DataFrame(out, columns=["chars", "words", "mean_word_len", "max_word_len", "distinct_word_share",
                                      "upper_share", "digit_share", "capitalised_word_share", "brackets", "dollars",
                                      "percents", "apostrophes"])


Xv = {"words": lsa(TfidfVectorizer(sublinear_tf=True, min_df=3, stop_words="english", max_features=80000)),
      "ngrams": lsa(TfidfVectorizer(sublinear_tf=True, min_df=5, ngram_range=(2, 3), max_features=200000)),
      "chars": lsa(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=5, max_features=200000)),
      "surface": surface(text)}

two_designs(
    "TXT-03", "News topic (AG News)", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The collection's own split: 120,000 articles choose, 7,600 test (1,900 of each class)",
    labels={"words": "word TF-IDF (English stop words removed) cut to 300 latent dimensions",
            "ngrams": "word pairs and triples (TF-IDF) cut to 300 latent dimensions -- the paper's best model is of this kind",
            "chars": "character 3- to 5-gram TF-IDF cut to 300 latent dimensions",
            "surface": "twelve surface statistics of the article (lengths, capitals, digits, brackets, currency and "
                       "percent signs) with no vocabulary at all"},
    paper="Zhang X., Zhao J., LeCun Y. (2015). Character-level convolutional networks for text classification. NIPS 2015, "
          "649-657 (arXiv:1509.01626), Table 4",
    published={"Zhang et al. 2015, word n-grams with TF-IDF (their best model on AG News), accuracy": 1 - 0.0764,
               "Zhang et al. 2015, word n-grams without TF-IDF": 1 - 0.0796,
               "Zhang et al. 2015, their best character network (large, lookup table)": 1 - 0.0855,
               "Zhang et al. 2015, large word2vec convolutional network": 1 - 0.0992,
               "Zhang et al. 2015, bag of words with TF-IDF": 1 - 0.1036,
               "Zhang et al. 2015, LSTM": 1 - 0.1394,
               "Zhang et al. 2015, large character convolutional network (the paper's own method)": 1 - 0.1282},
    notes=["The paper's own character networks are beaten on AG News by a plain bag of word n-grams with TF-IDF (7.64% "
           "error against 8.55% for their best network and 12.82% for the large character network): on 120,000 short "
           "news items the classical representation wins, which is why the n-gram view is one of the four here.",
           "The paper reports test error; it is turned into accuracy above by subtracting from one, so that every number "
           "in this report reads the same way.",
           "All three vocabularies and all three latent spaces are fitted on the 120,000 choosing articles only and "
           "applied unchanged to the 7,600 test articles.",
           "Each item is the title and description joined, as in the paper; the HTML escapes the collection carries "
           "(&#39; and \\\\ for a line break) are left as they are, and the apostrophe count in the surface view picks "
           "some of them up."])

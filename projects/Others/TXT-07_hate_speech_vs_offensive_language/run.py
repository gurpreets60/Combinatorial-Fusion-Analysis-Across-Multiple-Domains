"""TXT-07: hate speech vs offensive language. 24,783 tweets collected with a crowd-sourced hate-speech lexicon and labelled
by three or more crowd workers each: hate speech (1,430), offensive language only (19,190), or neither (4,163). The point of
the paper is that the two offensive categories are easy to confuse, and that lexicon methods call everything hate speech.
Two designs on the same split (cfa/views.py): the five models on every representation pooled, and one model per
representation (words, character n-grams, surface statistics) fused by CFA.
Measure: weighted F1, as the paper's overall F1; macro F1 and accuracy also reported.
Run: .venv/bin/python -I projects/Others/TXT-07_hate_speech_vs_offensive_language/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
f = fetch("https://raw.githubusercontent.com/t-davidson/hate-speech-and-offensive-language/master/data/labeled_data.csv",
          "TXT-07")
df = pd.read_csv(f, index_col=0)
text, y = list(df["tweet"]), df["class"].to_numpy()
classes = ["hate speech", "offensive language", "neither"]

# the split is made here, not inside run_project, so that the vocabulary can be fitted on the training tweets only
tr, test = train_test_split(np.arange(len(df)), test_size=0.2, random_state=0, stratify=y)
tr, test = np.sort(tr), np.sort(test)
order = np.r_[tr, test]                                            # training tweets first, so the rows below line up
text, y = [text[i] for i in order], y[order]
n_tr = len(tr)
test = np.arange(n_tr, len(y))


def lsa(vec, k=300):
    A = vec.fit_transform(text[:n_tr])
    svd = TruncatedSVD(n_components=min(k, A.shape[1] - 1), random_state=0).fit(A)
    return pd.DataFrame(np.vstack([svd.transform(A), svd.transform(vec.transform(text[n_tr:]))])).add_prefix("z")


def surface(docs):
    out = []
    for s in docs:
        w = s.split()
        lens = [len(x) for x in w] or [0]
        out.append([len(s), len(w), float(np.mean(lens)), float(np.max(lens)), len(set(w)) / max(1, len(w)),
                    sum(c.isupper() for c in s) / max(1, len(s)), s.count("!"), s.count("?"), s.count("#"),
                    s.count("@"), s.count("http"), sum(c == '"' for c in s)])
    return pd.DataFrame(out, columns=["chars", "words", "mean_word_len", "max_word_len", "distinct_word_share",
                                      "upper_share", "exclamations", "question_marks", "hashtags", "mentions",
                                      "links", "quote_marks"])


Xv = {"words": lsa(TfidfVectorizer(sublinear_tf=True, min_df=2, max_features=40000)),
      "chars": lsa(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=3, max_features=60000)),
      "surface": surface(text)}

two_designs(
    "TXT-07", "Hate speech vs offensive language", Xv, y, "multiclass", "weighted_f1", HERE,
    extra=("macro_f1", "accuracy"), class_names=classes, test_index=test,
    split_label="One stratified 80/20 split fixed before the representations are built (19,826 tweets choose, 4,957 test), "
                "so the vocabulary never sees a test tweet",
    labels={"words": "word TF-IDF cut to 300 latent dimensions",
            "chars": "character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches the spellings used to "
                     "get slurs past filters",
            "surface": "twelve surface statistics of the tweet (lengths, share of capitals, punctuation, hashtags, "
                       "mentions, links) with no vocabulary at all"},
    paper="Davidson T., Warmsley D., Macy M., Weber I. (2017). Automated hate speech detection and the problem of "
          "offensive language. ICWSM 2017, 512-515 (arXiv:1703.04009)",
    published={"Davidson et al. 2017, their logistic regression on TF-IDF, part-of-speech n-grams, readability and "
               "sentiment features, overall precision": 0.91,
               "... overall recall": 0.90, "... overall F1": 0.90,
               "... precision for the hate class alone": 0.44, "... recall for the hate class alone": 0.61},
    notes=["The paper's numbers come from 5-fold cross-validation over all 24,802 of their labelled tweets (the public "
           "file has 24,783); ours come from one 80/20 split, so they are close but not the same set-up. Their overall "
           "F1 is the share-weighted F1 used here as the measure.",
           "Almost 40% of hate-speech tweets were misclassified by the paper's best model: its precision and recall for "
           "that class alone were 0.44 and 0.61 while the overall F1 was 0.90, because the offensive class is 77% of the "
           "data. Macro F1, which counts the three classes equally, is reported beside the weighted one for that reason.",
           "The split is drawn here rather than inside the project, so that both TF-IDF vocabularies and both latent "
           "spaces could be fitted on the 19,826 training tweets alone. A random split repeated eleven times would have "
           "required one representation built over all the tweets, which would have let the test tweets help choose the "
           "vocabulary.",
           "The tweets are quoted verbatim in the data, slurs included; nothing is censored or filtered here, since the "
           "character n-grams are precisely what carries the signal the paper is about."])

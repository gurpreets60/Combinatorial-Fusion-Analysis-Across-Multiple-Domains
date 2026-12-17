"""TXT-08: emotion in tweets (CARER). 20,000 English tweets labelled with one of six emotions (sadness, joy, love, anger,
fear, surprise) from the hashtags their writers used; the collection's own split is kept (16,000 + 2,000 to choose,
2,000 to test).
Two designs on the same split (cfa/views.py): the five models on every representation pooled, and one model per
representation (words, character n-grams, surface statistics) fused by CFA.
Measure: accuracy; macro F1 also reported.
Run: .venv/bin/python -I projects/Others/TXT-08_emotion_in_tweets_carer/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
HF = "https://huggingface.co/datasets/dair-ai/emotion/resolve/main/split/"
parts = {s: pd.read_parquet(fetch(f"{HF}{s}-00000-of-00001.parquet", "TXT-08", f"{s}.parquet"))
         for s in ("train", "validation", "test")}
df = pd.concat([parts["train"], parts["validation"], parts["test"]], ignore_index=True)
text, y = list(df["text"]), df["label"].to_numpy()
classes = ["sadness", "joy", "love", "anger", "fear", "surprise"]
n_tr = len(parts["train"]) + len(parts["validation"])
test = np.arange(n_tr, len(df))


def lsa(vec, k=300):
    """TF-IDF then latent dimensions, both fitted on the choosing tweets only."""
    A = vec.fit_transform(text[:n_tr])
    svd = TruncatedSVD(n_components=min(k, A.shape[1] - 1), random_state=0).fit(A)
    return pd.DataFrame(np.vstack([svd.transform(A), svd.transform(vec.transform(text[n_tr:]))])).add_prefix("z")


def surface(docs):
    out = []
    for s in docs:
        w = s.split()
        lens = [len(x) for x in w] or [0]
        out.append([len(s), len(w), float(np.mean(lens)), float(np.max(lens)), len(set(w)) / max(1, len(w)),
                    sum(c.isupper() for c in s) / max(1, len(s)), s.count("!"), s.count("?"),
                    sum(s.count(x) for x in ("i ", "i'm", "im ")), sum(s.count(x) for x in (" not", "n't", " no "))])
    return pd.DataFrame(out, columns=["chars", "words", "mean_word_len", "max_word_len", "distinct_word_share",
                                      "upper_share", "exclamations", "question_marks", "first_person", "negations"])


Xv = {"words": lsa(TfidfVectorizer(sublinear_tf=True, min_df=2, max_features=40000)),
      "chars": lsa(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=3, max_features=60000)),
      "surface": surface(text)}

two_designs(
    "TXT-08", "Emotion in tweets (CARER)", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The collection's own split: its 16,000 training and 2,000 validation tweets choose, its 2,000 test tweets test",
    labels={"words": "word TF-IDF cut to 300 latent dimensions",
            "chars": "character 3- to 5-gram TF-IDF cut to 300 latent dimensions",
            "surface": "ten surface statistics of the tweet (lengths, share of capitals, punctuation, first-person words, "
                       "negations) with no vocabulary at all"},
    paper="Saravia E., Liu H.-C.T., Huang Y.-H., Wu J., Chen Y.-S. (2018). CARER: contextualized affect representations "
          "for emotion recognition. EMNLP 2018, 3687-3697",
    published={"Saravia et al. 2018, CARER (their enriched patterns), accuracy -- on their own data, not this split": 0.81,
               "... their best comparison model (a word-vector CNN), same data": 0.69,
               "... DeepMoji and a character CNN, same data": 0.63},
    notes=["The paper's numbers are quoted for context only and are not a benchmark our test part can be set against: "
           "its Table 5 uses Ekman's six emotions (sadness, disgust, anger, joy, surprise, fear) over a collection of "
           "more than two million tweets, while this public set is 20,000 tweets with love in place of disgust. The "
           "comparison is between its models, not with ours.",
           "The labels come from the hashtags the writers chose, so they record how a person labelled their own tweet, "
           "not an outside judgement of it; the hashtag itself is not in the text.",
           "Both TF-IDF vocabularies and both latent spaces are fitted on the 18,000 choosing tweets only and applied "
           "unchanged to the 2,000 test tweets.",
           "Class sizes in the whole collection: joy 6,761, sadness 5,797, anger 2,709, fear 2,373, love 1,641, "
           "surprise 719. Surprise is the class every model finds hardest."])

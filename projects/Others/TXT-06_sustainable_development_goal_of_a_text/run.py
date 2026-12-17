"""TXT-06: Sustainable Development Goal of a text. Paragraphs from UN and policy documents, each shown to volunteers who
said whether it is about a given SDG; keep the paragraphs their votes accepted and predict which of the 16 goals it is about.
Two designs on the same split (cfa/views.py): the five models on every representation pooled, and one model per
representation (words, word pairs and triples, character n-grams, surface statistics) fused by CFA.
Measure: accuracy; macro F1 also reported (the goals are very unevenly represented).
Run: .venv/bin/python -I projects/Others/TXT-06_sustainable_development_goal_of_a_text/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split

from cfa import fetch
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
f = fetch("https://zenodo.org/records/5550238/files/osdg-community-dataset-v21-09-30.csv", "TXT-06")
df = pd.read_csv(f, sep="\t")
n_all = len(df)
keep = (df["agreement"] > 0.5) & (df["labels_positive"] - df["labels_negative"] > 0)   # the collection's own rule
df = df[keep].reset_index(drop=True)
goals = sorted(df["sdg"].unique())
classes = [f"SDG {g}" for g in goals]
y = df["sdg"].map({g: i for i, g in enumerate(goals)}).to_numpy()
text = list(df["text"])

# the split is fixed here, before any vocabulary is built, so that no test paragraph shapes the representation
tr, te = train_test_split(np.arange(len(df)), test_size=0.2, random_state=0, stratify=y)
order = np.r_[np.sort(tr), np.sort(te)]
text, y = [text[i] for i in order], y[order]
n_tr = len(tr)
test = np.arange(n_tr, len(y))


def lsa(vec, k=300):
    A = vec.fit_transform(text[:n_tr])
    svd = TruncatedSVD(n_components=k, random_state=0).fit(A)
    return pd.DataFrame(np.vstack([svd.transform(A), svd.transform(vec.transform(text[n_tr:]))])).add_prefix("z")


def surface(docs):
    out = []
    for s in docs:
        w = s.split()
        lens = [len(x) for x in w] or [0]
        out.append([len(s), len(w), float(np.mean(lens)), float(np.max(lens)), len(set(w)) / max(1, len(w)),
                    sum(c.isdigit() for c in s) / max(1, len(s)), sum(c.isupper() for c in s) / max(1, len(s)),
                    s.count("%"), s.count("("), s.count(","), s.count(";"), sum(x[:1].isupper() for x in w) / max(1, len(w))])
    return pd.DataFrame(out, columns=["chars", "words", "mean_word_len", "max_word_len", "distinct_word_share",
                                      "digit_share", "upper_share", "percents", "brackets", "commas", "semicolons",
                                      "capitalised_word_share"])


Xv = {"words": lsa(TfidfVectorizer(sublinear_tf=True, min_df=3, stop_words="english", max_features=80000)),
      "ngrams": lsa(TfidfVectorizer(sublinear_tf=True, min_df=5, ngram_range=(2, 3), max_features=200000)),
      "chars": lsa(TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True, min_df=5, max_features=200000)),
      "surface": surface(text)}

two_designs(
    "TXT-06", "Sustainable Development Goal of a text", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="One stratified 80/20 split fixed before the representations are built, so no vocabulary sees a test paragraph",
    labels={"words": "word TF-IDF (English stop words removed) cut to 300 latent dimensions",
            "ngrams": "word pairs and triples (TF-IDF) cut to 300 latent dimensions",
            "chars": "character 3- to 5-gram TF-IDF cut to 300 latent dimensions",
            "surface": "twelve surface statistics of the paragraph (lengths, digits, capitals, punctuation) with no "
                       "vocabulary at all"},
    paper="OSDG, UNDP IICPSD SDG AI Lab, PPMI (2021). OSDG Community Dataset (OSDG-CD), Zenodo, 10.5281/zenodo.5550238. "
          "The lab's own CFA work on this problem: Hsu D.F., LaFleur M.T., Orazbek I. (2022). Improving SDG "
          "classification precision using combinatorial fusion. Sensors 22, 1067; Xu J., LaFleur M.L., Schweikert C., "
          "Hsu D.F. (2025). Enhancing SDG-text classification with combinatorial fusion analysis and generative AI. "
          "IEEE PICom 2025",
    published={},
    notes=["The lab's own CFA papers are on this problem but not on this measure, so no number of theirs is quoted as a "
           "benchmark. The 2022 Sensors paper reports precision at k (k = 1, 3, 5, 8) for ranking documents under each "
           "goal, not accuracy over the goals; the 2025 PICom paper's abstract states 96.73%, but it is behind a "
           "paywall, so which goals, which split and which models that refers to could not be checked. Both are recorded "
           "here so the comparison can be made when the set-up is known.",
           f"Of the {n_all:,} rows in the file, {len(df):,} are kept by the collection's own acceptance rule (agreement "
           f"above 0.5 and more positive than negative votes). Each kept paragraph is counted as being about the goal it "
           f"was shown with.",
           "The goals are very unevenly represented, so macro F1, which counts every goal the same, is reported beside "
           "accuracy. SDG 17 (partnerships) is not in the collection, which is why there are 16 classes and not 17.",
           "All three vocabularies and all three latent spaces are fitted on the training paragraphs only."])

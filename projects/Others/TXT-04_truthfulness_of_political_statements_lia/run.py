"""TXT-04: truthfulness of political statements (LIAR). 12,836 short statements checked by PolitiFact and graded on six
levels from pants-on-fire to true, each with who said it, their job, state and party, the subject tags, the venue, and the
speaker's record of earlier gradings. The collection's own split is kept (10,269 + 1,284 to choose, 1,283 to test).
This is the paper's own question put as a fusion problem: it asks whether joining the text to the speaker's meta-data helps,
and reaches 0.274 with a hybrid network. Here five scoring systems each read one kind of information and CFA combines them.
Two designs on the same split (cfa/views.py): the five models on everything pooled, and one model per kind of information.
Measure: accuracy, as in the paper; macro F1 also reported.
Run: .venv/bin/python -I projects/Others/TXT-04_truthfulness_of_political_statements_lia/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.decomposition import TruncatedSVD
from sklearn.feature_extraction.text import TfidfVectorizer

from cfa import fetch, unzip
from cfa.views import two_designs

HERE = Path(__file__).resolve().parent
COLS = ["id", "label", "statement", "subjects", "speaker", "job", "state", "party",
        "n_barely_true", "n_false", "n_half_true", "n_mostly_true", "n_pants_fire", "context"]
d = unzip(fetch("https://sites.cs.ucsb.edu/~william/data/liar_dataset.zip", "TXT-04"))
parts = {s: pd.read_csv(d / f"{s}.tsv", sep="\t", header=None, names=COLS, quoting=3) for s in ("train", "valid", "test")}
df = pd.concat([parts["train"], parts["valid"], parts["test"]], ignore_index=True)
classes = ["pants-fire", "false", "barely-true", "half-true", "mostly-true", "true"]
y = df["label"].map({c: i for i, c in enumerate(classes)}).to_numpy()
n_tr = len(parts["train"]) + len(parts["valid"])
test = np.arange(n_tr, len(df))
text = list(df["statement"].fillna(""))

# the speaker's record, with this statement's own grading taken out of it: the file's counts include it
counts = ["n_barely_true", "n_false", "n_half_true", "n_mostly_true", "n_pants_fire"]
C = df[counts].fillna(0).to_numpy(float)
own = {"barely-true": 0, "false": 1, "half-true": 2, "mostly-true": 3, "pants-fire": 4}
for i, lab in enumerate(df["label"]):
    if lab in own:
        C[i, own[lab]] = max(0.0, C[i, own[lab]] - 1)
total = C.sum(1, keepdims=True)
history = pd.DataFrame(np.hstack([C, total, C / np.where(total > 0, total, 1)]),
                       columns=counts + ["n_graded_before"] + [f"share{c[1:]}" for c in counts])


def tags(col, least=20, sep=","):
    """One column per tag seen at least `least` times among the choosing rows."""
    split = df[col].fillna("").astype(str).str.lower().str.split(sep)
    seen = pd.Series([t.strip() for row in split[:n_tr] for t in row if t.strip()]).value_counts()
    keep = list(seen[seen >= least].index)
    return pd.DataFrame({f"{col}_{t}": split.map(lambda r, t=t: float(t in [x.strip() for x in r])) for t in keep})


A = TfidfVectorizer(sublinear_tf=True, min_df=2, stop_words="english", ngram_range=(1, 2),
                    max_features=80000).fit(text[:n_tr])
M = A.transform(text[:n_tr])
svd = TruncatedSVD(n_components=300, random_state=0).fit(M)
words = pd.DataFrame(np.vstack([svd.transform(M), svd.transform(A.transform(text[n_tr:]))])).add_prefix("z")

Xv = {"statement": words,
      "speaker": df[["speaker", "job", "state", "party"]].fillna("unknown").reset_index(drop=True),
      "history": history,
      "subjects": tags("subjects"),
      "venue": tags("context", least=20, sep="|")}

two_designs(
    "TXT-04", "Truthfulness of political statements (LIAR)", Xv, y, "multiclass", "accuracy", HERE, extra=("macro_f1",),
    class_names=classes, test_index=test,
    split_label="The collection's own split: 10,269 training and 1,284 validation statements choose, 1,283 test statements test",
    labels={"statement": "the words of the statement: TF-IDF of words and word pairs cut to 300 latent dimensions",
            "speaker": "who said it: speaker, job title, state and party as categories",
            "history": "the speaker's record: how many of their earlier statements fell in each grade, as counts and "
                       "shares, with this statement's own grade removed",
            "subjects": "the subject tags PolitiFact attached", "venue": "where it was said"},
    paper="Wang W.Y. (2017). \"Liar, liar pants on fire\": a new benchmark dataset for fake news detection. ACL 2017, "
          "422-426, Table 2",
    published={"Wang 2017, hybrid CNN on text and all meta-data (the paper's best), test accuracy": 0.274,
               "Wang 2017, CNN on the text alone (best text-only model)": 0.270,
               "Wang 2017, hybrid CNN on text and job title": 0.258,
               "Wang 2017, SVM on the text": 0.255,
               "Wang 2017, logistic regression on the text": 0.247,
               "Wang 2017, bi-directional LSTM on the text": 0.233,
               "Wang 2017, always answering the commonest grade": 0.208},
    notes=["Every published model on this collection sits between 0.21 and 0.28, so the task is close to the floor: six "
           "grades of a short sentence, with no evidence beyond who said it. The paper's gain from adding meta-data to "
           "the text is +0.004 (0.270 to 0.274), which is the margin a combination has to improve on.",
           "The credit-history counts in the file include the statement's own grading, which would hand the answer to "
           "any model that reads them. One is subtracted from the matching count here, so the history view holds only "
           "the speaker's earlier record. Note that the counts cover five of the six grades: PolitiFact's 'true' has no "
           "column, so a speaker's true statements are visible only as the gap between the total and the other grades.",
           "The statement's own TF-IDF vocabulary and latent space are fitted on the 11,553 choosing statements only.",
           "The views are the paper's own division of the evidence: text, speaker, record, subject and venue. The pooled "
           "design gives the five models all of it at once, which is the usual way to use meta-data."])

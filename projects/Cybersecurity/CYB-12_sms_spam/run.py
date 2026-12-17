"""CYB-12: SMS spam (SMS Spam Collection v.1). 5,574 English text messages (747 spam); inputs: which of the 2,000 most
frequent words of the training messages a message contains, plus its length, digits and share of capitals; predict spam.
The word list comes from the training part of the split only.
Measure: MCC, as in Almeida et al. (2011); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-12_sms_spam/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer

from cfa import fetch, run_project, unzip
from cfa.run import split

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip", "CYB-12"))
sms = pd.read_csv(d / "SMSSpamCollection", sep="\t", header=None, names=["label", "text"], quoting=3)
y = (sms["label"] == "spam").astype(int).to_numpy()
text = sms["text"].fillna("")
tr, te = split(y, "binary", seed=0)                # the split run_project makes (seed 0)
vec = CountVectorizer(binary=True, max_features=2000, min_df=2, token_pattern=r"(?u)\b\w+\b|[£$!]").fit(text.iloc[tr])
X = pd.DataFrame(vec.transform(text).toarray().astype(np.float32), columns=[f"w_{w}" for w in vec.get_feature_names_out()])
X["length"] = text.str.len()
X["digits"] = text.str.count(r"\d")
X["capitals"] = text.str.count(r"[A-Z]") / np.maximum(text.str.len(), 1)

run_project(
    "CYB-12", "SMS spam", X, y, "binary", "mcc", HERE, phase=2, extra=("accuracy",),
    paper="Almeida T.A., Gómez Hidalgo J.M., Yamakami A. (2011). Contributions to the study of SMS spam filtering: new "
          "collection and results. Proceedings of the 11th ACM Symposium on Document Engineering (DocEng 2011), 259-262",
    published={"Almeida et al. 2011: accuracy and MCC of several filters (an SVM best); no open copy of the numbers could be checked": "not checked"},
    notes=["Words are taken from the training messages only, so the test messages do not shape the inputs.",
           "403 messages are repeated; kept.",
           "5,574 rows and 747 spam: above both small-data limits, so one split."])

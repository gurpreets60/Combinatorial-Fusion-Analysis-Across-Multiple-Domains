"""CYB-08: phishing URLs (PhiUSIIL). 235,795 web addresses (100,945 phishing), 50 features of the address and of the page
(length, characters, similarity to known addresses, top-level domain, obfuscation, HTTPS, title match, page lines, links,
forms, scripts, ...); predict phishing.
Measure: accuracy; F1 for phishing and AUC also reported. Near the ceiling: this checks that CFA does no harm.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-08_phishing_urls_phiusiil/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/967/phiusiil+phishing+url+dataset.zip", "CYB-08"))
df = pd.read_csv(d / "PhiUSIIL_Phishing_URL_Dataset.csv")
y = (df.pop("label") == 0).astype(int).to_numpy()  # the file codes 1 = legitimate, 0 = phishing
X = df.drop(columns=["FILENAME", "URL", "Domain", "Title"])   # raw text; their measured features stay

run_project(
    "CYB-08", "Phishing URLs (PhiUSIIL)", X, y, "binary", "accuracy", HERE, phase=2, extra=("f1", "auc"),
    paper="Prasad A., Chandra S. (2024). PhiUSIIL: a diverse security profile empowered phishing URL detection framework "
          "based on similarity index and incremental learning. Computers & Security 136, 103545",
    published={"Prasad & Chandra 2024: accuracy of their incremental learners; no open copy of the numbers could be checked": "not checked"},
    notes=["The raw address, domain, page title and file name are left out; the features computed from them are kept "
           "(the top-level domain as a category, the 30 commonest).",
           "235,795 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

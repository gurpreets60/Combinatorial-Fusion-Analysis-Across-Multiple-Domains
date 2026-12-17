"""CYB-11: spam e-mail (Spambase, Hewlett-Packard). 4,601 e-mails (1,813 spam), 57 inputs: frequencies of 48 words and 6
characters, and the average, longest and total run of capital letters; predict spam.
Measure: accuracy, as in Xu et al. (2026), one of whose four benchmarks this is.
Phase 2: five very different models, selection by the knee of cognitive diversity only; Xu et al.'s protocol is also
replicated with our five models (10 random 70/15/15 splits).
Run: .venv/bin/python -I projects/Cybersecurity/CYB-11_spam_e_mail_spambase/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/94/spambase.zip", "CYB-11"))
df = pd.read_csv(d / "spambase.data", header=None)
y = df.pop(57).to_numpy()
names = [l.split(":")[0] for l in open(d / "spambase.names") if ":" in l and l.split(":")[0].startswith(("word_", "char_", "capital_"))]
df.columns = names if len(names) == 57 else [f"f{i + 1}" for i in range(57)]

run_project(
    "CYB-11", "Spam e-mail (Spambase)", df, y, "binary", "accuracy", HERE, phase=2, extra=("auc",), xu_repeats=10,
    paper="Xu et al. (2026). Diversity-aware ensemble of quantum-classical models via combinatorial fusion. arXiv:2610.13808 "
          "(the data: Hopkins M., Reeber E., Forman G., Suermondt J. (1999), Spambase, UCI)",
    published={"Xu et al. 2026: best single model (MLP), one stratified 70/15/15 split, accuracy": 0.9349,
               "... best CFA combination (MLP + a quantum circuit)": 0.9407},
    notes=["Xu et al.'s pool has 29 classical models and quantum circuits; ours has five classical models, so their protocol "
           "below is replicated with ours.",
           "4,601 rows: small, so 10 extra splits."])

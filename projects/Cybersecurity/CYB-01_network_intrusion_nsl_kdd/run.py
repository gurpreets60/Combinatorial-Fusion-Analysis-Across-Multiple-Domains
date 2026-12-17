"""CYB-01: network intrusion (NSL-KDD, the cleaned KDD Cup 1999 data). Connection records with 41 features (duration,
protocol, service, flag, bytes, error rates, host counts, ...); predict normal or attack. Official split: KDDTrain+
(125,973 records) for training, KDDTest+ (22,544) for testing; the test part holds attack types never seen in training.
Measure: accuracy, as in Tavallaee et al. (2009); AUC also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-01_network_intrusion_nsl_kdd/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project
from cfa.reproduce import fmt, official

HERE = Path(__file__).resolve().parent
cols = ["duration", "protocol_type", "service", "flag", "src_bytes", "dst_bytes", "land", "wrong_fragment", "urgent", "hot",
        "num_failed_logins", "logged_in", "num_compromised", "root_shell", "su_attempted", "num_root", "num_file_creations",
        "num_shells", "num_access_files", "num_outbound_cmds", "is_host_login", "is_guest_login", "count", "srv_count",
        "serror_rate", "srv_serror_rate", "rerror_rate", "srv_rerror_rate", "same_srv_rate", "diff_srv_rate",
        "srv_diff_host_rate", "dst_host_count", "dst_host_srv_count", "dst_host_same_srv_rate", "dst_host_diff_srv_rate",
        "dst_host_same_src_port_rate", "dst_host_srv_diff_host_rate", "dst_host_serror_rate", "dst_host_srv_serror_rate",
        "dst_host_rerror_rate", "dst_host_srv_rerror_rate", "label", "difficulty"]
base = "https://raw.githubusercontent.com/defcom17/NSL_KDD/master/"
a = pd.read_csv(fetch(base + "KDDTrain%2B.txt", "CYB-01", "KDDTrain+.txt"), header=None, names=cols)
b = pd.read_csv(fetch(base + "KDDTest%2B.txt", "CYB-01", "KDDTest+.txt"), header=None, names=cols)
df = pd.concat([a, b], ignore_index=True)
y = (df.pop("label") != "normal").astype(int).to_numpy()
X = df.drop(columns="difficulty")                  # how many of the authors' 21 learners got the record right
test = np.arange(len(a), len(df))

# their set-up: trained on the first 20% of KDDTrain+, tested on KDDTest+
n20 = int(round(0.2 * len(a)))
X20, y20 = pd.concat([X.iloc[:n20], X.iloc[test]], ignore_index=True), np.concatenate([y[:n20], y[test]])
t20 = np.arange(n20, len(y20))
rep = {m: official(X20, y20, "binary", m, ["accuracy"], t20) for m in ("tree", "nb", "rf", "mlp", "svm")}
run_project(
    "CYB-01", "Network intrusion (NSL-KDD)", X, y, "binary", "accuracy", HERE, phase=2, extra=("auc",),
    test_index=test, split_label="The data set's official split (KDDTrain+ for training, KDDTest+ for testing)",
    paper="Tavallaee M., Bagheri E., Lu W., Ghorbani A.A. (2009). A detailed analysis of the KDD CUP 99 data set. IEEE "
          "Symposium on Computational Intelligence for Security and Defense Applications (CISDA 2009)",
    published={"Tavallaee et al. 2009, Fig. 4, accuracy on KDDTest+ (trained on the first 20% of KDDTrain+): J48": 0.8105,
               "... naive Bayes": 0.7656, "... NBTree": 0.8202, "... random forest": 0.8067, "... random tree": 0.8159,
               "... multi-layer perceptron": 0.7741, "... SVM": 0.6952},
    reproduced={f"our {m}, first 20% of KDDTrain+ for training, KDDTest+ (their set-up)": fmt(r) for m, r in rep.items()},
    notes=["The CFA run trains on all of KDDTrain+; the paper's learners used its first 20%.",
           "The 'difficulty' column (how many of the authors' learners labelled the record right) is left out.",
           "Official split, so no extra splits."])

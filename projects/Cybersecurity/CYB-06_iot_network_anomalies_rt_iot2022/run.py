"""CYB-06: IoT network traffic (RT-IoT2022). 123,117 flows from real IoT devices (a ThingSpeak LED, an MQTT temperature
sensor, a Wipro bulb) and simulated attacks, 82 flow features (ports, protocol, service, durations, packet and byte
counts and rates, flags, window sizes, idle and active times); predict which of 12 kinds the flow is: 3 normal device
kinds and 9 attacks (from 94,659 SYN floods down to 28 FIN scans).
Measure: macro F1 (very uneven classes); accuracy also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Cybersecurity/CYB-06_iot_network_anomalies_rt_iot2022/run.py"""
from pathlib import Path

import numpy as np
import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/942/rt-iot2022.zip", "CYB-06"))
df = pd.read_csv(d / "RT_IOT2022")
kind = df.pop("Attack_type")
classes = sorted(kind.unique(), key=lambda c: -int((kind == c).sum()))
y = kind.map({c: i for i, c in enumerate(classes)}).to_numpy()
X = df.drop(columns=["Unnamed: 0", "id.orig_p"])   # the row number and the sender's (random) port

run_project(
    "CYB-06", "IoT network anomalies (RT-IoT2022)", X, y, "multiclass", "macro_f1", HERE, phase=2, extra=("accuracy",),
    repeats=0, class_names=[c.replace("_", " ") for c in classes],
    paper="Sharmila B.S., Nagapadma R. (2023). Quantized autoencoder (QAE) intrusion detection system for anomaly detection "
          "in resource-constrained IoT devices using RT-IoT2022 dataset. Cybersecurity 6, 41",
    published={"Sharmila & Nagapadma 2023 train an autoencoder on normal traffic only (normal vs attack); not the same task": "not comparable"},
    notes=["Extra splits skipped for time: the rarest classes (28 and 37 flows) make this 'small' by the rarest-class rule, "
           "but with 123,117 rows one split takes about 20 minutes. To run them: set repeats=None.",
           "The destination port is kept (it names the service); the sender's port is random and left out.",
           "123,117 rows: the SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU."])

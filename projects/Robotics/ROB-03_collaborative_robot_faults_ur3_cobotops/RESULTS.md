# ROB-03: collaborative-robot faults (UR3 CobotOps), two questions

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [grip_lost](grip_lost/RESULTS.md) Collaborative-robot faults: grip lost | 7,409 | F1 | 5 of 10 | XGBoost 0.6207 | WSCP of svm+xgb 0.6067 | [-0.0419, +0.0118] | no gain shown | 2 of 11 |
| [protective_stop](protective_stop/RESULTS.md) Collaborative-robot faults: protective stop | 7,355 | F1 | 5 of 10 | XGBoost 0.6218 | WSCP of svm+xgb 0.6333 | [-0.0121, +0.0428] | no gain shown | 5 of 11 |

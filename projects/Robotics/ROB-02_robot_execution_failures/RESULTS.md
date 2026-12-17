# ROB-02: robot execution failures, five learning problems

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [LP1](LP1/RESULTS.md) Robot execution failures, LP1: failures in approach to grasp position | 88 | accuracy | 3 of 6 | XGBoost 0.7222 | ASC of xgb+mlp 0.7778 | [+0.0000, +0.1667] | no gain shown | 2 of 11 |
| [LP2](LP2/RESULTS.md) Robot execution failures, LP2: failures in transfer of a part | 47 | accuracy | 9 of 10 | logistic regression 0.5000 | WSCDS of lr+xgb 0.5000 | [+0.0000, +0.0000] | no gain shown | 2 of 11 |
| [LP3](LP3/RESULTS.md) Robot execution failures, LP3: position of part after a transfer failure | 47 | accuracy | 6 of 10 | SVM (RBF kernel) 0.6000 | ASC of svm+xgb 0.6000 | [+0.0000, +0.0000] | no gain shown | 3 of 11 |
| [LP4](LP4/RESULTS.md) Robot execution failures, LP4: failures in approach to ungrasp position | 117 | accuracy | 3 of 6 | XGBoost 0.9167 | WSCDS of svm+xgb+mlp 0.9167 | [+0.0000, +0.0000] | no gain shown | 1 of 11 |
| [LP5](LP5/RESULTS.md) Robot execution failures, LP5: failures in motion with part | 164 | accuracy | 5 of 10 | XGBoost 0.6667 | WSCP of xgb+mlp 0.6667 | [-0.1515, +0.1515] | no gain shown | 2 of 11 |

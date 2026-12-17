# SWE-03: Defect-prone classes, Equinox, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Defect-prone classes, Equinox, all inputs pooled (five models) | 324 | AUC | 3 of 10 | XGBoost 0.7436 | WSCDS of xgb+mlp 0.7821 | [+0.0019, +0.0797] | beat the best single model | 9 of 11 |
| [views](views/RESULTS.md) Defect-prone classes, Equinox, one model per view (6 views) | 324 | AUC | 4 of 15 | process 0.7663 | ASC of process+code+entropy_changes 0.7337 | [-0.1256, +0.0511] | no gain shown | 10 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 76 inputs, chosen on the training part): XGBoost, AUC 0.7436 on the main split's test part.

| Main split | AUC | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.7821 | +0.0385 [+0.0019, +0.0797] | beat the best single model |
| Best single view model (process) | 0.7663 | +0.0227 [-0.0945, +0.1456] | no gain shown |
| CFA over the views | 0.7337 | -0.0099 [-0.1077, +0.0809] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0056, ahead in 4 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -0.47, p = 0.6466: no gain shown.

Model kept per view on the main split: change log: versions, fixes, authors, lines added and removed: lr, past defects by severity and priority: svm, size, coupling, inheritance and complexity of the last version: xgb, how scattered the changes were: lr, how much the code metrics moved over the versions: svm, how scattered those moves were: knn.

# SWE-03: Defect-prone classes, Mylyn, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Defect-prone classes, Mylyn, all inputs pooled (five models) | 1,862 | AUC | 3 of 10 | XGBoost 0.8336 | ARC of lr+knn+xgb 0.8351 | [-0.0216, +0.0220] | no gain shown | 3 of 11 |
| [views](views/RESULTS.md) Defect-prone classes, Mylyn, one model per view (6 views) | 1,862 | AUC | 14 of 15 | process 0.7884 | ARC of process+defects+code+entropy_changes+entropy_code 0.8204 | [-0.0072, +0.0703] | no gain shown | 10 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 76 inputs, chosen on the training part): XGBoost, AUC 0.8336 on the main split's test part.

| Main split | AUC | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8351 | +0.0015 [-0.0216, +0.0220] | no gain shown |
| Best single view model (process) | 0.7884 | -0.0453 [-0.0970, +0.0097] | no gain shown |
| CFA over the views | 0.8204 | -0.0132 [-0.0494, +0.0260] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0140, ahead in 2 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -1.36, p = 0.2049: no gain shown.

Model kept per view on the main split: change log: versions, fixes, authors, lines added and removed: xgb, past defects by severity and priority: mlp, size, coupling, inheritance and complexity of the last version: xgb, how scattered the changes were: mlp, how much the code metrics moved over the versions: xgb, how scattered those moves were: lr.

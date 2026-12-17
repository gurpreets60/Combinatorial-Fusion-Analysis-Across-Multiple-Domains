# SWE-03: Defect-prone classes, Eclipse JDT Core, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Defect-prone classes, Eclipse JDT Core, all inputs pooled (five models) | 997 | AUC | 2 of 10 | XGBoost 0.8517 | WSCDS of knn+svm+xgb 0.8770 | [-0.0098, +0.0631] | no gain shown | 6 of 11 |
| [views](views/RESULTS.md) Defect-prone classes, Eclipse JDT Core, one model per view (6 views) | 997 | AUC | 4 of 15 | code 0.8494 | ARC of process+code+churn_code+entropy_code 0.8638 | [-0.0240, +0.0525] | no gain shown | 11 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 76 inputs, chosen on the training part): XGBoost, AUC 0.8517 on the main split's test part.

| Main split | AUC | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8770 | +0.0253 [-0.0098, +0.0631] | no gain shown |
| Best single view model (code) | 0.8494 | -0.0023 [-0.0489, +0.0406] | no gain shown |
| CFA over the views | 0.8638 | +0.0121 [-0.0324, +0.0574] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0056, ahead in 5 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -0.58, p = 0.5748: no gain shown.

Model kept per view on the main split: change log: versions, fixes, authors, lines added and removed: knn, past defects by severity and priority: lr, size, coupling, inheritance and complexity of the last version: xgb, how scattered the changes were: mlp, how much the code metrics moved over the versions: knn, how scattered those moves were: mlp.

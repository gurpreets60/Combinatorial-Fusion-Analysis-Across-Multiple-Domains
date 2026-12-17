# SWE-03: Defect-prone classes, Eclipse PDE UI, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Defect-prone classes, Eclipse PDE UI, all inputs pooled (five models) | 1,497 | AUC | 3 of 10 | XGBoost 0.7535 | ARC of knn+xgb 0.7608 | [-0.0262, +0.0397] | no gain shown | 7 of 11 |
| [views](views/RESULTS.md) Defect-prone classes, Eclipse PDE UI, one model per view (6 views) | 1,497 | AUC | 2 of 15 | code 0.6802 | ARC of process+defects+code 0.7217 | [-0.0263, +0.0991] | no gain shown | 11 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 76 inputs, chosen on the training part): XGBoost, AUC 0.7535 on the main split's test part.

| Main split | AUC | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.7608 | +0.0073 [-0.0262, +0.0397] | no gain shown |
| Best single view model (code) | 0.6802 | -0.0733 [-0.1403, -0.0047] | worse than the best single model |
| CFA over the views | 0.7217 | -0.0318 [-0.0945, +0.0262] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0121, ahead in 4 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -0.58, p = 0.5743: no gain shown.

Model kept per view on the main split: change log: versions, fixes, authors, lines added and removed: xgb, past defects by severity and priority: lr, size, coupling, inheritance and complexity of the last version: xgb, how scattered the changes were: lr, how much the code metrics moved over the versions: knn, how scattered those moves were: lr.

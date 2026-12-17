# SWE-03: Defect-prone classes, Lucene, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Defect-prone classes, Lucene, all inputs pooled (five models) | 691 | AUC | 6 of 10 | neural network (MLP) 0.7973 | WRCDS of knn+svm+mlp 0.8022 | [-0.1000, +0.1181] | no gain shown | 9 of 11 |
| [views](views/RESULTS.md) Defect-prone classes, Lucene, one model per view (6 views) | 691 | AUC | 7 of 15 | defects 0.8233 | WRCDS of process+defects 0.8510 | [-0.0377, +0.1007] | no gain shown | 7 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 76 inputs, chosen on the training part): neural network (MLP), AUC 0.7973 on the main split's test part.

| Main split | AUC | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8022 | +0.0049 [-0.1000, +0.1181] | no gain shown |
| Best single view model (defects) | 0.8233 | +0.0259 [-0.0321, +0.0940] | no gain shown |
| CFA over the views | 0.8510 | +0.0537 [-0.0374, +0.1764] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean +0.0491, ahead in 10 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = 2.13, p = 0.0591: no gain shown.

Model kept per view on the main split: change log: versions, fixes, authors, lines added and removed: xgb, past defects by severity and priority: lr, size, coupling, inheritance and complexity of the last version: lr, how scattered the changes were: lr, how much the code metrics moved over the versions: lr, how scattered those moves were: lr.

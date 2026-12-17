# BIO-15: Breast-cancer subtype from three omics types (BRCA), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Breast-cancer subtype from three omics types (BRCA), all inputs pooled (five models) | 875 | accuracy | 9 of 10 | SVM (RBF kernel) 0.8251 | ARC of svm+xgb 0.8365 | [-0.0038, +0.0304] | no gain shown | 4 of 11 |
| [views](views/RESULTS.md) Breast-cancer subtype from three omics types (BRCA), one model per view (3 views) | 875 | accuracy | 1 of 3 | mRNA 0.8707 | WSCDS of mRNA+miRNA 0.8707 | [+0.0000, +0.0000] | no gain shown | 0 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 2503 inputs, chosen on the training part): SVM (RBF kernel), accuracy 0.8251 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8365 | +0.0114 [-0.0038, +0.0304] | no gain shown |
| Best single view model (mRNA) | 0.8707 | +0.0456 [+0.0152, +0.0798] | beat the best single model |
| CFA over the views | 0.8707 | +0.0456 [+0.0152, +0.0798] | beat the best single model |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean +0.0277, ahead in 9 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = 1.66, p = 0.1277: no gain shown.

Model kept per view on the main split: mRNA: svm, methylation: mlp, miRNA: mlp.

# BIO-15: Alzheimer's disease from three omics types (ROSMAP), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Alzheimer's disease from three omics types (ROSMAP), all inputs pooled (five models) | 351 | accuracy | 4 of 10 | logistic regression 0.8019 | WRCDS of lr+svm 0.8113 | [-0.0377, +0.0566] | no gain shown | 5 of 11 |
| [views](views/RESULTS.md) Alzheimer's disease from three omics types (ROSMAP), one model per view (3 views) | 351 | accuracy | 1 of 3 | methylation 0.6509 | ARC of mRNA+methylation+miRNA 0.8491 | [+0.1038, +0.3019] | beat the best single model | 11 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 600 inputs, chosen on the training part): logistic regression, accuracy 0.8019 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8113 | +0.0094 [-0.0377, +0.0566] | no gain shown |
| Best single view model (methylation) | 0.6509 | -0.1509 [-0.2547, -0.0658] | worse than the best single model |
| CFA over the views | 0.8491 | +0.0472 [-0.0189, +0.1226] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean +0.0051, ahead in 6 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = 0.20, p = 0.8448: no gain shown.

Model kept per view on the main split: mRNA: mlp, methylation: mlp, miRNA: xgb.

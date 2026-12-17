# MAT-06: Hodge number h11 of Calabi-Yau threefolds (CICY), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Hodge number h11 of Calabi-Yau threefolds (CICY), all inputs pooled (five models) | 7,809 | accuracy | 9 of 10 | XGBoost 0.8399 | WRCDS of xgb+mlp 0.8438 | [-0.0026, +0.0102] | no gain shown | 1 of 11 |
| [views](views/RESULTS.md) Hodge number h11 of Calabi-Yau threefolds (CICY), one model per view (4 views) | 7,809 | accuracy | 1 of 6 | matrix 0.7849 | WSCDS of matrix+size 0.7599 | [-0.0365, -0.0134] | worse than the best single model | 0 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 212 inputs, chosen on the training part): XGBoost, accuracy 0.8399 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8438 | +0.0038 [-0.0026, +0.0102] | no gain shown |
| Best single view model (matrix) | 0.7849 | -0.0551 [-0.0698, -0.0403] | worse than the best single model |
| CFA over the views | 0.7599 | -0.0800 [-0.0960, -0.0640] | worse than the best single model |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0794, ahead in 0 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -11.93, p < 0.001: worse than the best single model.

Model kept per view on the main split: the configuration matrix itself, padded with zeros to 12 by 15: xgb, how big it is: how many projective spaces and polynomials, the total degree, how many zeros: xgb, the sorted row sums: the dimension of each projective space plus one: svm, the sorted column sums: the degree of each defining polynomial: mlp.

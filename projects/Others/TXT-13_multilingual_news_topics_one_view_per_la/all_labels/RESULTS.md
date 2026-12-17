# TXT-13: Reuters news topic in five languages, plenty of labels, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Reuters news topic in five languages, plenty of labels, all inputs pooled (five models) | 18,758 | accuracy | 7 of 10 | XGBoost 0.8814 | WSCDS of xgb+mlp 0.8838 | [-0.0029, +0.0075] | no gain shown | one split only |
| [views](views/RESULTS.md) Reuters news topic in five languages, plenty of labels, one model per view (5 views) | 18,758 | accuracy | 4 of 10 | EN 0.8777 | WSCDS of EN+GR+IT 0.8811 | [-0.0016, +0.0083] | no gain shown | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 1500 inputs, chosen on the training part): XGBoost, accuracy 0.8814 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8838 | +0.0024 [-0.0029, +0.0075] | no gain shown |
| Best single view model (EN) | 0.8777 | -0.0037 [-0.0096, +0.0021] | no gain shown |
| CFA over the views | 0.8811 | -0.0003 [-0.0059, +0.0048] | no gain shown |

Model kept per view on the main split: English, as written: xgb, French translation: xgb, German translation: mlp, Italian translation: mlp, Spanish translation: xgb.

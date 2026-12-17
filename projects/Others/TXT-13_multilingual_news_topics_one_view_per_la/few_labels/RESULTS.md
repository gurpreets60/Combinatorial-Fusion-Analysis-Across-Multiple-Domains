# TXT-13: Reuters news topic in five languages, 500 labels, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Reuters news topic in five languages, 500 labels, all inputs pooled (five models) | 18,758 | accuracy | 6 of 10 | XGBoost 0.7708 | WSCP of knn+xgb 0.7647 | [-0.0083, -0.0040] | worse than the best single model | one split only |
| [views](views/RESULTS.md) Reuters news topic in five languages, 500 labels, one model per view (5 views) | 18,758 | accuracy | 5 of 10 | GR 0.7247 | ASC of EN+FR+GR+SP 0.7607 | [+0.0312, +0.0409] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 500 inputs, chosen on the training part): XGBoost, accuracy 0.7708 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.7647 | -0.0062 [-0.0083, -0.0040] | worse than the best single model |
| Best single view model (GR) | 0.7247 | -0.0462 [-0.0515, -0.0409] | worse than the best single model |
| CFA over the views | 0.7607 | -0.0102 [-0.0140, -0.0061] | worse than the best single model |

Model kept per view on the main split: English, as written: xgb, French translation: xgb, German translation: xgb, Italian translation: xgb, Spanish translation: svm.

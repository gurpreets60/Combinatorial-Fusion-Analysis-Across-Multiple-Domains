# MED-27 Obesity level from eating habits: with and without height and weight

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [habits_only](habits_only/RESULTS.md) Obesity level (habits and condition only) | 2,111 | accuracy | 3 of 10 | XGBoost 0.8416 | WSCP of knn+xgb 0.8558 | [-0.0095, +0.0378] | no gain shown | 1 of 11 |
| [with_height_weight](with_height_weight/RESULTS.md) Obesity level (all inputs) | 2,111 | accuracy | 1 of 10 | XGBoost 0.9929 | WSCP of lr+xgb 0.9905 | [-0.0095, +0.0047] | no gain shown | 4 of 11 |

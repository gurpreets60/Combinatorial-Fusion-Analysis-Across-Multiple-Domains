# EDU-01 Final mathematics grade: with and without the earlier grades

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [with_G1_G2](with_G1_G2/RESULTS.md) Final mathematics grade (with G1 G2) | 395 | RMSE | 4 of 10 | XGBoost 1.8484 | WSCP of ridge+xgb 1.9353 | [-0.2583, +0.0731] | no gain shown | 8 of 11 |
| [without_grades](without_grades/RESULTS.md) Final mathematics grade (without grades) | 395 | RMSE | 1 of 10 | XGBoost 4.6283 | ARC of ridge+mlp 4.9444 | [-0.6442, +0.0441] | no gain shown | 4 of 11 |

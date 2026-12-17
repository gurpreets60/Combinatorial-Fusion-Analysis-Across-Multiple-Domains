# ROB-09: Activity from five body-worn sensor units, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Activity from five body-worn sensor units, all inputs pooled (five models) | 9,120 | accuracy | 5 of 10 | logistic regression 0.8882 | ARC of lr+xgb 0.9254 | [+0.0285, +0.0465] | beat the best single model | 8 of 11 |
| [views](views/RESULTS.md) Activity from five body-worn sensor units, one model per view (5 views) | 9,120 | accuracy | 2 of 10 | LA 0.7491 | WSCDS of T+RA+LA+RL+LL 0.9114 | [+0.1469, +0.1772] | beat the best single model | 9 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 1170 inputs, chosen on the training part): logistic regression, accuracy 0.8882 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9254 | +0.0373 [+0.0285, +0.0465] | beat the best single model |
| Best single view model (LA) | 0.7491 | -0.1390 [-0.1548, -0.1228] | worse than the best single model |
| CFA over the views | 0.9114 | +0.0232 [+0.0154, +0.0320] | beat the best single model |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean +0.0052, ahead in 6 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = 0.28, p = 0.783: no gain shown.

Model kept per view on the main split: torso: mlp, right arm: mlp, left arm: mlp, right leg: xgb, left leg: lr.

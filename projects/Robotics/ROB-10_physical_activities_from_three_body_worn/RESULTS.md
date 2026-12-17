# ROB-10: Activity from three body-worn inertial units and a heart-rate monitor, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Activity from three body-worn inertial units and a heart-rate monitor, all inputs pooled (five models) | 16,819 | accuracy | 5 of 10 | neural network (MLP) 0.9216 | ASC of svm+xgb+mlp 0.9447 | [+0.0182, +0.0285] | beat the best single model | 11 of 11 |
| [views](views/RESULTS.md) Activity from three body-worn inertial units and a heart-rate monitor, one model per view (4 views) | 16,819 | accuracy | 4 of 6 | hand 0.7333 | WRCDS of hand+chest+ankle+heart 0.9061 | [+0.1578, +0.1868] | beat the best single model | 11 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 119 inputs, chosen on the training part): neural network (MLP), accuracy 0.9216 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9447 | +0.0231 [+0.0182, +0.0285] | beat the best single model |
| Best single view model (hand) | 0.7333 | -0.1884 [-0.2016, -0.1744] | worse than the best single model |
| CFA over the views | 0.9061 | -0.0156 [-0.0252, -0.0065] | worse than the best single model |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0098, ahead in 1 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -1.64, p = 0.133: no gain shown.

Model kept per view on the main split: wrist IMU: xgb, chest IMU: xgb, ankle IMU: xgb, heart-rate monitor: lr.

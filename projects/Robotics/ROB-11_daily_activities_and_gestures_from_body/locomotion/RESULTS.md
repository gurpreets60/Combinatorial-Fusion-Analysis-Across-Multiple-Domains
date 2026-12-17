# ROB-11: Opportunity locomotion (with Null) from on-body sensors, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Opportunity locomotion (with Null) from on-body sensors, all inputs pooled (five models) | 84,566 | weighted F1 (each class by its share) | 3 of 10 | XGBoost 0.8739 | WRCDS of svm+xgb 0.8732 | [-0.0016, +0.0003] | no gain shown | one split only |
| [views](views/RESULTS.md) Opportunity locomotion (with Null) from on-body sensors, one model per view (3 views) | 84,566 | weighted F1 (each class by its share) | 1 of 3 | jacket 0.8704 | WSCDS of jacket+shoes 0.8805 | [+0.0015, +0.0189] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 452 inputs, chosen on the training part): XGBoost, weighted F1 (each class by its share) 0.8739 on the main split's test part.

| Main split | weighted F1 (each class by its share) | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8732 | -0.0007 [-0.0016, +0.0003] | no gain shown |
| Best single view model (jacket) | 0.8704 | -0.0035 [-0.0200, +0.0115] | no gain shown |
| CFA over the views | 0.8805 | +0.0066 [-0.0038, +0.0162] | no gain shown |

Model kept per view on the main split: 12 three-axis accelerometers: xgb, the motion jacket's 5 inertial units: xgb, the 2 inertial units on the shoes: xgb.

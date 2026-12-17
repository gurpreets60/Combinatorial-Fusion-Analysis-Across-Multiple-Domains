# ROB-11: Opportunity gestures (with Null) from on-body sensors, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Opportunity gestures (with Null) from on-body sensors, all inputs pooled (five models) | 84,566 | weighted F1 (each class by its share) | 1 of 10 | neural network (MLP) 0.9023 | WSCP of svm+mlp 0.8997 | [-0.0057, -0.0001] | worse than the best single model | one split only |
| [views](views/RESULTS.md) Opportunity gestures (with Null) from on-body sensors, one model per view (3 views) | 84,566 | weighted F1 (each class by its share) | 1 of 3 | jacket 0.9103 | WSCDS of accelerometers+jacket 0.9131 | [+0.0002, +0.0054] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 452 inputs, chosen on the training part): neural network (MLP), weighted F1 (each class by its share) 0.9023 on the main split's test part.

| Main split | weighted F1 (each class by its share) | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8997 | -0.0026 [-0.0057, -0.0001] | worse than the best single model |
| Best single view model (jacket) | 0.9103 | +0.0080 [+0.0010, +0.0149] | beat the best single model |
| CFA over the views | 0.9131 | +0.0108 [+0.0039, +0.0176] | beat the best single model |

Model kept per view on the main split: 12 three-axis accelerometers: knn, the motion jacket's 5 inertial units: mlp, the 2 inertial units on the shoes: mlp.

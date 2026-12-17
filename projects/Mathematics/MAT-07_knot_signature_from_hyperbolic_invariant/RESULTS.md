# MAT-07: Knot signature from hyperbolic invariants, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Knot signature from hyperbolic invariants, all inputs pooled (five models) | 243,718 | accuracy | 5 of 10 | XGBoost 0.9741 | WSCP of knn+xgb+mlp 0.9774 | [+0.0020, +0.0045] | beat the best single model | one split only |
| [views](views/RESULTS.md) Knot signature from hyperbolic invariants, one model per view (3 views) | 243,718 | accuracy | 1 of 3 | slope 0.9635 | WSCP of slope+symmetry 0.9636 | [-0.0004, +0.0005] | no gain shown | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 17 inputs, chosen on the training part): XGBoost, accuracy 0.9741 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9774 | +0.0032 [+0.0020, +0.0045] | beat the best single model |
| Best single view model (slope) | 0.9635 | -0.0106 [-0.0125, -0.0087] | worse than the best single model |
| CFA over the views | 0.9636 | -0.0106 [-0.0124, -0.0087] | worse than the best single model |

Model kept per view on the main split: the three invariants the paper found salient: longitudinal translation and the two parts of the meridional translation: knn, the other eight geometric invariants: volume, Chern-Simons, cusp volume, injectivity radius, the short geodesic and the two torsion degrees: knn, the knot's symmetry group, as indicators: lr.

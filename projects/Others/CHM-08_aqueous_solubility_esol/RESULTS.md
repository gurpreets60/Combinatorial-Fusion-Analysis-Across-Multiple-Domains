# CHM-08: Aqueous solubility (ESOL), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Aqueous solubility (ESOL), all inputs pooled (five models) | 1,128 | RMSE | 4 of 10 | XGBoost 0.6619 | WSCP of ridge+xgb 0.6564 | [-0.0335, +0.0431] | no gain shown | 1 of 11 |
| [views](views/RESULTS.md) Aqueous solubility (ESOL), one model per view (5 views) | 1,128 | RMSE | 6 of 10 | descriptors 0.6940 | WSCP of descriptors+maccs+atompair 0.7013 | [-0.0641, +0.0466] | no gain shown | 6 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 3255 inputs, chosen on the training part): XGBoost, RMSE 0.6619 on the main split's test part.

| Main split | RMSE | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.6564 | +0.0055 [-0.0335, +0.0431] | no gain shown |
| Best single view model (descriptors) | 0.6940 | -0.0321 [-0.0915, +0.0297] | no gain shown |
| CFA over the views | 0.7013 | -0.0395 [-0.0903, +0.0150] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0634, ahead in 0 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -3.58, p = 0.005: worse than the best single model.

Model kept per view on the main split: 16 physicochemical descriptors, Delaney's own family of inputs: mlp, extended-connectivity fingerprint, radius 2, 1,024 bits (MoleculeNet's default for non-graph models): xgb, 167 MACCS structural keys: mlp, hashed atom pairs, 1,024 bits: mlp, hashed topological torsions, 1,024 bits: mlp.

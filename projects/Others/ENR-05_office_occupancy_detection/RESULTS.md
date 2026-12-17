# ENR-05 Office occupancy detection: two official test sets

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [test1](test1/RESULTS.md) Office occupancy detection (test set 1) | 10,808 | accuracy | 5 of 10 | XGBoost 0.9388 | ASC of xgb+mlp 0.9332 | [-0.0101, -0.0015] | worse than the best single model | one split only |
| [test2](test2/RESULTS.md) Office occupancy detection (test set 2) | 17,895 | accuracy | 5 of 10 | XGBoost 0.9645 | ASC of xgb+mlp 0.9633 | [-0.0032, +0.0007] | no gain shown | one split only |

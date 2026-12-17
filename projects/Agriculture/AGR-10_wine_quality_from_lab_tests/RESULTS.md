# AGR-10 Wine quality from lab tests: red and white wines

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [red](red/RESULTS.md) Wine quality from lab tests (red) | 1,599 | MAE | 3 of 10 | SVR (RBF kernel) 0.5261 | WSCDS of ridge+svr+xgb 0.5250 | [-0.0113, +0.0136] | no gain shown | 7 of 11 |
| [white](white/RESULTS.md) Wine quality from lab tests (white) | 4,898 | MAE | 7 of 10 | SVR (RBF kernel) 0.5406 | WSCP of ridge+knn+svr+xgb+mlp 0.5352 | [-0.0027, +0.0137] | no gain shown | 10 of 11 |

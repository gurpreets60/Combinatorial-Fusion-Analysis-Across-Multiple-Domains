# ENR-02 Building heating and cooling load

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [cooling](cooling/RESULTS.md) Building cooling load | 768 | MAE | 7 of 10 | XGBoost 0.4708 | WSCP of xgb+mlp 0.6381 | [-0.2275, -0.1065] | worse than the best single model | 0 of 11 |
| [heating](heating/RESULTS.md) Building heating load | 768 | MAE | 1 of 10 | XGBoost 0.2385 | WSCP of ridge+xgb 0.3656 | [-0.1696, -0.0897] | worse than the best single model | 0 of 11 |

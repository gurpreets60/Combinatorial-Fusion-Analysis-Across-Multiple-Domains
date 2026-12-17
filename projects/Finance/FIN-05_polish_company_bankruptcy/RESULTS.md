# FIN-05: Polish company bankruptcy, five forecasting horizons

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [1year](1year/RESULTS.md) Polish company bankruptcy, 1st-year data (status after 5 years) | 7,027 | AUC | 2 of 10 | XGBoost 0.9758 | ARC of knn+xgb 0.9298 | [-0.0593, -0.0325] | worse than the best single model | 0 of 11 |
| [2year](2year/RESULTS.md) Polish company bankruptcy, 2nd-year data (status after 4 years) | 10,173 | AUC | 2 of 10 | XGBoost 0.9036 | WSCP of svm+xgb 0.8532 | [-0.0919, -0.0082] | worse than the best single model | 1 of 11 |
| [3year](3year/RESULTS.md) Polish company bankruptcy, 3rd-year data (status after 3 years) | 10,503 | AUC | 5 of 10 | XGBoost 0.9400 | WSCP of lr+svm+xgb 0.9150 | [-0.0502, -0.0034] | worse than the best single model | 0 of 11 |
| [4year](4year/RESULTS.md) Polish company bankruptcy, 4th-year data (status after 2 years) | 9,792 | AUC | 5 of 10 | XGBoost 0.9349 | WSCDS of lr+xgb 0.9030 | [-0.0641, -0.0044] | worse than the best single model | one split only |
| [5year](5year/RESULTS.md) Polish company bankruptcy, 5th-year data (status after 1 year) | 5,910 | AUC | 2 of 10 | XGBoost 0.9475 | ARC of knn+xgb 0.9163 | [-0.0419, -0.0210] | worse than the best single model | 0 of 11 |

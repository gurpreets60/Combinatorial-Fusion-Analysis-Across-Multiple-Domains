# FCS-03: US unemployment, inflation and growth from individual professional forecasters

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [growth](growth/RESULTS.md) US growth one to four quarters ahead, 14 professional forecasters | 556 | RMSE | 20 of 91 | forecaster 510 9.3697 | WSCDS of forecaster 456+forecaster 484+forecaster 510 9.3353 | [-0.0357, +0.1381] | no gain shown | one split only |
| [inflation](inflation/RESULTS.md) US inflation one to four quarters ahead, 13 professional forecasters | 556 | RMSE | 12 of 78 | forecaster 429 2.7089 | ASC of forecaster 421+forecaster 456+forecaster 463+forecaster 508 2.8035 | [-0.2565, +0.1514] | no gain shown | one split only |
| [unemployment](unemployment/RESULTS.md) US unemployment one to four quarters ahead, 14 professional forecasters | 560 | RMSE | 31 of 91 | forecaster 422 2.7440 | WSCP of forecaster 422+forecaster 456 2.4808 | [+0.0551, +0.5240] | beat the best single model | one split only |

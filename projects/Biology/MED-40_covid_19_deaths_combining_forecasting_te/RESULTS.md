# MED-40: weekly COVID-19 hospital admissions from the COVID-19 Forecast Hub's teams

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [teams_80](teams_80/RESULTS.md) Weekly COVID-19 hospital admissions per jurisdiction, 5 forecasting teams | 20,800 | MAE | 2 of 10 | UMass-ar6_pooled 24.2571 | WSCDS of OHT_JHU-nbxd+UMass-ar6_pooled 22.2242 | [+0.4411, +3.2883] | beat the best single model | one split only |
| [teams_90](teams_90/RESULTS.md) Weekly COVID-19 hospital admissions per jurisdiction, 2 forecasting teams | 20,800 | MAE | 1 of 1 | CMU-TimeSeries 28.3833 | WSCP of CEPH-Rtrend_covid+CMU-TimeSeries 26.4949 | [+1.1773, +2.5834] | beat the best single model | one split only |

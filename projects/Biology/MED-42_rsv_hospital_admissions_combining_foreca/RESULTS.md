# MED-42: weekly RSV hospital admissions from the US RSV Forecast Hub's teams

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [both_seasons](both_seasons/RESULTS.md) Weekly RSV hospital admissions per jurisdiction, 3 forecast hub teams (both seasons) | 2,176 | MAE | 2 of 3 | UGA_flucast-INFLAenza 96.3424 | ASC of CU-RSV_SVIRS+UGA_flucast-INFLAenza 66.6106 | [+21.4511, +38.6003] | beat the best single model | one split only |
| [season_2024_25](season_2024_25/RESULTS.md) Weekly RSV hospital admissions per jurisdiction, 5 forecast hub teams (2024-25 season) | 513 | MAE | 3 of 10 | CU-RSV_SVIRS 57.1264 | WSCP of CU-RSV_SVIRS+UGA_flucast-INFLAenza 59.2302 | [-4.6557, +0.5225] | no gain shown | one split only |

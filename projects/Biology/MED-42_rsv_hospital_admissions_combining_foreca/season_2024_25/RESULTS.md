# MED-42: Weekly RSV hospital admissions per jurisdiction, 5 forecast hub teams (2024-25 season)

Run 2026-12-15 13:42 (0.0 min). 513 rows. Measure: MAE (lower is better). 5 ready-made scoring systems.

Paper to compare with: US RSV Forecast Hub (Johns Hopkins University and the CDC), https://hopkinsidd.github.io/rsv-forecast-hub_website/ - no team-level evaluation is published yet, so the hub's own ensemble is the benchmark, as in MED-40

## What was done, in order

1. **Split.** Time order inside the 2024-25 season: forecast dates up to 2025-02-02 choose, the later ones test (whole forecast dates drawn in the bootstrap): 270 training items and 243 test items.
2. **Score.** The median forecasts of 5 teams of the US RSV Forecast Hub, 0 to 3 weeks ahead, on the jurisdiction-weeks every one of them forecast. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 183.6145; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates and the best of the rest): A = CEPH-Rtrend_rsv, B = CU-RSV_SVIRS, C = JHU_CSSE-RSV, D = UGA_flucast-INFLAenza, E = UM-DeepOutbreak. The best single model (CU-RSV_SVIRS) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 7 groups of items that belong together).

## Answer

- Best single model (chosen on training): **CU-RSV_SVIRS** (score form): training 90.6323, test **57.1264**.
- CFA's choice (chosen on training): **WSCP of BD** (CU-RSV_SVIRS, UGA_flucast-INFLAenza): training 91.1754, test **59.2302**.
- No skill on the test part (the training median): 125.8758.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-4.6557, +0.5225]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 57.1264 (CU-RSV_SVIRS), best combination 55.2315 (WSCDS of AB).

On the test part, 3 of 156 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: hub-ensemble (the hub's median of all teams), test MAE of its median | 85.1 |
| Reproduced here: hub-baseline (flat), test MAE of its median | 59.512 |
| Ours: best single, chosen on training (test part) | 57.1264 |
| Ours: CFA's choice, chosen on training (test part) | 59.2302 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of CU-RSV_SVIRS | 90.6323 | 57.1264 | [50.0922, 64.5953] | - |
| cfa | WSCP of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 91.1754 | 59.2302 | [52.8023, 65.8495] | [-4.6557, +0.5225] no gain shown |
| type:ASC | ASC of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 92.3915 | 60.0781 | [53.9131, 66.4809] | [-5.6934, -0.1123] worse than the best single model |
| type:ARC | ARC of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 112.5573 | 77.1959 | [65.7731, 89.7862] | [-25.7855, -14.0916] worse than the best single model |
| type:WSCDS | WSCDS of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 91.3348 | 59.3370 | [52.9406, 65.9403] | [-4.7852, +0.4434] no gain shown |
| type:WRCDS | WRCDS of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 112.9006 | 76.7185 | [65.2565, 89.4464] | [-25.3152, -14.0483] worse than the best single model |
| type:WSCP | WSCP of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 91.1754 | 59.2302 | [52.8023, 65.8495] | [-4.6557, +0.5225] no gain shown |
| type:WRCP | WRCP of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 112.9782 | 76.6500 | [65.2156, 89.3963] | [-25.2464, -14.0055] worse than the best single model |
| k2 | WSCP of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 91.1754 | 59.2302 | [52.8023, 65.8495] | [-4.6557, +0.5225] no gain shown |
| k3 | WSCDS of CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | 92.1441 | 57.5878 | [52.6862, 62.0703] | [-3.7553, +3.3959] no gain shown |
| k4 | WSCP of CEPH-Rtrend_rsv, CU-RSV_SVIRS, JHU_CSSE-RSV, UGA_flucast-INFLAenza | 96.8273 | 63.5887 | [59.9980, 66.9922] | [-11.3027, -1.0375] worse than the best single model |
| k5 | WSCP of CEPH-Rtrend_rsv, CU-RSV_SVIRS, JHU_CSSE-RSV, UGA_flucast-INFLAenza, UM-DeepOutbreak | 101.8095 | 71.9800 | [69.0985, 75.3979] | [-22.4696, -6.0851] worse than the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| CEPH-Rtrend_rsv |  | 110.9240 | 121.9323 | 72.0128 | 67.5209 | yes | A | 0.0 |
| CU-RSV_SVIRS |  | 90.6323 | 114.7424 | 57.1264 | 79.8266 | yes | B | 0.0 |
| JHU_CSSE-RSV |  | 161.5542 | 146.7857 | 143.1035 | 139.6729 | yes | C | 0.0 |
| UGA_flucast-INFLAenza |  | 110.2480 | 125.0882 | 74.9577 | 74.3514 | yes | D | 0.0 |
| UM-DeepOutbreak |  | 130.6257 | 135.3676 | 119.6442 | 125.8361 | yes | E | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | CEPH-Rtrend_rsv, CU-RSV_SVIRS, JHU_CSSE-RSV, UGA_flucast-INFLAenza, UM-DeepOutbreak | CU-RSV_SVIRS (ASC): 74.7818 | WSCDS of CEPH-Rtrend_rsv+CU-RSV_SVIRS: 69.9299 | [-1.6176, +12.8139] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | CU-RSV_SVIRS, JHU_CSSE-RSV | 0.1669 | WSCP | -11.5465 |
| CD | JHU_CSSE-RSV, UGA_flucast-INFLAenza | 0.1435 | WSCP | -15.4381 |
| CE | JHU_CSSE-RSV, UM-DeepOutbreak | 0.1003 | WRCDS | -6.9357 |
| AB | CEPH-Rtrend_rsv, CU-RSV_SVIRS | 0.0907 | WSCDS | +1.8949 |
| AC | CEPH-Rtrend_rsv, JHU_CSSE-RSV | 0.0806 | WSCP | -14.4110 |
| BE | CU-RSV_SVIRS, UM-DeepOutbreak | 0.0801 | WSCP | -18.4245 |
| AD | CEPH-Rtrend_rsv, UGA_flucast-INFLAenza | 0.0731 | ASC | +6.8771 |
| DE | UGA_flucast-INFLAenza, UM-DeepOutbreak | 0.0619 | WSCP | -13.6674 |
| BD | CU-RSV_SVIRS, UGA_flucast-INFLAenza | 0.0401 | WSCP | -2.1038 |
| AE | CEPH-Rtrend_rsv, UM-DeepOutbreak | 0.0383 | WSCP | -16.7627 |

## Notes

- One season only, split by forecast date: the dates up to 2025-02-02 choose and the later ones test. Three more teams joined in 2024-25, so this run fuses five systems, but the choosing and testing parts are the rise and the fall of the same season, and only the weeks every team forecast are kept.
- Which week a horizon means had to be settled from the files: the hub's submission page says horizon 0 is the week starting on origin_date (a Sunday), but the 86,480 rows of the hub's own ensemble files carry target_end_date = origin_date + 7 x horizon - 1, and the hub's baseline reproduces the week ending the Saturday before origin_date almost exactly (MAE 11.5 at horizon -1, against 27.3 a week later). The second reading is used.
- RSV-NET covers a dozen states, so there are far fewer jurisdictions than in MED-40 and MED-41, and the sites differ in size, so the larger ones weigh most in the mean absolute error.
- Only the median forecast is fused (absolute error of the median); the hub scores teams by the weighted interval score over every quantile.
- The hub's ensemble and its baseline did not forecast every one of these items, so the two numbers above are each the mean over that model's own items; the comparison with the ensemble further down uses only the items the ensemble forecast, paired with CFA on the same items.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the hub's ensemble

hub-ensemble (the median of every team's quantiles, built by the hub each week) on the 66 test items it forecast:

| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |
|---|---|---|---|
| hub-ensemble | 85.100 | - | - |
| CFA's choice (WSCP of CU-RSV_SVIRS+UGA_flucast-INFLAenza) | 65.186 | +19.913 [+10.259, +29.567] | beat the ensemble |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 243 test items: +3.9387 [+0.1811, +7.7780]: beat the best single model. Best single system, chosen on training: CU-RSV_SVIRS (ARC), 56.2827; CFA's choice: ARC of CEPH-Rtrend_rsv+CU-RSV_SVIRS+UGA_flucast-INFLAenza, 52.3440.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| hub-ensemble | 66 | 85.0995 | +23.2068 [+21.7456, +24.6679] | +25.3608 [+20.0480, +30.6736] | beat hub-ensemble |

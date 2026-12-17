# MED-42: Weekly RSV hospital admissions per jurisdiction, 3 forecast hub teams (both seasons)

Run 2026-12-15 13:42 (0.0 min). 2,176 rows. Measure: MAE (lower is better). 3 ready-made scoring systems.

Paper to compare with: US RSV Forecast Hub (Johns Hopkins University and the CDC), https://hopkinsidd.github.io/rsv-forecast-hub_website/ - no team-level evaluation is published yet, so the hub's own ensemble is the benchmark, as in MED-40

## What was done, in order

1. **Split.** Time order: the 2023-24 season chooses, the 2024-25 season tests (whole forecast dates drawn in the bootstrap): 1,248 training items and 928 test items.
2. **Score.** The median forecasts of 3 teams of the US RSV Forecast Hub, 0 to 3 weeks ahead, on the jurisdiction-weeks every one of them forecast. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 121.5665; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 2 of 3; 3 candidates; kept (the candidates and the best of the rest): A = CEPH-Rtrend_rsv, B = CU-RSV_SVIRS, C = UGA_flucast-INFLAenza. The best single model (UGA_flucast-INFLAenza) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 22 groups of items that belong together).

## Answer

- Best single model (chosen on training): **UGA_flucast-INFLAenza** (score form): training 41.2140, test **96.3424**.
- CFA's choice (chosen on training): **ASC of BC** (CU-RSV_SVIRS, UGA_flucast-INFLAenza): training 34.4124, test **66.6106**.
- No skill on the test part (the training median): 152.6661.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+21.4511, +38.6003]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 69.2229 (CEPH-Rtrend_rsv), best combination 63.9709 (ASC of AB).

On the test part, 15 of 24 combinations score better than the best single model, and 9 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 1 of 4 |
| Diversity strength | 4 of 4 | 1 of 4 |
| Performance | 4 of 4 | 1 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: hub-ensemble (the hub's median of all teams), test MAE of its median | 102.885 |
| Reproduced here: hub-baseline (flat), test MAE of its median | 86.152 |
| Ours: best single, chosen on training (test part) | 96.3424 |
| Ours: CFA's choice, chosen on training (test part) | 66.6106 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of UGA_flucast-INFLAenza | 41.2140 | 96.3424 | [76.6171, 118.9534] | - |
| cfa | ASC of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 34.4124 | 66.6106 | [53.3623, 82.7612] | [+21.4511, +38.6003] beat the best single model |
| type:ASC | ASC of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 34.4124 | 66.6106 | [53.3623, 82.7612] | [+21.4511, +38.6003] beat the best single model |
| type:ARC | ARC of CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | 96.6608 | 100.3627 | [86.3601, 116.6083] | [-16.2880, +10.3120] no gain shown |
| type:WSCDS | WSCDS of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 34.6396 | 68.4160 | [54.8271, 84.6891] | [+20.3234, +36.1705] beat the best single model |
| type:WRCDS | WRCDS of CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | 96.8230 | 102.8171 | [88.9915, 119.1052] | [-18.8190, +8.2599] no gain shown |
| type:WSCP | WSCP of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 34.5961 | 68.1682 | [54.5886, 84.4501] | [+20.5101, +36.4456] beat the best single model |
| type:WRCP | WRCP of CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | 96.6580 | 102.1487 | [88.3522, 118.2530] | [-18.1334, +8.8350] no gain shown |
| k2 | ASC of CU-RSV_SVIRS, UGA_flucast-INFLAenza | 34.4124 | 66.6106 | [53.3623, 82.7612] | [+21.4511, +38.6003] beat the best single model |
| k3 | WSCDS of CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | 35.6802 | 65.6257 | [53.1927, 80.8872] | [+22.5765, +39.2059] beat the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| CEPH-Rtrend_rsv |  | 50.5507 | 101.4145 | 69.2229 | 109.0010 | yes | A | 0.0 |
| CU-RSV_SVIRS |  | 48.6647 | 98.7853 | 76.0850 | 128.5511 | yes | B | 0.0 |
| UGA_flucast-INFLAenza |  | 41.2140 | 99.9750 | 96.3424 | 93.2689 | yes | C | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | CEPH-Rtrend_rsv, CU-RSV_SVIRS, UGA_flucast-INFLAenza | UGA_flucast-INFLAenza (ASC): 159.7536 | ASC of CU-RSV_SVIRS+UGA_flucast-INFLAenza: 117.6833 | [+32.5826, +52.4954] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | CU-RSV_SVIRS, UGA_flucast-INFLAenza | 0.0870 | ASC | +9.4744 |
| AC | CEPH-Rtrend_rsv, UGA_flucast-INFLAenza | 0.0591 | WSCDS | -10.9176 |
| AB | CEPH-Rtrend_rsv, CU-RSV_SVIRS | 0.0338 | WSCDS | +4.4379 |

## Notes

- The 2023-24 season chooses and the 2024-25 season tests, so CFA's choice is made on a different season. Two of the three teams filed their 2023-24 forecasts retrospectively (files marked RETRO), which can only help the choosing part.
- Which week a horizon means had to be settled from the files: the hub's submission page says horizon 0 is the week starting on origin_date (a Sunday), but the 86,480 rows of the hub's own ensemble files carry target_end_date = origin_date + 7 x horizon - 1, and the hub's baseline reproduces the week ending the Saturday before origin_date almost exactly (MAE 11.5 at horizon -1, against 27.3 a week later). The second reading is used.
- RSV-NET covers a dozen states, so there are far fewer jurisdictions than in MED-40 and MED-41, and the sites differ in size, so the larger ones weigh most in the mean absolute error.
- Only the median forecast is fused (absolute error of the median); the hub scores teams by the weighted interval score over every quantile.
- The hub's ensemble and its baseline did not forecast every one of these items, so the two numbers above are each the mean over that model's own items; the comparison with the ensemble further down uses only the items the ensemble forecast, paired with CFA on the same items.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the hub's ensemble

hub-ensemble (the median of every team's quantiles, built by the hub each week) on the 480 test items it forecast:

| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |
|---|---|---|---|
| hub-ensemble | 102.885 | - | - |
| CFA's choice (ASC of CU-RSV_SVIRS+UGA_flucast-INFLAenza) | 86.261 | +16.624 [+7.825, +24.838] | beat the ensemble |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 928 test items: +27.3888 [+20.3458, +34.9545]: beat the best single model. Best single system, chosen on training: UGA_flucast-INFLAenza (ASC), 97.9132; CFA's choice: ARC of CU-RSV_SVIRS+UGA_flucast-INFLAenza, 70.5243.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| hub-ensemble | 480 | 102.8850 | -23.0416 [-31.8774, -12.9606] | +11.1828 [+3.0534, +18.3791] | beat hub-ensemble |

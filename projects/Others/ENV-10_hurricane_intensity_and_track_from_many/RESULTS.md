# ENV-10: Hurricane intensity 24-120 h ahead from 6 early guidance models

Run 2026-12-14 19:50 (0.01 min). 14,448 rows. Measure: MAE (lower is better). 6 ready-made scoring systems.

Paper to compare with: Simon A. et al. (2018). A description of the real-time HFIP Corrected Consensus Approach (HCCA) for tropical cyclone track and intensity guidance. Weather and Forecasting 33(1), 37-57

## What was done, in order

1. **Split.** Time order: the 2017-2022 seasons choose, the 2023-2024 seasons test (whole storms drawn in the bootstrap): 11,176 training items and 3,272 test items.
2. **Score.** The maximum-wind forecasts of 6 early guidance models (NHC's ATCF a-decks), 24 to 120 h ahead; a missing forecast (4.0% of them) is the mean of the models that answered. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 23.4400; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 6 of 15; 6 candidates; kept (the candidates): A = DSHP, B = LGEM, C = HWFI, D = HMNI, E = AVNI, F = NVGI. The best single model (HWFI) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 67 groups of items that belong together).

## Answer

- Best single model (chosen on training): **HWFI** (score form): training 13.0022, test **13.2807**.
- CFA's choice (chosen on training): **WSCDS of BCD** (LGEM, HWFI, HMNI): training 11.5880, test **12.0712**.
- No skill on the test part (the training median): 22.9844.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0500, +2.1221]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 12.4352 (HMNI), best combination 11.9088 (WSCP of ACD).

On the test part, 216 of 342 combinations score better than the best single model, and 137 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 38 of 57 | 34 of 57 |
| Diversity strength | 44 of 57 | 29 of 57 |
| Performance | 40 of 57 | 31 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: OFCL, test MAE (kt) | 11.491 |
| Reproduced here: IVCN, test MAE (kt) | 11.54 |
| Reproduced here: HCCA, test MAE (kt) | 11.49 |
| Ours: best single, chosen on training (test part) | 13.2807 |
| Ours: CFA's choice, chosen on training (test part) | 12.0712 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of HWFI | 13.0022 | 13.2807 | [11.0245, 15.6161] | - |
| cfa | WSCDS of LGEM, HWFI, HMNI | 11.5880 | 12.0712 | [10.1155, 13.9909] | [+0.0500, +2.1221] beat the best single model |
| type:ASC | ASC of LGEM, HWFI, HMNI | 11.6012 | 11.9749 | [10.0583, 13.8280] | [-0.0835, +2.4226] no gain shown |
| type:ARC | ARC of LGEM, HWFI, HMNI | 12.2476 | 12.3037 | [10.5365, 13.9758] | [+0.0257, +2.0124] beat the best single model |
| type:WSCDS | WSCDS of LGEM, HWFI, HMNI | 11.5880 | 12.0712 | [10.1155, 13.9909] | [+0.0500, +2.1221] beat the best single model |
| type:WRCDS | WRCDS of LGEM, HWFI, HMNI | 12.3962 | 12.2237 | [10.4793, 13.8776] | [+0.0321, +2.1650] beat the best single model |
| type:WSCP | WSCP of LGEM, HWFI, HMNI | 11.5951 | 11.9707 | [10.0492, 13.8290] | [-0.0644, +2.4121] no gain shown |
| type:WRCP | WRCP of LGEM, HWFI, HMNI | 12.2530 | 12.3033 | [10.5410, 13.9708] | [+0.0156, +2.0241] beat the best single model |
| k2 | WSCDS of LGEM, HWFI | 11.9035 | 12.6171 | [10.6419, 14.5461] | [-0.3785, +1.5263] no gain shown |
| k3 | WSCDS of LGEM, HWFI, HMNI | 11.5880 | 12.0712 | [10.1155, 13.9909] | [+0.0500, +2.1221] beat the best single model |
| k4 | WSCDS of DSHP, LGEM, HWFI, HMNI | 11.6765 | 12.2054 | [10.2634, 14.1157] | [-0.3023, +2.1352] no gain shown |
| k5 | WSCDS of DSHP, LGEM, HWFI, HMNI, AVNI | 11.8161 | 12.2608 | [10.2077, 14.2884] | [-0.2330, +1.9712] no gain shown |
| k6 | WSCDS of DSHP, LGEM, HWFI, HMNI, AVNI, NVGI | 11.9911 | 12.5357 | [10.4460, 14.5514] | [-0.6957, +1.7778] no gain shown |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| DSHP |  | 14.0235 | 14.3103 | 14.1030 | 14.2681 | yes | A | 0.0 |
| LGEM |  | 13.5863 | 14.1049 | 14.1022 | 14.4937 | yes | B | 0.0 |
| HWFI |  | 13.0022 | 13.4051 | 13.2807 | 13.5840 | yes | C | 0.0 |
| HMNI |  | 13.4827 | 14.1045 | 12.4352 | 12.6072 | yes | D | 0.0 |
| AVNI |  | 14.6083 | 14.8156 | 14.0092 | 13.9881 | yes | E | 0.0 |
| NVGI |  | 16.5916 | 16.4734 | 17.2580 | 16.9811 | yes | F | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | DSHP, LGEM, HWFI, HMNI, AVNI, NVGI | HWFI (ASC): 18.7331 | WSCP of LGEM+HWFI+HMNI: 16.3581 | [+0.7961, +3.7729] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | HWFI, AVNI | 0.0781 | WSCDS | +0.4728 |
| BC | LGEM, HWFI | 0.0600 | WSCDS | +0.6636 |
| AC | DSHP, HWFI | 0.0583 | WSCDS | +0.6744 |
| CF | HWFI, NVGI | 0.0563 | WSCDS | -0.4522 |
| CD | HWFI, HMNI | 0.0474 | WSCP | +0.4406 |
| BE | LGEM, AVNI | 0.0374 | WSCP | +0.5978 |
| DE | HMNI, AVNI | 0.0354 | WSCP | +0.0068 |
| BD | LGEM, HMNI | 0.0321 | WSCP | +0.0851 |
| EF | AVNI, NVGI | 0.0268 | WSCDS | -0.4901 |
| BF | LGEM, NVGI | 0.0257 | WSCDS | -0.3569 |
| AE | DSHP, AVNI | 0.0225 | WSCP | +0.6394 |
| AD | DSHP, HMNI | 0.0207 | WSCDS | +0.2114 |
| AB | DSHP, LGEM | 0.0205 | WSCDS | +0.1658 |
| AF | DSHP, NVGI | 0.0141 | WSCP | -0.5784 |
| DF | HMNI, NVGI | 0.0119 | WSCP | -0.9793 |

## Notes

- Items are the forecast times with an official NHC forecast, at which the storm was a tropical or subtropical cyclone both then and at the verifying time (NHC's verification rule); the target is the final best track's maximum wind.
- Early models only (the interpolated versions available when the official forecast is written), as in NHC's consensus aids. OFCL, IVCN and HCCA are benchmarks, not systems.
- The paper reports HCCA against IVCN and other aids for 2015-2016; here they are compared on the 2023-2024 seasons. Track forecasts (positions) are not fused.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 3,272 test items: +1.6470 [-0.0096, +2.8903]: no gain shown. Best single system, chosen on training: HWFI (ASC), 13.6877; CFA's choice: WRCP of LGEM+HWFI+HMNI, 12.0407.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| OFCL | 3,272 | 11.4914 | -2.1963 [-3.4842, -0.5888] | -0.5493 [-1.2340, +0.2011] | no gain shown |
| IVCN | 3,272 | 11.5400 | -2.1477 [-3.1426, -0.9791] | -0.5007 [-1.3672, +0.4079] | no gain shown |
| HCCA | 3,177 | 11.4904 | -2.3292 [-3.4207, -1.1232] | -0.6082 [-1.4403, +0.2798] | no gain shown |

### Mean absolute error (kt) by lead time, own units, on the test items every benchmark covers

| Lead (h) | Items | OFCL | IVCN | HCCA | best single (HWFI) | CFA (WRCP of LGEM+HWFI+HMNI) |
|---|---|---|---|---|---|---|
| 24 | 1,032 | 8.31 | 8.47 | 7.88 | 9.89 | 8.81 |
| 48 | 787 | 11.51 | 11.67 | 11.11 | 13.35 | 11.66 |
| 72 | 589 | 12.93 | 12.84 | 12.05 | 14.92 | 12.96 |
| 96 | 443 | 14.24 | 14.17 | 15.00 | 17.26 | 15.06 |
| 120 | 326 | 15.89 | 15.81 | 18.06 | 20.72 | 17.98 |

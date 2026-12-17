# FCS-03: US unemployment one to four quarters ahead, 14 professional forecasters

Run 2026-12-14 20:09 (0.0 min). 560 rows. Measure: RMSE (lower is better). 14 ready-made scoring systems.

Paper to compare with: Capistran C., Timmermann A. (2009). Forecast combination with entry and exit of experts. Journal of Business & Economic Statistics 27(4), 428-440

## What was done, in order

1. **Split.** Time order: surveys 1990Q1 to 2018Q4 choose, 2019Q1 to 2026Q2 test (whole surveys drawn in the bootstrap): 454 training items and 106 test items.
2. **Score.** The forecasts of 14 professional forecasters (SPF), unemployment rate (%, quarterly mean); a missing answer (28% of them) is the mean of all who answered that survey. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of RMSE: 1.5768; 14 of 14 models beat it. Cognitive diversity of the 91 pairs, sorted: the knee is at pair 31 of 91; 13 candidates; kept (the best performers of the candidates): A = forecaster 411, B = forecaster 422, C = forecaster 428, D = forecaster 456, E = forecaster 463, F = forecaster 504. The best single model (forecaster 422) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 30 groups of items that belong together).

## Answer

- Best single model (chosen on training): **forecaster 422** (score form): training 0.5492, test **2.7440**.
- CFA's choice (chosen on training): **WSCP of BD** (forecaster 422, forecaster 456): training 0.5544, test **2.4808**.
- No skill on the test part (the training mean): 2.3540.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0551, +0.5240]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 2.0778 (forecaster 508), best combination 2.1458 (WSCDS of DEF).

On the test part, 339 of 342 combinations score better than the best single model, and 60 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 56 of 57 | 57 of 57 |
| Diversity strength | 56 of 57 | 57 of 57 |
| Performance | 56 of 57 | 57 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: the consensus (mean of all forecasters who answered), test RMSE | 2.3305 |
| Reproduced here: the consensus with a line fitted on the training surveys (bias-adjusted), test RMSE | 3.9799 |
| Ours: best single, chosen on training (test part) | 2.7440 |
| Ours: CFA's choice, chosen on training (test part) | 2.4808 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of forecaster 422 | 0.5492 | 2.7440 | [1.6761, 3.6807] | - |
| cfa | WSCP of forecaster 422, forecaster 456 | 0.5544 | 2.4808 | [1.4921, 3.2712] | [+0.0551, +0.5240] beat the best single model |
| type:ASC | ASC of forecaster 422, forecaster 456 | 0.5555 | 2.4695 | [1.4874, 3.2650] | [+0.0576, +0.5473] beat the best single model |
| type:ARC | ARC of forecaster 422, forecaster 456 | 0.7074 | 2.2410 | [1.1773, 3.0620] | [+0.0389, +1.2802] beat the best single model |
| type:WSCDS | WSCDS of forecaster 422, forecaster 456 | 0.5553 | 2.4716 | [1.4883, 3.2662] | [+0.0571, +0.5428] beat the best single model |
| type:WRCDS | WRCDS of forecaster 422, forecaster 456 | 0.7075 | 2.2407 | [1.1767, 3.0619] | [+0.0389, +1.2807] beat the best single model |
| type:WSCP | WSCP of forecaster 422, forecaster 456 | 0.5544 | 2.4808 | [1.4921, 3.2712] | [+0.0551, +0.5240] beat the best single model |
| type:WRCP | WRCP of forecaster 422, forecaster 456 | 0.7080 | 2.2395 | [1.1742, 3.0612] | [+0.0392, +1.2828] beat the best single model |
| k2 | WSCP of forecaster 422, forecaster 456 | 0.5544 | 2.4808 | [1.4921, 3.2712] | [+0.0551, +0.5240] beat the best single model |
| k3 | WSCP of forecaster 422, forecaster 456, forecaster 463 | 0.5589 | 2.3252 | [1.3216, 3.0664] | [+0.0792, +0.9473] beat the best single model |
| k4 | WSCP of forecaster 422, forecaster 428, forecaster 456, forecaster 463 | 0.5620 | 2.2929 | [1.2741, 3.0505] | [+0.0817, +1.0383] beat the best single model |
| k5 | WSCP of forecaster 422, forecaster 428, forecaster 456, forecaster 463, forecaster 504 | 0.5646 | 2.2355 | [1.1701, 3.0416] | [+0.0881, +1.2067] beat the best single model |
| k6 | WSCP of forecaster 411, forecaster 422, forecaster 428, forecaster 456, forecaster 463, forecaster 504 | 0.5684 | 2.2916 | [1.2636, 3.0407] | [+0.0809, +1.0078] beat the best single model |

## Every model

The RMSE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| forecaster 411 |  | 0.6087 | 0.7866 | 2.8910 | 2.2250 | yes | A | 0.0 |
| forecaster 421 |  | 0.7128 | 0.8829 | 2.2996 | 2.2576 | yes |  | 0.0 |
| forecaster 422 |  | 0.5492 | 0.7167 | 2.7440 | 2.2750 | yes | B | 0.0 |
| forecaster 426 |  | 0.6602 | 0.8389 | 2.7615 | 2.2921 | yes |  | 0.0 |
| forecaster 428 |  | 0.5955 | 0.7603 | 2.2236 | 2.2131 | yes | C | 0.0 |
| forecaster 429 |  | 0.5749 | 0.7477 | 2.2489 | 2.2283 | yes |  | 0.0 |
| forecaster 433 |  | 0.6309 | 0.8127 | 2.3104 | 2.2274 | yes |  | 0.0 |
| forecaster 456 |  | 0.5992 | 0.7419 | 2.2379 | 2.2040 | yes | D | 0.0 |
| forecaster 463 |  | 0.5928 | 0.7630 | 2.1540 | 2.2078 | yes | E | 0.0 |
| forecaster 484 |  | 0.7330 | 0.8888 | 2.6466 | 2.2890 | yes |  | 0.0 |
| forecaster 504 |  | 0.6042 | 0.7602 | 2.1915 | 2.1906 | yes | F | 0.0 |
| forecaster 508 |  | 0.6168 | 0.7899 | 2.0778 | 2.1547 | yes |  | 0.0 |
| forecaster 510 |  | 0.6567 | 0.7859 | 2.3016 | 2.3072 | yes |  | 0.0 |
| forecaster 518 |  | 0.6449 | 0.7950 | 2.3575 | 2.2750 | yes |  | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | forecaster 411, forecaster 422, forecaster 426, forecaster 428, forecaster 456, forecaster 463 | forecaster 422 (ASC): 1.3488 | WSCDS of forecaster 422+forecaster 456: 1.1534 | [+0.0840, +0.3440] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | forecaster 428, forecaster 463 | 0.0452 | WSCP | -0.0241 |
| BE | forecaster 422, forecaster 463 | 0.0448 | WSCP | -0.2167 |
| EF | forecaster 463, forecaster 504 | 0.0374 | WSCDS | +0.0072 |
| AE | forecaster 411, forecaster 463 | 0.0334 | WSCDS | -0.1266 |
| BD | forecaster 422, forecaster 456 | 0.0320 | WSCP | -0.2429 |
| CD | forecaster 428, forecaster 456 | 0.0310 | WSCDS | +0.0075 |
| CF | forecaster 428, forecaster 504 | 0.0273 | WSCDS | +0.0187 |
| DF | forecaster 456, forecaster 504 | 0.0269 | WSCDS | +0.0320 |
| AD | forecaster 411, forecaster 456 | 0.0231 | WSCDS | -0.2525 |
| BF | forecaster 422, forecaster 504 | 0.0224 | WSCP | -0.1280 |
| AC | forecaster 411, forecaster 428 | 0.0222 | WSCDS | -0.1817 |
| BC | forecaster 422, forecaster 428 | 0.0214 | WSCP | -0.2258 |
| DE | forecaster 456, forecaster 463 | 0.0202 | WSCDS | -0.0091 |
| AF | forecaster 411, forecaster 504 | 0.0166 | WSCDS | -0.0950 |
| AB | forecaster 411, forecaster 422 | 0.0149 | WSCDS | -0.0453 |

## Notes

- Realised values: first releases (Federal Reserve Bank of Philadelphia, real-time data set). Horizons 1 to 4 quarters after the survey quarter are pooled: 454 training items from 115 surveys, 106 test items from 30 surveys.
- The paper's numbers come from other years (1968-2004 surveys), so they are not repeated here.
- Every candidate, single or fused, gets CFA's last step for a number: a least-squares line from its scaled scores to the target, fitted on the training surveys. The test years include the 2020 shock, where lines fitted on calmer years shrink the forecasts the wrong way; the consensus with the same kind of line is therefore the like-for-like benchmark (below).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the survey's consensus

The consensus (the mean of every forecaster who answered a survey) is the usual benchmark of forecast combination.

| Test part | RMSE | Better than the consensus by (95% CI) | Verdict |
|---|---|---|---|
| The consensus | 2.3305 | - | - |
| The consensus with a line fitted on the training surveys | 3.9799 | -1.6494 [-1.8514, -1.5278] | worse than the consensus |
| CFA's choice (WSCP of forecaster 422+forecaster 456) | 2.4808 | -0.1503 [-0.3528, -0.0177] | worse than the consensus |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 106 test items: +0.3246 [+0.0358, +0.8316]: beat the best single model. Best single system, chosen on training: forecaster 422 (ASC), 2.7101; CFA's choice: WSCP of forecaster 422+forecaster 463, 2.3854.

| Against | Items | RMSE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| the consensus | 106 | 2.3305 | -0.3796 [-0.8159, -0.0763] | -0.0549 [-0.1283, +0.0366] | no gain shown |

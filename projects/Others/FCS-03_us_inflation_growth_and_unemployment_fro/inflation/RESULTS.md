# FCS-03: US inflation one to four quarters ahead, 13 professional forecasters

Run 2026-12-14 20:09 (0.0 min). 556 rows. Measure: RMSE (lower is better). 13 ready-made scoring systems.

Paper to compare with: Capistran C., Timmermann A. (2009). Forecast combination with entry and exit of experts. Journal of Business & Economic Statistics 27(4), 428-440

## What was done, in order

1. **Split.** Time order: surveys 1990Q1 to 2018Q4 choose, 2019Q1 to 2026Q2 test (whole surveys drawn in the bootstrap): 450 training items and 106 test items.
2. **Score.** The forecasts of 13 professional forecasters (SPF), GDP price index, annualised change (%); a missing answer (27% of them) is the mean of all who answered that survey. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of RMSE: 0.9834; 13 of 13 models beat it. Cognitive diversity of the 78 pairs, sorted: the knee is at pair 12 of 78; 9 candidates; kept (the best performers of the candidates): A = forecaster 421, B = forecaster 428, C = forecaster 456, D = forecaster 463, E = forecaster 508, F = forecaster 510. The best single model (forecaster 429) is **not** among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 30 groups of items that belong together).

## Answer

- Best single model (chosen on training): **forecaster 429** (score form): training 0.8778, test **2.7089**.
- CFA's choice (chosen on training): **ASC of ACDE** (forecaster 421, forecaster 456, forecaster 463, forecaster 508): training 0.8823, test **2.8035**.
- No skill on the test part (the training mean): 2.7971.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.2565, +0.1514]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 2.6767 (forecaster 429), best combination 2.7466 (WRCDS of AB).

On the test part, 0 of 342 combinations score better than the best single model, and 77 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: the consensus (mean of all forecasters who answered), test RMSE | 2.521 |
| Reproduced here: the consensus with a line fitted on the training surveys (bias-adjusted), test RMSE | 2.9253 |
| Ours: best single, chosen on training (test part) | 2.7089 |
| Ours: CFA's choice, chosen on training (test part) | 2.8035 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of forecaster 429 | 0.8778 | 2.7089 | [2.0623, 3.2945] | - |
| cfa | ASC of forecaster 421, forecaster 456, forecaster 463, forecaster 508 | 0.8823 | 2.8035 | [2.1572, 3.3683] | [-0.2565, +0.1514] no gain shown |
| type:ASC | ASC of forecaster 421, forecaster 456, forecaster 463, forecaster 508 | 0.8823 | 2.8035 | [2.1572, 3.3683] | [-0.2565, +0.1514] no gain shown |
| type:ARC | ARC of forecaster 456, forecaster 463, forecaster 508 | 0.9106 | 2.8143 | [2.1705, 3.3759] | [-0.2727, +0.1340] no gain shown |
| type:WSCDS | WSCDS of forecaster 421, forecaster 456, forecaster 463, forecaster 508 | 0.8825 | 2.8022 | [2.1580, 3.3694] | [-0.2582, +0.1498] no gain shown |
| type:WRCDS | WRCDS of forecaster 456, forecaster 508 | 0.9095 | 2.7961 | [2.1461, 3.3643] | [-0.2591, +0.1600] no gain shown |
| type:WSCP | WSCP of forecaster 421, forecaster 456, forecaster 463, forecaster 508 | 0.8823 | 2.8035 | [2.1570, 3.3684] | [-0.2567, +0.1514] no gain shown |
| type:WRCP | WRCP of forecaster 456, forecaster 463, forecaster 508 | 0.9107 | 2.8143 | [2.1704, 3.3757] | [-0.2726, +0.1340] no gain shown |
| k2 | ASC of forecaster 456, forecaster 508 | 0.8905 | 2.7964 | [2.1434, 3.3711] | [-0.2542, +0.1621] no gain shown |
| k3 | ASC of forecaster 456, forecaster 463, forecaster 508 | 0.8839 | 2.8114 | [2.1617, 3.3820] | [-0.2641, +0.1428] no gain shown |
| k4 | ASC of forecaster 421, forecaster 456, forecaster 463, forecaster 508 | 0.8823 | 2.8035 | [2.1572, 3.3683] | [-0.2565, +0.1514] no gain shown |
| k5 | WSCP of forecaster 421, forecaster 456, forecaster 463, forecaster 508, forecaster 510 | 0.8852 | 2.7904 | [2.1629, 3.3439] | [-0.2485, +0.1561] no gain shown |
| k6 | WSCP of forecaster 421, forecaster 428, forecaster 456, forecaster 463, forecaster 508, forecaster 510 | 0.8883 | 2.7816 | [2.1512, 3.3341] | [-0.2405, +0.1554] no gain shown |

## Every model

The RMSE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| forecaster 411 |  | 0.9250 | 0.9475 | 2.7565 | 2.7832 | yes |  | 0.0 |
| forecaster 421 |  | 0.9219 | 0.9444 | 2.7639 | 2.7596 | yes | A | 0.0 |
| forecaster 426 |  | 0.9560 | 0.9706 | 2.7558 | 2.7602 | yes |  | 0.0 |
| forecaster 428 |  | 0.9281 | 0.9421 | 2.7664 | 2.7553 | yes | B | 0.0 |
| forecaster 429 |  | 0.8778 | 0.9071 | 2.7089 | 2.6767 | yes |  | 0.0 |
| forecaster 433 |  | 0.9448 | 0.9665 | 2.8287 | 2.8024 | yes |  | 0.0 |
| forecaster 456 |  | 0.9023 | 0.9079 | 2.7809 | 2.8002 | yes | C | 0.0 |
| forecaster 463 |  | 0.9063 | 0.9365 | 2.8539 | 2.8456 | yes | D | 0.0 |
| forecaster 484 |  | 0.9476 | 0.9608 | 2.6950 | 2.7278 | yes |  | 0.0 |
| forecaster 504 |  | 0.9600 | 0.9648 | 2.7699 | 2.7510 | yes |  | 0.0 |
| forecaster 508 |  | 0.9143 | 0.9390 | 2.8487 | 2.7985 | yes | E | 0.0 |
| forecaster 510 |  | 0.9248 | 0.9509 | 2.7761 | 2.7728 | yes | F | 0.0 |
| forecaster 518 |  | 0.9290 | 0.9391 | 2.8200 | 2.8280 | yes |  | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | forecaster 421, forecaster 428, forecaster 456, forecaster 463, forecaster 508, forecaster 518 | forecaster 429 (ASC): 1.9022 | WSCP of forecaster 421+forecaster 463+forecaster 508+forecaster 518: 2.0375 | [-0.2913, +0.0455] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| EF | forecaster 508, forecaster 510 | 0.1990 | WSCDS | -0.0129 |
| CE | forecaster 456, forecaster 508 | 0.1663 | ASC | -0.0155 |
| BF | forecaster 428, forecaster 510 | 0.1509 | WSCDS | +0.0021 |
| AF | forecaster 421, forecaster 510 | 0.1459 | WSCP | -0.0028 |
| AC | forecaster 421, forecaster 456 | 0.1445 | WSCDS | -0.0081 |
| DE | forecaster 463, forecaster 508 | 0.1356 | WSCP | +0.0064 |
| AB | forecaster 421, forecaster 428 | 0.1156 | WSCDS | +0.0047 |
| AE | forecaster 421, forecaster 508 | 0.1084 | ASC | -0.0487 |
| BC | forecaster 428, forecaster 456 | 0.1071 | WSCP | -0.0010 |
| AD | forecaster 421, forecaster 463 | 0.1006 | WSCDS | -0.0558 |
| BD | forecaster 428, forecaster 463 | 0.0899 | WSCP | -0.0397 |
| BE | forecaster 428, forecaster 508 | 0.0687 | WSCDS | -0.0213 |
| DF | forecaster 463, forecaster 510 | 0.0647 | WSCP | -0.0372 |
| CF | forecaster 456, forecaster 510 | 0.0599 | WSCP | +0.0072 |
| CD | forecaster 456, forecaster 463 | 0.0487 | ASC | -0.0319 |

## Notes

- Realised values: first releases (Federal Reserve Bank of Philadelphia, real-time data set). Horizons 1 to 4 quarters after the survey quarter are pooled: 450 training items from 115 surveys, 106 test items from 30 surveys.
- The paper's numbers come from other years (1968-2004 surveys), so they are not repeated here.
- Every candidate, single or fused, gets CFA's last step for a number: a least-squares line from its scaled scores to the target, fitted on the training surveys. The test years include the 2020 shock, where lines fitted on calmer years shrink the forecasts the wrong way; the consensus with the same kind of line is therefore the like-for-like benchmark (below).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the survey's consensus

The consensus (the mean of every forecaster who answered a survey) is the usual benchmark of forecast combination.

| Test part | RMSE | Better than the consensus by (95% CI) | Verdict |
|---|---|---|---|
| The consensus | 2.5210 | - | - |
| The consensus with a line fitted on the training surveys | 2.9253 | -0.4043 [-0.5127, -0.2833] | worse than the consensus |
| CFA's choice (ASC of forecaster 421+forecaster 456+forecaster 463+forecaster 508) | 2.8035 | -0.2825 [-0.3617, -0.1870] | worse than the consensus |

## In the forecasts' own units (no fitted line)

In their own units, fewer than two systems beat the training mean on the training part, so CFA is not possible there. The best single system, chosen on training: forecaster 429 (ASC), test RMSE 2.6015.

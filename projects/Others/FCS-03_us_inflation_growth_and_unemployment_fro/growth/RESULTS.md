# FCS-03: US growth one to four quarters ahead, 14 professional forecasters

Run 2026-12-14 20:09 (0.0 min). 556 rows. Measure: RMSE (lower is better). 14 ready-made scoring systems.

Paper to compare with: Capistran C., Timmermann A. (2009). Forecast combination with entry and exit of experts. Journal of Business & Economic Statistics 27(4), 428-440

## What was done, in order

1. **Split.** Time order: surveys 1990Q1 to 2018Q4 choose, 2019Q1 to 2026Q2 test (whole surveys drawn in the bootstrap): 450 training items and 106 test items.
2. **Score.** The forecasts of 14 professional forecasters (SPF), real GDP, annualised change (%); a missing answer (27% of them) is the mean of all who answered that survey. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of RMSE: 1.9636; 14 of 14 models beat it. Cognitive diversity of the 91 pairs, sorted: the knee is at pair 20 of 91; 14 candidates; kept (the best performers of the candidates): A = forecaster 411, B = forecaster 429, C = forecaster 456, D = forecaster 484, E = forecaster 510, F = forecaster 518. The best single model (forecaster 510) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 30 groups of items that belong together).

## Answer

- Best single model (chosen on training): **forecaster 510** (score form): training 1.9003, test **9.3697**.
- CFA's choice (chosen on training): **WSCDS of CDE** (forecaster 456, forecaster 484, forecaster 510): training 1.8797, test **9.3353**.
- No skill on the test part (the training mean): 9.3983.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0357, +0.1381]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 9.1767 (forecaster 429), best combination 9.1541 (ASC of BC).

On the test part, 235 of 342 combinations score better than the best single model, and 32 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 43 of 57 | 36 of 57 |
| Diversity strength | 45 of 57 | 33 of 57 |
| Performance | 43 of 57 | 35 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: the consensus (mean of all forecasters who answered), test RMSE | 9.2018 |
| Reproduced here: the consensus with a line fitted on the training surveys (bias-adjusted), test RMSE | 9.2954 |
| Ours: best single, chosen on training (test part) | 9.3697 |
| Ours: CFA's choice, chosen on training (test part) | 9.3353 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of forecaster 510 | 1.9003 | 9.3697 | [5.0997, 12.4781] | - |
| cfa | WSCDS of forecaster 456, forecaster 484, forecaster 510 | 1.8797 | 9.3353 | [5.0477, 12.4899] | [-0.0357, +0.1381] no gain shown |
| type:ASC | ASC of forecaster 456, forecaster 484, forecaster 510 | 1.8801 | 9.3563 | [5.0792, 12.4914] | [-0.0341, +0.0773] no gain shown |
| type:ARC | ARC of forecaster 456, forecaster 484, forecaster 510 | 1.8826 | 9.3508 | [5.0849, 12.4724] | [-0.0259, +0.0646] no gain shown |
| type:WSCDS | WSCDS of forecaster 456, forecaster 484, forecaster 510 | 1.8797 | 9.3353 | [5.0477, 12.4899] | [-0.0357, +0.1381] no gain shown |
| type:WRCDS | WRCDS of forecaster 456, forecaster 484, forecaster 510 | 1.8840 | 9.3566 | [5.0963, 12.4735] | [-0.0287, +0.0500] no gain shown |
| type:WSCP | WSCP of forecaster 456, forecaster 484, forecaster 510 | 1.8801 | 9.3561 | [5.0792, 12.4911] | [-0.0338, +0.0773] no gain shown |
| type:WRCP | WRCP of forecaster 456, forecaster 484, forecaster 510 | 1.8827 | 9.3510 | [5.0850, 12.4729] | [-0.0262, +0.0649] no gain shown |
| k2 | WSCDS of forecaster 456, forecaster 510 | 1.8846 | 9.2767 | [4.9569, 12.4123] | [-0.0254, +0.3057] no gain shown |
| k3 | WSCDS of forecaster 456, forecaster 484, forecaster 510 | 1.8797 | 9.3353 | [5.0477, 12.4899] | [-0.0357, +0.1381] no gain shown |
| k4 | WSCDS of forecaster 411, forecaster 456, forecaster 484, forecaster 510 | 1.8840 | 9.3286 | [5.0382, 12.4925] | [-0.0517, +0.1938] no gain shown |
| k5 | WSCDS of forecaster 411, forecaster 456, forecaster 484, forecaster 510, forecaster 518 | 1.8912 | 9.3626 | [5.0803, 12.5115] | [-0.0595, +0.1036] no gain shown |
| k6 | WSCDS of forecaster 411, forecaster 429, forecaster 456, forecaster 484, forecaster 510, forecaster 518 | 1.8964 | 9.3015 | [5.0106, 12.4101] | [-0.0667, +0.3166] no gain shown |

## Every model

The RMSE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| forecaster 411 |  | 1.9324 | 1.9600 | 9.3426 | 9.3856 | yes | A | 0.0 |
| forecaster 421 |  | 1.9596 | 1.9612 | 9.3815 | 9.3844 | yes |  | 0.0 |
| forecaster 422 |  | 1.9427 | 1.9501 | 9.2842 | 9.3811 | yes |  | 0.0 |
| forecaster 426 |  | 1.9636 | 1.9621 | 9.4002 | 9.3934 | yes |  | 0.0 |
| forecaster 428 |  | 1.9533 | 1.9624 | 9.3178 | 9.3883 | yes |  | 0.0 |
| forecaster 429 |  | 1.9383 | 1.9621 | 9.1767 | 9.3867 | yes | B | 0.0 |
| forecaster 433 |  | 1.9488 | 1.9559 | 9.3662 | 9.3730 | yes |  | 0.0 |
| forecaster 456 |  | 1.9184 | 1.9119 | 9.2554 | 9.3483 | yes | C | 0.0 |
| forecaster 463 |  | 1.9560 | 1.9500 | 9.3284 | 9.3624 | yes |  | 0.0 |
| forecaster 484 |  | 1.9228 | 1.9224 | 9.4744 | 9.4065 | yes | D | 0.0 |
| forecaster 504 |  | 1.9401 | 1.9520 | 9.2420 | 9.3907 | yes |  | 0.0 |
| forecaster 508 |  | 1.9507 | 1.9619 | 9.3351 | 9.3806 | yes |  | 0.0 |
| forecaster 510 |  | 1.9003 | 1.9119 | 9.3697 | 9.3421 | yes | E | 0.0 |
| forecaster 518 |  | 1.9345 | 1.9304 | 9.4514 | 9.4025 | yes | F | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | forecaster 433, forecaster 456, forecaster 484, forecaster 504, forecaster 510, forecaster 518 | forecaster 510 (ASC): 4.1451 | ASC of forecaster 484+forecaster 504+forecaster 510: 4.1081 | [-0.0678, +0.1763] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | forecaster 456, forecaster 518 | 0.2608 | ARC | -0.0264 |
| CD | forecaster 456, forecaster 484 | 0.2378 | ARC | -0.0249 |
| EF | forecaster 510, forecaster 518 | 0.2159 | WSCDS | -0.0491 |
| AC | forecaster 411, forecaster 456 | 0.1947 | WSCDS | +0.0722 |
| DE | forecaster 484, forecaster 510 | 0.1937 | WSCDS | -0.0576 |
| AE | forecaster 411, forecaster 510 | 0.1472 | WSCDS | -0.0009 |
| BF | forecaster 429, forecaster 518 | 0.1346 | WSCDS | -0.1200 |
| BC | forecaster 429, forecaster 456 | 0.1325 | WSCDS | +0.0099 |
| BD | forecaster 429, forecaster 484 | 0.1128 | WSCDS | -0.1085 |
| CE | forecaster 456, forecaster 510 | 0.0895 | WSCDS | +0.0716 |
| BE | forecaster 429, forecaster 510 | 0.0849 | WSCDS | -0.0507 |
| AF | forecaster 411, forecaster 518 | 0.0738 | WSCP | -0.0553 |
| AB | forecaster 411, forecaster 429 | 0.0675 | WSCDS | -0.0460 |
| AD | forecaster 411, forecaster 484 | 0.0544 | WSCDS | -0.0687 |
| DF | forecaster 484, forecaster 518 | 0.0293 | WRCDS | -0.0037 |

## Notes

- Realised values: first releases (Federal Reserve Bank of Philadelphia, real-time data set). Horizons 1 to 4 quarters after the survey quarter are pooled: 450 training items from 115 surveys, 106 test items from 30 surveys.
- The paper's numbers come from other years (1968-2004 surveys), so they are not repeated here.
- Every candidate, single or fused, gets CFA's last step for a number: a least-squares line from its scaled scores to the target, fitted on the training surveys. The test years include the 2020 shock, where lines fitted on calmer years shrink the forecasts the wrong way; the consensus with the same kind of line is therefore the like-for-like benchmark (below).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the survey's consensus

The consensus (the mean of every forecaster who answered a survey) is the usual benchmark of forecast combination.

| Test part | RMSE | Better than the consensus by (95% CI) | Verdict |
|---|---|---|---|
| The consensus | 9.2018 | - | - |
| The consensus with a line fitted on the training surveys | 9.2954 | -0.0935 [-0.4791, +0.1192] | no gain shown |
| CFA's choice (WSCDS of forecaster 456+forecaster 484+forecaster 510) | 9.3353 | -0.1335 [-0.6555, +0.1277] | no gain shown |

## In the forecasts' own units (no fitted line)

In their own units, fewer than two systems beat the training mean on the training part, so CFA is not possible there. The best single system, chosen on training: forecaster 456 (ASC), test RMSE 9.2466.

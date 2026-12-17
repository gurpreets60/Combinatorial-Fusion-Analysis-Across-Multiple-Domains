# MFG-07: Steel-plant energy consumption

Run 2026-12-13 07:13 (1.55 min). 35,040 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Sathishkumar V E, Shin C., Cho Y. (2021). Efficient energy consumption prediction model for a data analytic-enabled industry building in a smart city. Building Research & Information 49(1), 127-143

## What was done, in order

1. **Split.** One random split (seed 0): 28,032 training items and 7,008 test items (9 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 33.5054; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 1.1074, test **0.9435**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.9514, test **0.8395**.
- No skill on the test part (the training mean): 33.1968.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0706, +0.1360]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9435 (neural network (MLP)), best combination 0.8373 (WSCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.8395; difference [+0.0706, +0.1360]: beat the best single model.

On the test part, 3 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Sathishkumar et al. 2021 (abstract): CUBIST best of five models; its errors could not be checked | not checked |
| Reproduced here: our XGBoost with CO2 among the inputs (as in the paper), 5 random 80/20 splits: RMSE | RMSE 1.1107 (sd 0.0383) |
| Ours: best single, chosen on training (test part) | 0.9435 |
| Ours: CFA's choice, chosen on training (test part) | 0.8395 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 1.1074 | 0.9435 | [0.8239, 1.0708] | - |
| cfa | WSCP of xgb, mlp | 0.9514 | 0.8395 | [0.7331, 0.9526] | [+0.0706, +0.1360] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9514 | 0.8398 | [0.7333, 0.9528] | [+0.0701, +0.1359] beat the best single model |
| type:ARC | ARC of ridge, svr, mlp | 15.3636 | 15.1575 | [14.8791, 15.4543] | [-14.5291, -13.9261] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9516 | 0.8373 | [0.7297, 0.9512] | [+0.0747, +0.1364] beat the best single model |
| type:WRCDS | WRCDS of ridge, svr, mlp | 15.3982 | 15.1969 | [14.9192, 15.4855] | [-14.5631, -13.9728] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.9514 | 0.8395 | [0.7331, 0.9526] | [+0.0706, +0.1360] beat the best single model |
| type:WRCP | WRCP of ridge, knn, svr, xgb, mlp | 15.8877 | 15.6497 | [15.3693, 15.9551] | [-15.0145, -14.4287] worse than the best single model |
| k2 | WSCP of xgb, mlp | 0.9514 | 0.8395 | [0.7331, 0.9526] | [+0.0706, +0.1360] beat the best single model |
| k3 | WSCP of svr, xgb, mlp | 1.0759 | 0.9600 | [0.8597, 1.0629] | [-0.0576, +0.0183] no gain shown |
| k4 | WSCP of ridge, svr, xgb, mlp | 1.2482 | 1.1495 | [1.0619, 1.2366] | [-0.2661, -0.1550] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 1.4612 | 1.3596 | [1.2774, 1.4441] | [-0.4891, -0.3517] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 9.5182 | 17.7512 | 9.4554 | 17.5179 | yes | A | 1.0 |
| nearest neighbours | neighbours | 5.8254 | 17.1164 | 5.5058 | 16.8479 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 2.8069 | 16.9091 | 2.7963 | 16.9467 | yes | C | 57.2 |
| XGBoost | boosted trees | 1.1188 | 16.7261 | 1.0324 | 16.4487 | yes | D | 6.4 |
| neural network (MLP) | neural network | 1.1074 | 16.7408 | 0.9435 | 16.2657 | yes | E | 27.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | mlp (ASC): 0.3851 | WSCDS of xgb+mlp: 0.3418 | [+0.0335, +0.0526] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ridge, mlp | 0.1061 | WSCP | -0.5528 |
| AD | ridge, xgb | 0.0972 | WSCP | -0.4565 |
| AB | ridge, knn | 0.0873 | WSCP | -0.7594 |
| CE | svr, mlp | 0.0649 | WSCP | -0.2595 |
| BC | knn, svr | 0.0564 | WSCP | -0.4618 |
| CD | svr, xgb | 0.0550 | WSCP | -0.1701 |
| AC | ridge, svr | 0.0543 | WSCP | -0.8851 |
| BE | knn, mlp | 0.0300 | WSCP | -0.4370 |
| BD | knn, xgb | 0.0263 | WSCP | -0.3894 |
| DE | xgb, mlp | 0.0100 | WSCP | +0.1039 |

## Notes

- The paper keeps CO2 among the inputs; the reproduction line shows how much it gives away.
- 35,040 rows: one split (random quarter-hours; neighbouring quarter-hours are alike).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

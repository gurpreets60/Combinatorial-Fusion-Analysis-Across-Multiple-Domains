# ENR-03: Appliance energy use in a house

Run 2026-12-13 07:21 (1.28 min). 19,735 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Candanedo L.M., Feldheim V., Deramaix D. (2017). Data driven prediction models of energy use of appliances in a low-energy house. Energy and Buildings 140, 81-97

## What was done, in order

1. **Split.** The paper's own 75/25 split (testing.csv in the authors' repository): 14,803 training items and 4,932 test items (28 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 102.8245; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 71.3527, test **69.3348**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 71.8708, test **71.1222**.
- No skill on the test part (the training mean): 101.6117.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-2.7005, -0.8543]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 69.3348 (XGBoost), best combination 71.1222 (WSCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 71.1222; difference [-2.7005, -0.8543]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Candanedo et al. 2017, test set, from the comments in the authors' published code: GBM RMSE | 66.65 |
| ... GBM R2 | 0.57 |
| ... random forest RMSE | 68.48 |
| ... random forest R2 | 0.54 |
| ... random forest MAE | 31.85 |
| ... SVM (radial) RMSE | 70.74 |
| ... SVM (radial) R2 | 0.5152 |
| ... SVM (radial) MAE | 31.36 |
| ... linear model RMSE | 93.18 |
| ... linear model R2 | 0.16 |
| ... linear model MAE | 51.97 |
| Reproduced here: our rf, the paper's split | RMSE 69.0625 (sd 0.0000), R2 0.5380 (sd 0.0000), MAE 31.9065 (sd 0.0000) |
| Reproduced here: our svr, the paper's split | RMSE 82.7817 (sd 0.0000), R2 0.3362 (sd 0.0000), MAE 45.1397 (sd 0.0000) |
| Reproduced here: our ridge, the paper's split | RMSE 93.2189 (sd 0.0000), R2 0.1582 (sd 0.0000), MAE 51.9786 (sd 0.0000) |
| Reproduced here: our xgb, the paper's split | RMSE 69.5908 (sd 0.0000), R2 0.5309 (sd 0.0000), MAE 33.8313 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 69.3348 |
| Ours: CFA's choice, chosen on training (test part) | 71.1222 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 71.3527 | 69.3348 | [65.0155, 73.9329] | - |
| cfa | WSCDS of xgb, mlp | 71.8708 | 71.1222 | [66.6059, 75.6031] | [-2.7005, -0.8543] worse than the best single model |
| type:ASC | ASC of xgb, mlp | 71.9614 | 71.2704 | [66.7433, 75.7404] | [-2.8834, -0.9696] worse than the best single model |
| type:ARC | ARC of knn, xgb, mlp | 83.3306 | 82.7461 | [77.9541, 87.8185] | [-15.8726, -11.1580] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 71.8708 | 71.1222 | [66.6059, 75.6031] | [-2.7005, -0.8543] worse than the best single model |
| type:WRCDS | WRCDS of knn, xgb, mlp | 83.3545 | 82.7798 | [77.9889, 87.8551] | [-15.9080, -11.1898] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 71.8805 | 71.1381 | [66.6206, 75.6178] | [-2.7202, -0.8666] worse than the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 83.3587 | 82.7729 | [77.9801, 87.8504] | [-15.9008, -11.1812] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 71.8708 | 71.1222 | [66.6059, 75.6031] | [-2.7005, -0.8543] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 72.5438 | 71.9216 | [67.4455, 76.4688] | [-3.7061, -1.4180] worse than the best single model |
| k4 | WSCP of knn, svr, xgb, mlp | 73.8364 | 73.7433 | [69.3697, 78.3636] | [-5.6861, -3.0437] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 75.2828 | 75.1629 | [70.5251, 79.8996] | [-7.2872, -4.3403] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 93.4422 | 94.9986 | 93.2044 | 94.5395 | yes | A | 0.7 |
| nearest neighbours | neighbours | 77.0562 | 85.3697 | 75.8445 | 83.8927 | yes | B | 0.2 |
| SVR (RBF kernel) | kernel | 82.1689 | 88.1748 | 82.7333 | 87.7635 | yes | C | 57.6 |
| XGBoost | boosted trees | 71.3527 | 84.0351 | 69.3348 | 83.0574 | yes | D | 3.6 |
| neural network (MLP) | neural network | 76.2111 | 85.5927 | 77.1077 | 85.7388 | yes | E | 13.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.5343 | WSCP of xgb+mlp: 0.5118 | [-0.0347, -0.0104] worse than the best single model |
| MAE | knn, svr, xgb, mlp | xgb (ASC): 34.1314 | WSCP of xgb+mlp: 34.5766 | [-0.8520, -0.0388] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.1529 | WSCP | -8.1071 |
| AB | ridge, knn | 0.1421 | WSCP | -4.5955 |
| AE | ridge, mlp | 0.1372 | WSCP | -4.6565 |
| CD | svr, xgb | 0.1344 | WSCP | -4.7965 |
| BC | knn, svr | 0.1225 | WSCP | -1.8181 |
| CE | svr, mlp | 0.1187 | WSCP | -1.5973 |
| BE | knn, mlp | 0.0289 | WSCP | +0.6837 |
| AC | ridge, svr | 0.0246 | WSCP | -2.4661 |
| DE | xgb, mlp | 0.0222 | WSCDS | -1.7874 |
| BD | knn, xgb | 0.0210 | WSCP | -1.8031 |

## Notes

- Source of the published numbers: 'Data driven models.R' in github.com/LuisM78/Appliances-energy-prediction-data (comments after each test command).
- Neighbouring ten-minute readings are alike and the paper's split is random, so test readings have close neighbours in training.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

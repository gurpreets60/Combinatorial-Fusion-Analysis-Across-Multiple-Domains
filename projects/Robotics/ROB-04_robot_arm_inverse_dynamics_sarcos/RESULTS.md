# ROB-04: Robot-arm inverse dynamics (SARCOS)

Run 2026-12-13 06:37 (2.31 min). 48,933 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Vijayakumar S., D'Souza A., Schaal S. (2005). Incremental online learning in high dimensions. Neural Computation 17(12), 2602-2634; results as tabulated by Rasmussen C.E., Williams C.K.I. (2006), Gaussian Processes for Machine Learning, MIT Press, Table 2.1

## What was done, in order

1. **Split.** The data set's official split (44,484 training, 4,449 test samples): 44,484 training items and 4,449 test items (21 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 20.4646; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 2.3925, test **2.0685**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 2.4232, test **1.9286**.
- No skill on the test part (the training mean): 20.3514.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.1030, +0.1800]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9792 (nearest neighbours), best combination 1.1170 (WSCDS of BE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 1.9286; difference [+0.1030, +0.1800]: beat the best single model.

On the test part, 29 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 8 of 26 | 0 of 26 |
| Diversity strength | 8 of 26 | 0 of 26 |
| Performance | 13 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Rasmussen & Williams 2006, Table 2.1, standardized MSE: linear regression | 0.075 |
| ... rigid-body dynamics model | 0.104 |
| ... LWPR (Vijayakumar et al.) | 0.04 |
| ... Gaussian process | 0.011 |
| Reproduced here: our ordinary least squares on the official split: standardized MSE | 0.0751 |
| Ours: best single, chosen on training (test part) | 2.0685 |
| Ours: CFA's choice, chosen on training (test part) | 1.9286 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 2.3925 | 2.0685 | [1.9810, 2.1644] | - |
| cfa | WSCP of xgb, mlp | 2.4232 | 1.9286 | [1.8525, 2.0068] | [+0.1030, +0.1800] beat the best single model |
| type:ASC | ASC of xgb, mlp | 2.4455 | 1.9293 | [1.8521, 2.0062] | [+0.0986, +0.1828] beat the best single model |
| type:ARC | ARC of xgb, mlp | 7.4908 | 7.3212 | [6.7260, 7.8533] | [-5.7764, -4.6771] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 2.4523 | 1.9299 | [1.8530, 2.0066] | [+0.0968, +0.1831] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 7.4891 | 7.3209 | [6.7255, 7.8527] | [-5.7760, -4.6768] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 2.4232 | 1.9286 | [1.8525, 2.0068] | [+0.1030, +0.1800] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 7.4977 | 7.3229 | [6.7285, 7.8567] | [-5.7780, -4.6786] worse than the best single model |
| k2 | WSCP of xgb, mlp | 2.4232 | 1.9286 | [1.8525, 2.0068] | [+0.1030, +0.1800] beat the best single model |
| k3 | WSCP of knn, xgb, mlp | 2.4893 | 1.4634 | [1.4059, 1.5219] | [+0.5616, +0.6561] beat the best single model |
| k4 | WSCP of knn, svr, xgb, mlp | 2.5411 | 1.7080 | [1.6400, 1.7816] | [+0.3194, +0.4008] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 2.6934 | 1.9573 | [1.8780, 2.0400] | [+0.0659, +0.1592] beat the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 5.7297 | 8.7211 | 5.6845 | 8.6204 | yes | A | 1.8 |
| nearest neighbours | neighbours | 3.6785 | 7.8559 | 0.9792 | 7.2847 | yes | B | 0.6 |
| SVR (RBF kernel) | kernel | 3.3643 | 7.7352 | 3.1840 | 7.5996 | yes | C | 73.2 |
| XGBoost | boosted trees | 2.8661 | 7.6212 | 2.0962 | 7.3773 | yes | D | 6.9 |
| neural network (MLP) | neural network | 2.3925 | 7.4807 | 2.0685 | 7.3467 | yes | E | 54.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | mlp (ASC): 0.9897 | WSCP of xgb+mlp: 0.9910 | [+0.0009, +0.0018] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, knn | 0.0433 | WSCP | -1.4010 |
| AD | ridge, xgb | 0.0371 | WSCP | -0.8147 |
| AE | ridge, mlp | 0.0327 | WSCP | -0.6761 |
| AC | ridge, svr | 0.0238 | WSCP | -0.4420 |
| BC | knn, svr | 0.0209 | WSCP | -0.7388 |
| CD | svr, xgb | 0.0149 | WSCP | -0.2521 |
| BE | knn, mlp | 0.0134 | WSCP | -0.3652 |
| CE | svr, mlp | 0.0091 | WSCP | -0.2762 |
| DE | xgb, mlp | 0.0083 | WSCP | +0.1398 |
| BD | knn, xgb | 0.0063 | WSCP | -0.3031 |

## Notes

- Standardized MSE = 1 - R2 on the test part; the R2 run below gives the comparison with the table.
- 44,484 training rows: the SVR is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

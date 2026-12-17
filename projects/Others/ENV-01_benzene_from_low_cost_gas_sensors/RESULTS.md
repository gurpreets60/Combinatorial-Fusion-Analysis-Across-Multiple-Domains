# ENV-01: Benzene from low-cost gas sensors

Run 2026-12-13 07:21 (0.38 min). 8,991 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: De Vito S., Massera E., Piga M., Martinotto L., Di Francia G. (2008). On field calibration of an electronic nose for benzene estimation in an urban pollution monitoring scenario. Sensors and Actuators B: Chemical 129(2), 750-757

## What was done, in order

1. **Split.** Time-ordered: the first 80% of hours for training, the last 20% for testing: 7,193 training items and 1,798 test items (9 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 5.6865; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.1465, test **0.2746**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.1194, test **0.2258**.
- No skill on the test part (the training median): 5.2974.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0403, +0.0582]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.2048 (neural network (MLP)), best combination 0.1731 (WSCP of ADE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.2258; difference [+0.0403, +0.0582]: beat the best single model.

On the test part, 12 of 156 combinations score better than the best single model, and 12 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 10 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| De Vito et al. 2008: neural-network calibration errors; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.2746 |
| Ours: CFA's choice, chosen on training (test part) | 0.2258 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.1465 | 0.2746 | [0.2580, 0.2911] | - |
| cfa | WSCDS of xgb, mlp | 0.1194 | 0.2258 | [0.2166, 0.2346] | [+0.0403, +0.0582] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.1194 | 0.2242 | [0.2154, 0.2327] | [+0.0415, +0.0603] beat the best single model |
| type:ARC | ARC of ridge, svr, xgb, mlp | 1.8651 | 1.5428 | [1.4816, 1.5991] | [-1.3219, -1.2102] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.1194 | 0.2258 | [0.2166, 0.2346] | [+0.0403, +0.0582] beat the best single model |
| type:WRCDS | WRCDS of ridge, xgb, mlp | 1.8649 | 1.6331 | [1.5703, 1.6914] | [-1.4121, -1.2995] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.1194 | 0.2247 | [0.2158, 0.2333] | [+0.0411, +0.0596] beat the best single model |
| type:WRCP | WRCP of ridge, knn, svr, xgb, mlp | 1.8675 | 1.6073 | [1.5432, 1.6645] | [-1.3860, -1.2740] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.1194 | 0.2258 | [0.2166, 0.2346] | [+0.0403, +0.0582] beat the best single model |
| k3 | WSCP of svr, xgb, mlp | 0.1329 | 0.3021 | [0.2916, 0.3114] | [-0.0402, -0.0136] worse than the best single model |
| k4 | WSCP of ridge, svr, xgb, mlp | 0.1496 | 0.1926 | [0.1839, 0.2010] | [+0.0702, +0.0939] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.1674 | 0.2542 | [0.2439, 0.2648] | [+0.0089, +0.0320] beat the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.8244 | 1.9116 | 1.2991 | 1.8766 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6541 | 1.9441 | 1.1503 | 2.1082 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 0.3096 | 1.8850 | 0.6527 | 1.5372 | yes | C | 0.6 |
| XGBoost | boosted trees | 0.1465 | 1.8689 | 0.2746 | 1.6815 | yes | D | 1.5 |
| neural network (MLP) | neural network | 0.1509 | 1.8690 | 0.2048 | 1.5988 | yes | E | 19.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.4476 | WSCP of xgb+mlp: 0.3008 | [+0.1151, +0.1791] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.1617 | WSCP | -0.0391 |
| AE | ridge, mlp | 0.1543 | WSCP | -0.0035 |
| AB | ridge, knn | 0.1247 | WSCP | +0.4624 |
| AC | ridge, svr | 0.1068 | WSCP | +0.3488 |
| CD | svr, xgb | 0.0577 | WSCP | -0.1054 |
| CE | svr, mlp | 0.0501 | WSCP | -0.1402 |
| BD | knn, xgb | 0.0391 | WSCP | -0.1535 |
| BE | knn, mlp | 0.0318 | WSCP | -0.1690 |
| BC | knn, svr | 0.0191 | WSCP | -0.0986 |
| DE | xgb, mlp | 0.0079 | WSCDS | -0.0209 |

## Notes

- Missing readings are coded -200 in the file; hours without a reference benzene reading are dropped.
- Time-ordered split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

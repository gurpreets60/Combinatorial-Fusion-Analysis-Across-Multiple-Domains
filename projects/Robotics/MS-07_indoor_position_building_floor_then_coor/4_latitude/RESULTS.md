# MS-07: Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 4 of 4: latitude (m)

Run 2026-12-13 08:08 (0.04 min). 21,048 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four months later by other users, as the test part); the same test part in every step: 19,937 training items and 1,111 test items (528 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 55.5619; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (nearest neighbours) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **nearest neighbours** (score form): training 2.8882, test **7.2038**.
- CFA's choice (chosen on training): **WSCP of BE** (nearest neighbours, neural network (MLP)): training 2.8602, test **8.1414**.
- No skill on the test part (the training median): 72.8827.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-1.3215, -0.5486]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 7.2038 (nearest neighbours), best combination 6.9594 (WSCP of BD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+mlp, test 8.1414; difference [-1.3215, -0.5486]: worse than the best single model.

On the test part, 3 of 156 combinations score better than the best single model, and 5 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of knn | 2.8882 | 7.2038 | [6.5628, 7.8514] | - |
| cfa | WSCP of knn, mlp | 2.8602 | 8.1414 | [7.5582, 8.7428] | [-1.3215, -0.5486] worse than the best single model |
| type:ASC | ASC of knn, mlp | 2.8947 | 8.3916 | [7.8012, 9.0053] | [-1.6218, -0.7303] worse than the best single model |
| type:ARC | ARC of knn, xgb, mlp | 10.3940 | 13.5030 | [12.9251, 14.1139] | [-6.9844, -5.6504] worse than the best single model |
| type:WSCDS | WSCDS of knn, mlp | 2.9552 | 8.7559 | [8.1576, 9.3894] | [-2.0548, -1.0223] worse than the best single model |
| type:WRCDS | WRCDS of knn, xgb, mlp | 10.3959 | 13.3405 | [12.7751, 13.9329] | [-6.8059, -5.5030] worse than the best single model |
| type:WSCP | WSCP of knn, mlp | 2.8602 | 8.1414 | [7.5582, 8.7428] | [-1.3215, -0.5486] worse than the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 10.4162 | 13.5408 | [12.9556, 14.1538] | [-7.0559, -5.6645] worse than the best single model |
| k2 | WSCP of knn, mlp | 2.8602 | 8.1414 | [7.5582, 8.7428] | [-1.3215, -0.5486] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 2.9728 | 7.4569 | [6.9931, 7.9853] | [-0.6698, +0.1647] no gain shown |
| k4 | WSCP of ridge, knn, xgb, mlp | 3.2520 | 7.9129 | [7.4232, 8.4346] | [-1.1634, -0.2262] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 3.4825 | 9.2321 | [8.6478, 9.8192] | [-2.5411, -1.4444] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 8.3872 | 13.0149 | 17.3541 | 21.8734 | yes | A | 20.5 |
| nearest neighbours | neighbours | 2.8882 | 10.5499 | 7.2038 | 13.9479 | yes | B | 0.1 |
| SVR (RBF kernel) | kernel | 7.7007 | 12.7066 | 29.3229 | 32.9607 | yes | C | 55.6 |
| XGBoost | boosted trees | 4.2927 | 10.9060 | 8.9284 | 14.5099 | yes | D | 23.8 |
| neural network (MLP) | neural network | 3.6339 | 10.6764 | 11.6284 | 16.0730 | yes | E | 8.8 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | xgb, mlp | 0.0886 | WSCDS | -0.0515 |
| BE | knn, mlp | 0.0786 | WSCP | -0.9375 |
| AE | ridge, mlp | 0.0671 | WSCP | -0.3408 |
| BC | knn, svr | 0.0658 | WSCP | -2.9786 |
| CD | svr, xgb | 0.0601 | WSCP | -4.5474 |
| CE | svr, mlp | 0.0581 | WSCP | -3.1396 |
| AB | ridge, knn | 0.0485 | WSCP | -0.6940 |
| AD | ridge, xgb | 0.0396 | WSCP | -1.1025 |
| AC | ridge, svr | 0.0227 | WSCDS | -4.2269 |
| BD | knn, xgb | 0.0222 | WSCP | +0.2444 |

## In the chain

Step 4 of 4. Scores passed on from earlier steps: 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2, 2_floor score (CFA): floor 0, 2_floor score (CFA): floor 1, 2_floor score (CFA): floor 2, 2_floor score (CFA): floor 3, 2_floor score (CFA): floor 4.

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCP of knn+mlp | 8.1414 |
| best single passed on, best single here | nearest neighbours (ASC) | 7.1503 |

Difference (+ = the CFA chain better), 95% interval [-1.3832, -0.5996]: **worse than the best single model**.

## Notes

- Step 4 of a 4-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2, 2_floor score (CFA): floor 0, 2_floor score (CFA): floor 1, 2_floor score (CFA): floor 2, 2_floor score (CFA): floor 3, 2_floor score (CFA): floor 4. On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- 1-nearest neighbour on the official split (our run of the paper's baseline): building 0.9964, floor 0.8857, both 0.8857, mean position error 10.08 m. ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).
- Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.
- Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

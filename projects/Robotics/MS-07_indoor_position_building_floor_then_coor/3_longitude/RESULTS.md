# MS-07: Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 3 of 4: longitude (m)

Run 2026-12-13 08:08 (0.04 min). 21,048 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four months later by other users, as the test part); the same test part in every step: 19,937 training items and 1,111 test items (528 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 107.1753; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (nearest neighbours) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **nearest neighbours** (score form): training 3.4142, test **7.9237**.
- CFA's choice (chosen on training): **WSCP of BD** (nearest neighbours, XGBoost): training 3.4130, test **8.8086**.
- No skill on the test part (the training median): 139.5036.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-1.3954, -0.3816]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 7.9237 (nearest neighbours), best combination 8.4701 (WSCP of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb, test 8.8086; difference [-1.3954, -0.3816]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of knn | 3.4142 | 7.9237 | [7.0600, 8.8180] | - |
| cfa | WSCP of knn, xgb | 3.4130 | 8.8086 | [8.1821, 9.4575] | [-1.3954, -0.3816] worse than the best single model |
| type:ASC | ASC of knn, xgb | 3.4547 | 9.0398 | [8.4215, 9.6925] | [-1.6818, -0.5556] worse than the best single model |
| type:ARC | ARC of ridge, knn, svr, xgb, mlp | 23.0321 | 35.2423 | [34.0633, 36.4727] | [-28.6036, -25.8853] worse than the best single model |
| type:WSCDS | WSCDS of knn, xgb | 3.4429 | 8.9777 | [8.3652, 9.6324] | [-1.6058, -0.5094] worse than the best single model |
| type:WRCDS | WRCDS of ridge, knn, svr, xgb, mlp | 23.0380 | 35.1855 | [34.0003, 36.4053] | [-28.5794, -25.8030] worse than the best single model |
| type:WSCP | WSCP of knn, xgb | 3.4130 | 8.8086 | [8.1821, 9.4575] | [-1.3954, -0.3816] worse than the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 23.1926 | 25.9949 | [25.0576, 26.8895] | [-19.1669, -16.9940] worse than the best single model |
| k2 | WSCP of knn, xgb | 3.4130 | 8.8086 | [8.1821, 9.4575] | [-1.3954, -0.3816] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 3.4964 | 8.4701 | [7.8562, 9.1045] | [-1.0863, +0.0479] no gain shown |
| k4 | WSCP of ridge, knn, xgb, mlp | 3.7674 | 9.0095 | [8.3634, 9.6786] | [-1.6993, -0.4526] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 4.0932 | 11.5086 | [10.7815, 12.2202] | [-4.3206, -2.7903] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 10.2428 | 25.9076 | 24.6880 | 42.1903 | yes | A | 21.5 |
| nearest neighbours | neighbours | 3.4142 | 23.4146 | 7.9237 | 23.8275 | yes | B | 0.1 |
| SVR (RBF kernel) | kernel | 10.9573 | 25.9431 | 58.4258 | 67.6180 | yes | C | 32.1 |
| XGBoost | boosted trees | 4.2050 | 23.5586 | 12.0009 | 27.8878 | yes | D | 15.8 |
| neural network (MLP) | neural network | 4.9950 | 23.6494 | 16.8640 | 31.1183 | yes | E | 9.1 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, knn | 0.1341 | WSCP | -1.1762 |
| AD | ridge, xgb | 0.1284 | WSCP | -0.7875 |
| BC | knn, svr | 0.1036 | WSCP | -6.4897 |
| CD | svr, xgb | 0.0980 | WSCP | -7.3281 |
| BE | knn, mlp | 0.0698 | WSCP | -1.7580 |
| AE | ridge, mlp | 0.0652 | WSCP | +0.9933 |
| DE | xgb, mlp | 0.0643 | WSCDS | +1.7053 |
| CE | svr, mlp | 0.0404 | WSCP | -4.5483 |
| AC | ridge, svr | 0.0365 | WSCDS | -12.8977 |
| BD | knn, xgb | 0.0064 | WSCP | -0.8850 |

## In the chain

Step 3 of 4. Scores passed on from earlier steps: 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2, 2_floor score (CFA): floor 0, 2_floor score (CFA): floor 1, 2_floor score (CFA): floor 2, 2_floor score (CFA): floor 3, 2_floor score (CFA): floor 4.

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCP of knn+xgb | 8.8086 |
| best single passed on, best single here | nearest neighbours (ASC) | 7.8926 |

Difference (+ = the CFA chain better), 95% interval [-1.4269, -0.3797]: **worse than the best single model**.

## Notes

- Step 3 of a 4-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2, 2_floor score (CFA): floor 0, 2_floor score (CFA): floor 1, 2_floor score (CFA): floor 2, 2_floor score (CFA): floor 3, 2_floor score (CFA): floor 4. On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- 1-nearest neighbour on the official split (our run of the paper's baseline): building 0.9964, floor 0.8857, both 0.8857, mean position error 10.08 m. ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).
- Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.
- Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

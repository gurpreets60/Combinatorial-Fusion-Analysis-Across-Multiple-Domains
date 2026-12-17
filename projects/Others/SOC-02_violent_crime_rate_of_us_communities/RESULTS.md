# SOC-02: Violent crime rate of US communities

Run 2026-12-13 07:19 (1.19 min). 1,994 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Redmond M., Baveja A. (2002). A data-driven software tool for enabling cooperative information sharing among police departments. European Journal of Operational Research 141(3), 660-678

## What was done, in order

1. **Split.** One random split (seed 0): 1,595 training items and 399 test items (122 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.2301; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.1328, test **0.1463**.
- CFA's choice (chosen on training): **WSCP of AD** (ridge regression, XGBoost): training 0.1312, test **0.1416**.
- No skill on the test part (the training mean): 0.2439.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0009, +0.0082]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.1414 (neural network (MLP)), best combination 0.1380 (WSCDS of ACE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0039** (sd 0.0021); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.15, p = 0.010: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+xgb, test 0.1416; difference [+0.0009, +0.0082]: beat the best single model.

On the test part, 70 of 156 combinations score better than the best single model, and 51 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 23 of 26 | 0 of 26 |
| Diversity strength | 24 of 26 | 0 of 26 |
| Performance | 23 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.1463 (xgb (ASC)) | mean 0.1382, range 0.1222 to 0.1540 |
| CFA's choice, test | 0.1416 (WSCP of ridge+xgb) | mean 0.1343, range 0.1200 to 0.1461 |
| CFA minus best single | +0.0047, 95% CI [+0.0009, +0.0082] | mean +0.0039, sd 0.0021, range +0.0011 to +0.0079 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.15, p = 0.010: beat the best single model |

Between splits the best single model's test RMSE moved over 0.0318 and the difference over 0.0068 (one split's 95% interval is 0.0083 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.1463 | yes | WSCP of ridge+xgb | 0.1416 | +0.0047 [+0.0009, +0.0082] | beat the best single model | 6 of 10 | 45% |
| 1 | ridge (ASC): 0.1423 | yes | WSCDS of ridge+svr+xgb+mlp | 0.1375 | +0.0048 [+0.0007, +0.0090] | beat the best single model | 9 of 10 | 50% |
| 2 | mlp (ASC): 0.1384 | yes | WSCDS of ridge+svr+xgb+mlp | 0.1325 | +0.0060 [+0.0022, +0.0097] | beat the best single model | 6 of 10 | 50% |
| 3 | xgb (ASC): 0.1396 | yes | WSCP of ridge+svr+xgb+mlp | 0.1353 | +0.0043 [-0.0001, +0.0088] | no gain shown | 7 of 10 | 44% |
| 4 | xgb (ASC): 0.1279 | no | WSCP of ridge+svr+mlp | 0.1243 | +0.0036 [-0.0017, +0.0091] | no gain shown | 3 of 10 | 36% |
| 5 | xgb (ASC): 0.1540 | yes | WSCP of ridge+xgb | 0.1461 | +0.0079 [+0.0039, +0.0118] | beat the best single model | 2 of 10 | 50% |
| 6 | ridge (ASC): 0.1326 | yes | WSCDS of ridge+svr+xgb | 0.1307 | +0.0019 [-0.0018, +0.0058] | no gain shown | 7 of 10 | 26% |
| 7 | xgb (ASC): 0.1379 | yes | WSCP of ridge+xgb+mlp | 0.1324 | +0.0055 [+0.0007, +0.0106] | beat the best single model | 8 of 10 | 42% |
| 8 | ridge (ASC): 0.1420 | yes | WSCP of ridge+mlp | 0.1409 | +0.0011 [-0.0015, +0.0037] | no gain shown | 2 of 10 | 25% |
| 9 | ridge (ASC): 0.1222 | yes | WSCDS of ridge+svr+xgb+mlp | 0.1200 | +0.0022 [-0.0029, +0.0071] | no gain shown | 8 of 10 | 20% |
| 10 | xgb (ASC): 0.1375 | yes | WSCDS of ridge+svr+xgb+mlp | 0.1361 | +0.0013 [-0.0024, +0.0054] | no gain shown | 6 of 10 | 13% |

## Beside the paper's numbers

| | Value |
|---|---|
| Redmond & Baveja 2002 build a case-based tool to find similar communities; no prediction error to compare | not comparable |
| Ours: best single, chosen on training (test part) | 0.1463 |
| Ours: CFA's choice, chosen on training (test part) | 0.1416 |
| Ours over 11 splits: best single, mean | 0.1382 |
| Ours over 11 splits: CFA's choice, mean | 0.1343 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.1328 | 0.1463 | [0.1293, 0.1625] | - |
| cfa | WSCP of ridge, xgb | 0.1312 | 0.1416 | [0.1250, 0.1585] | [+0.0009, +0.0082] beat the best single model |
| type:ASC | ASC of ridge, xgb | 0.1312 | 0.1416 | [0.1250, 0.1585] | [+0.0009, +0.0082] beat the best single model |
| type:ARC | ARC of ridge, svr, xgb, mlp | 0.1514 | 0.1600 | [0.1438, 0.1761] | [-0.0228, -0.0052] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb | 0.1312 | 0.1415 | [0.1249, 0.1583] | [+0.0008, +0.0085] beat the best single model |
| type:WRCDS | WRCDS of ridge, svr, xgb, mlp | 0.1514 | 0.1600 | [0.1438, 0.1763] | [-0.0230, -0.0053] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb | 0.1312 | 0.1416 | [0.1250, 0.1585] | [+0.0009, +0.0082] beat the best single model |
| type:WRCP | WRCP of ridge, svr, xgb, mlp | 0.1514 | 0.1600 | [0.1438, 0.1761] | [-0.0228, -0.0052] worse than the best single model |
| k2 | WSCP of ridge, xgb | 0.1312 | 0.1416 | [0.1250, 0.1585] | [+0.0009, +0.0082] beat the best single model |
| k3 | WSCP of ridge, xgb, mlp | 0.1315 | 0.1396 | [0.1231, 0.1571] | [+0.0019, +0.0110] beat the best single model |
| k4 | WSCP of ridge, svr, xgb, mlp | 0.1318 | 0.1387 | [0.1226, 0.1561] | [+0.0028, +0.0120] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.1325 | 0.1405 | [0.1246, 0.1574] | [+0.0008, +0.0102] beat the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.1363 | 0.1546 | 0.1433 | 0.1617 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.1455 | 0.1612 | 0.1565 | 0.1721 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 0.1416 | 0.1567 | 0.1458 | 0.1652 | yes | C | 0.6 |
| XGBoost | boosted trees | 0.1328 | 0.1549 | 0.1463 | 0.1660 | yes | D | 4.0 |
| neural network (MLP) | neural network | 0.1421 | 0.1576 | 0.1414 | 0.1646 | yes | E | 2.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.1023 | WSCP of ridge+xgb+mlp: 0.0957 | [+0.0035, +0.0095] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svr, mlp | 0.0919 | ASC | +0.0020 |
| DE | xgb, mlp | 0.0819 | WSCP | +0.0005 |
| AE | ridge, mlp | 0.0791 | WSCP | +0.0017 |
| BE | knn, mlp | 0.0585 | WSCDS | -0.0022 |
| AD | ridge, xgb | 0.0548 | WSCP | +0.0017 |
| AB | ridge, knn | 0.0441 | WSCDS | -0.0024 |
| BC | knn, svr | 0.0395 | WSCDS | -0.0006 |
| AC | ridge, svr | 0.0381 | WSCDS | +0.0035 |
| CD | svr, xgb | 0.0304 | WSCP | +0.0034 |
| BD | knn, xgb | 0.0272 | WSCDS | -0.0007 |

## Notes

- The 22 police-survey inputs are missing for 1,675 communities (84%); they get the training median.
- 1,994 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

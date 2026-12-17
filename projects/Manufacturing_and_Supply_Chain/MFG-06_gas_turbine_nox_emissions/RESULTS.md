# MFG-06: Gas-turbine NOx emissions

Run 2026-12-13 07:12 (1.74 min). 36,733 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Kaya H., Tüfekci P., Uzun E. (2019). Predicting CO and NOx emissions from gas turbines: novel data and a benchmark PEMS. Turkish Journal of Electrical Engineering & Computer Sciences 27(6), 4783-4796

## What was done, in order

1. **Split.** The authors' protocol (2011-2013 for training, 2014-2015 for testing): 22,191 training items and 14,542 test items (9 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 8.1995; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 2.5277, test **11.6730**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 2.4647, test **10.7166**.
- No skill on the test part (the training median): 10.7953.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.8940, +1.0135]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 6.2337 (ridge regression), best combination 6.3409 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 10.7166; difference [+0.8940, +1.0135]: beat the best single model.

On the test part, 150 of 156 combinations score better than the best single model, and 14 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 26 | 24 of 26 |
| Diversity strength | 26 of 26 | 24 of 26 |
| Performance | 26 of 26 | 24 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Kaya et al. 2019: benchmark MAE and R2 on 2014-2015; the paper is open, but its PDF could not be downloaded by script, so the numbers were not checked | not checked |
| Ours: best single, chosen on training (test part) | 11.6730 |
| Ours: CFA's choice, chosen on training (test part) | 10.7166 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 2.5277 | 11.6730 | [11.5271, 11.8135] | - |
| cfa | WSCDS of xgb, mlp | 2.4647 | 10.7166 | [10.6017, 10.8364] | [+0.8940, +1.0135] beat the best single model |
| type:ASC | ASC of xgb, mlp | 2.4701 | 10.6566 | [10.5462, 10.7709] | [+0.9435, +1.0857] beat the best single model |
| type:ARC | ARC of xgb, mlp | 3.4457 | 10.6182 | [10.4990, 10.7300] | [+0.9493, +1.1628] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 2.4647 | 10.7166 | [10.6017, 10.8364] | [+0.8940, +1.0135] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 3.4530 | 10.6309 | [10.5136, 10.7417] | [+0.9310, +1.1520] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 2.4694 | 10.6595 | [10.5488, 10.7744] | [+0.9413, +1.0815] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 3.4461 | 10.6174 | [10.4983, 10.7296] | [+0.9500, +1.1639] beat the best single model |
| k2 | WSCDS of xgb, mlp | 2.4647 | 10.7166 | [10.6017, 10.8364] | [+0.8940, +1.0135] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 2.4770 | 10.3723 | [10.2669, 10.4808] | [+1.2118, +1.3864] beat the best single model |
| k4 | WSCDS of knn, svr, xgb, mlp | 2.5332 | 10.7388 | [10.6309, 10.8507] | [+0.8488, +1.0131] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 2.5894 | 9.6840 | [9.5814, 9.7906] | [+1.8975, +2.0774] beat the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 5.5277 | 5.6493 | 6.2337 | 6.4306 | yes | A | 0.3 |
| nearest neighbours | neighbours | 2.7850 | 3.6679 | 10.2924 | 10.4763 | yes | B | 0.4 |
| SVR (RBF kernel) | kernel | 2.9458 | 3.7795 | 12.0920 | 12.6755 | yes | C | 66.6 |
| XGBoost | boosted trees | 2.6014 | 3.5436 | 11.0769 | 11.2064 | yes | D | 4.5 |
| neural network (MLP) | neural network | 2.5277 | 3.4818 | 11.6730 | 11.5905 | yes | E | 31.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | mlp (ASC): -0.8882 | WSCDS of xgb+mlp: -0.4974 | [+0.3612, +0.4231] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ridge, mlp | 0.0716 | WSCP | -2.1552 |
| AB | ridge, knn | 0.0622 | WSCP | -1.4738 |
| AD | ridge, xgb | 0.0606 | WSCP | -1.8959 |
| AC | ridge, svr | 0.0558 | WSCP | -2.2495 |
| CE | svr, mlp | 0.0192 | WSCDS | +0.0452 |
| DE | xgb, mlp | 0.0186 | WSCDS | +0.3603 |
| BE | knn, mlp | 0.0173 | WSCDS | -0.0932 |
| BC | knn, svr | 0.0086 | WSCP | -0.6889 |
| CD | svr, xgb | 0.0066 | WSCP | -0.3165 |
| BD | knn, xgb | 0.0037 | WSCP | -0.3671 |

## Notes

- CO, the data set's second target, is left out of the inputs.
- The test years come after the training years, so drift in the turbine shows up as error.
- Fixed split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

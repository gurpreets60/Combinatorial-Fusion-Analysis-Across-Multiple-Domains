# CHM-02: Superconductor critical temperature

Run 2026-12-13 07:28 (1.59 min). 21,263 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Hamidieh K. (2018). A data-driven statistical model for predicting the critical temperature of a superconductor. Computational Materials Science 154, 346-354 (arXiv:1803.10260)

## What was done, in order

1. **Split.** One random split (seed 0): 17,148 training items and 4,115 test items (81 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 34.2661; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 9.7166, test **9.7517**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 9.8853, test **9.9272**.
- No skill on the test part (the training mean): 34.2027.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.3095, -0.0376]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 9.7517 (XGBoost), best combination 9.9272 (WSCP of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 9.9272; difference [-0.3095, -0.0376]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Hamidieh 2018, 25 random 2/3-1/3 splits, out-of-sample: XGBoost (tuned) RMSE | 9.5 |
| ... XGBoost R2 | 0.92 |
| ... multiple regression RMSE | 17.6 |
| ... multiple regression R2 | 0.74 |
| Reproduced here: our xgb, 25 random 2/3-1/3 splits (their set-up; repeated compositions on both sides) | RMSE 9.6226 (sd 0.1786), R2 0.9211 (sd 0.0031) |
| Reproduced here: our ridge, 25 random 2/3-1/3 splits (their set-up; repeated compositions on both sides) | RMSE 17.7239 (sd 0.1596), R2 0.7323 (sd 0.0049) |
| Ours: best single, chosen on training (test part) | 9.7517 |
| Ours: CFA's choice, chosen on training (test part) | 9.9272 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 9.7166 | 9.7517 | [8.9648, 10.6826] | - |
| cfa | WSCP of xgb, mlp | 9.8853 | 9.9272 | [9.1542, 10.8427] | [-0.3095, -0.0376] worse than the best single model |
| type:ASC | ASC of xgb, mlp | 9.9234 | 9.9630 | [9.1887, 10.8737] | [-0.3537, -0.0652] worse than the best single model |
| type:ARC | ARC of knn, xgb, mlp | 14.5177 | 14.4176 | [13.8154, 15.0877] | [-5.0451, -4.2836] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 9.9173 | 9.9573 | [9.1841, 10.8676] | [-0.3468, -0.0608] worse than the best single model |
| type:WRCDS | WRCDS of ridge, knn, xgb, mlp | 14.4775 | 14.4040 | [13.8133, 15.0555] | [-5.0526, -4.2545] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 9.8853 | 9.9272 | [9.1542, 10.8427] | [-0.3095, -0.0376] worse than the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 14.5328 | 14.4234 | [13.8194, 15.0939] | [-5.0520, -4.2883] worse than the best single model |
| k2 | WSCP of xgb, mlp | 9.8853 | 9.9272 | [9.1542, 10.8427] | [-0.3095, -0.0376] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 9.9576 | 9.9848 | [9.1949, 10.8934] | [-0.3908, -0.0727] worse than the best single model |
| k4 | WSCP of knn, svr, xgb, mlp | 10.2249 | 10.2702 | [9.5114, 11.1428] | [-0.7128, -0.3375] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 10.5160 | 10.6220 | [9.8774, 11.4526] | [-1.0949, -0.6641] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 17.5695 | 19.4872 | 18.3250 | 19.9506 | yes | A | 1.9 |
| nearest neighbours | neighbours | 10.9946 | 15.1382 | 11.0749 | 15.0126 | yes | B | 0.2 |
| SVR (RBF kernel) | kernel | 13.3774 | 16.6622 | 13.4982 | 16.6656 | yes | C | 62.1 |
| XGBoost | boosted trees | 9.7166 | 14.6338 | 9.7517 | 14.7748 | yes | D | 10.9 |
| neural network (MLP) | neural network | 11.0158 | 15.3218 | 10.9820 | 15.1391 | yes | E | 19.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.9187 | WSCP of xgb+mlp: 0.9152 | [-0.0058, -0.0010] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, knn | 0.2256 | WSCP | -0.9112 |
| AD | ridge, xgb | 0.1832 | WSCP | -1.2234 |
| AC | ridge, svr | 0.1644 | WSCP | -1.0016 |
| AE | ridge, mlp | 0.1533 | WSCP | -1.2051 |
| BE | knn, mlp | 0.0772 | ASC | +0.4670 |
| BC | knn, svr | 0.0655 | WSCDS | -0.1414 |
| BD | knn, xgb | 0.0451 | WSCP | -0.2354 |
| DE | xgb, mlp | 0.0343 | WSCP | -0.1755 |
| CD | svr, xgb | 0.0322 | WSCP | -0.7415 |
| CE | svr, mlp | 0.0244 | WSCP | -0.5295 |

## Notes

- The paper tuned XGBoost (750 trees, depth 16, learning rate 0.02); ours uses its standard settings.
- 21,263 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

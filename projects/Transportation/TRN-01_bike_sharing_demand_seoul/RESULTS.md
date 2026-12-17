# TRN-01: Bike-sharing demand (Seoul)

Run 2026-12-13 06:51 (0.56 min). 8,760 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Sathishkumar V E, Park J., Cho Y. (2020). Using data mining techniques for bike sharing demand prediction in metropolitan city. Computer Communications 153, 353-366

## What was done, in order

1. **Split.** One random split (seed 0): 7,008 training items and 1,752 test items (14 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 644.3935; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 152.3844, test **158.1433**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 149.9414, test **151.5532**.
- No skill on the test part (the training mean): 647.2969.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.8702, +14.1894]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 158.1433 (XGBoost), best combination 151.5532 (WSCP of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 151.5532; difference [-0.8702, +14.1894]: no gain shown.

On the test part, 3 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Sathishkumar et al. 2020: RMSE and R2 of several regressors; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 158.1433 |
| Ours: CFA's choice, chosen on training (test part) | 151.5532 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 152.3844 | 158.1433 | [140.4959, 180.1853] | - |
| cfa | WSCP of xgb, mlp | 149.9414 | 151.5532 | [136.6532, 169.0483] | [-0.8702, +14.1894] no gain shown |
| type:ASC | ASC of xgb, mlp | 151.6993 | 152.7748 | [138.2288, 169.7438] | [-2.9203, +13.9477] no gain shown |
| type:ARC | ARC of xgb, mlp | 265.1966 | 266.9593 | [251.0023, 283.3653] | [-129.8183, -85.0171] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 153.2044 | 153.8961 | [139.6468, 170.4279] | [-4.6194, +13.5317] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 264.8862 | 266.7619 | [250.7593, 283.0629] | [-129.6203, -84.7994] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 149.9414 | 151.5532 | [136.6532, 169.0483] | [-0.8702, +14.1894] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 265.7780 | 267.4150 | [251.5256, 283.8106] | [-130.2538, -85.5625] worse than the best single model |
| k2 | WSCP of xgb, mlp | 149.9414 | 151.5532 | [136.6532, 169.0483] | [-0.8702, +14.1894] no gain shown |
| k3 | WSCP of ridge, xgb, mlp | 167.2951 | 170.2647 | [156.5141, 186.4610] | [-21.9843, -2.1118] worse than the best single model |
| k4 | WSCP of ridge, svr, xgb, mlp | 183.8437 | 187.8460 | [172.9109, 204.5749] | [-41.7878, -17.4372] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 200.1746 | 204.8799 | [189.2504, 221.0830] | [-61.4987, -32.2871] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 427.0004 | 414.7578 | 430.7923 | 420.0030 | yes | A | 0.3 |
| nearest neighbours | neighbours | 317.0238 | 364.5657 | 322.0908 | 372.4137 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 286.8790 | 339.6765 | 289.0150 | 345.2949 | yes | C | 6.1 |
| XGBoost | boosted trees | 152.3844 | 269.3629 | 158.1433 | 273.9903 | yes | D | 1.5 |
| neural network (MLP) | neural network | 185.7994 | 278.8620 | 182.8415 | 281.0271 | yes | E | 24.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.9402 | WSCP of xgb+mlp: 0.9444 | [-0.0018, +0.0112] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ridge, mlp | 0.4118 | WSCP | -36.0590 |
| AB | ridge, knn | 0.3902 | WSCP | -15.3670 |
| AD | ridge, xgb | 0.3692 | WSCP | -32.9911 |
| AC | ridge, svr | 0.3189 | WSCP | -26.4268 |
| CE | svr, mlp | 0.0980 | WSCP | -26.5783 |
| BC | knn, svr | 0.0734 | WSCP | -6.1617 |
| CD | svr, xgb | 0.0594 | WSCP | -27.4962 |
| BD | knn, xgb | 0.0452 | WSCP | -33.5401 |
| BE | knn, mlp | 0.0440 | WSCP | -37.5091 |
| DE | xgb, mlp | 0.0430 | WSCP | +6.5901 |

## Notes

- On the 295 hours when the system did not run, the count is 0; those hours are kept (the 'functioning day' input tells the models).
- 8,760 rows: one split (random hours, as in most uses of this file; neighbouring hours are alike).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

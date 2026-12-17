# FIN-13: California housing values

Run 2026-12-13 05:36 (0.01 min). 20,640 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Pace R.K., Barry R. (1997). Sparse spatial autoregressions. Statistics & Probability Letters 33(3), 291-297

## What was done, in order

1. **Split.** One random split (seed 0): 16,512 training items and 4,128 test items (8 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.5700; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.2237, test **0.2173**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.2231, test **0.2188**.
- No skill on the test part (the training mean): 0.5655.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0038, +0.0008]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.2173 (XGBoost), best combination 0.2188 (WSCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.2188; difference [-0.0038, +0.0008]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 2 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Pace & Barry 1997: a spatial autoregression of log value on income, age, rooms, bedrooms, population and households, against least squares; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.2173 |
| Ours: CFA's choice, chosen on training (test part) | 0.2188 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.2237 | 0.2173 | [0.2068, 0.2287] | - |
| cfa | WSCDS of xgb, mlp | 0.2231 | 0.2188 | [0.2087, 0.2297] | [-0.0038, +0.0008] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.2238 | 0.2196 | [0.2095, 0.2305] | [-0.0048, +0.0002] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.2378 | 0.2316 | [0.2221, 0.2420] | [-0.0177, -0.0107] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.2231 | 0.2188 | [0.2087, 0.2297] | [-0.0038, +0.0008] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.2386 | 0.2326 | [0.2231, 0.2429] | [-0.0189, -0.0115] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.2235 | 0.2192 | [0.2091, 0.2301] | [-0.0043, +0.0005] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.2382 | 0.2321 | [0.2225, 0.2424] | [-0.0183, -0.0110] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.2231 | 0.2188 | [0.2087, 0.2297] | [-0.0038, +0.0008] no gain shown |
| k3 | WSCDS of svr, xgb, mlp | 0.2306 | 0.2270 | [0.2169, 0.2377] | [-0.0125, -0.0069] worse than the best single model |
| k4 | WSCP of ridge, svr, xgb, mlp | 0.2364 | 0.2338 | [0.2237, 0.2449] | [-0.0198, -0.0132] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.2412 | 0.2393 | [0.2292, 0.2503] | [-0.0255, -0.0184] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.3332 | 0.3232 | 0.3328 | 0.3234 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.2872 | 0.2990 | 0.2869 | 0.2994 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 0.2631 | 0.2752 | 0.2617 | 0.2730 | yes | C | 5.6 |
| XGBoost | boosted trees | 0.2237 | 0.2375 | 0.2173 | 0.2288 | yes | D | 1.6 |
| neural network (MLP) | neural network | 0.2414 | 0.2550 | 0.2386 | 0.2509 | yes | E | 26.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.8523 | WSCDS of xgb+mlp: 0.8503 | [-0.0051, +0.0011] no gain shown |
| MAE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.1519 | WSCDS of xgb+mlp: 0.1526 | [-0.0024, +0.0009] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, knn | 0.1107 | WSCP | +0.0029 |
| AD | ridge, xgb | 0.1033 | WSCP | -0.0188 |
| AC | ridge, svr | 0.0856 | WSCP | -0.0110 |
| AE | ridge, mlp | 0.0762 | WSCP | -0.0142 |
| BE | knn, mlp | 0.0384 | WSCP | -0.0122 |
| DE | xgb, mlp | 0.0300 | WSCDS | -0.0014 |
| CD | svr, xgb | 0.0271 | WSCDS | -0.0107 |
| BC | knn, svr | 0.0265 | WSCP | -0.0033 |
| BD | knn, xgb | 0.0258 | WSCP | -0.0203 |
| CE | svr, mlp | 0.0141 | WSCP | -0.0051 |

## Notes

- Values are capped at 500,001 dollars in the census file (992 block groups); they are kept as they are.
- The paper's model uses the neighbours' values (a spatial lag); ours use only each block group's own inputs, latitude and longitude included.
- 20,640 rows: above 10,000 rows the SVR is replaced by a kernel approximation (Nystroem, 1,000 components) with ridge regression.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

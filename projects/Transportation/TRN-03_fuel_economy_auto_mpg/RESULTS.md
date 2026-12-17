# TRN-03: Fuel economy (Auto MPG)

Run 2026-12-13 06:55 (0.37 min). 398 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Quinlan J.R. (1993). Combining instance-based and model-based learning. Proceedings of the Tenth International Conference on Machine Learning (ICML 1993), 236-243

## What was done, in order

1. **Split.** One random split (seed 0): 318 training items and 80 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 6.4767; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVR (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVR (RBF kernel)** (score form): training 1.9726, test **1.8132**.
- CFA's choice (chosen on training): **WSCP of CDE** (SVR (RBF kernel), XGBoost, neural network (MLP)): training 1.9855, test **1.7955**.
- No skill on the test part (the training median): 6.6475.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0766, +0.1106]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.8132 (SVR (RBF kernel)), best combination 1.7864 (WSCP of CD).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.1157** (sd 0.1092); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.81, p = 0.100: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svr+xgb+mlp, test 1.7955; difference [-0.0766, +0.1106]: no gain shown.

On the test part, 6 of 156 combinations score better than the best single model, and 27 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 26 | 0 of 26 |
| Diversity strength | 2 of 26 | 0 of 26 |
| Performance | 2 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 1.8132 (svr (ASC)) | mean 2.0013, range 1.6021 to 2.4673 |
| CFA's choice, test | 1.7955 (WSCP of svr+xgb+mlp) | mean 1.8856, range 1.5935 to 2.2159 |
| CFA minus best single | +0.0177, 95% CI [-0.0766, +0.1106] | mean +0.1157, sd 0.1092, range -0.0389 to +0.2787 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.81, p = 0.100: no gain shown |

Between splits the best single model's test MAE moved over 0.8651 and the difference over 0.3177 (one split's 95% interval is 0.3128 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svr (ASC): 1.8132 | yes | WSCP of svr+xgb+mlp | 1.7955 | +0.0177 [-0.0766, +0.1106] | no gain shown | 5 of 10 | 4% |
| 1 | svr (ASC): 1.7180 | yes | WSCP of svr+xgb | 1.5935 | +0.1244 [-0.0145, +0.2690] | no gain shown | 5 of 10 | 88% |
| 2 | svr (ASC): 1.9372 | yes | WSCDS of svr+xgb+mlp | 1.8735 | +0.0636 [-0.0688, +0.2047] | no gain shown | 7 of 10 | 62% |
| 3 | xgb (ASC): 2.3476 | yes | WSCDS of xgb+mlp | 2.0689 | +0.2787 [+0.1191, +0.4643] | beat the best single model | 5 of 10 | 99% |
| 4 | svr (ASC): 1.6021 | yes | WSCP of svr+xgb+mlp | 1.5945 | +0.0076 [-0.1172, +0.1315] | no gain shown | 5 of 10 | 3% |
| 5 | svr (ASC): 1.9668 | yes | WSCP of svr+xgb+mlp | 1.8022 | +0.1646 [+0.0216, +0.3314] | beat the best single model | 5 of 10 | 29% |
| 6 | xgb (ASC): 2.1951 | yes | WSCP of xgb+mlp | 1.9551 | +0.2400 [+0.0965, +0.3993] | beat the best single model | 2 of 10 | 92% |
| 7 | xgb (ASC): 2.4673 | yes | WSCDS of xgb+mlp | 2.2159 | +0.2514 [+0.0501, +0.4496] | beat the best single model | 3 of 10 | 98% |
| 8 | svr (ASC): 1.8894 | no | ASC of xgb+mlp | 1.9283 | -0.0389 [-0.2211, +0.1488] | no gain shown | 3 of 10 | 5% |
| 9 | svr (ASC): 1.8632 | yes | ASC of svr+xgb+mlp | 1.7262 | +0.1370 [+0.0138, +0.2654] | beat the best single model | 5 of 10 | 38% |
| 10 | svr (ASC): 2.2146 | no | WSCDS of knn+xgb | 2.1877 | +0.0269 [-0.2130, +0.2565] | no gain shown | 2 of 10 | 38% |

## Beside the paper's numbers

| | Value |
|---|---|
| Quinlan 1993: errors of instance-based, model-based and combined learners; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 1.8132 |
| Ours: CFA's choice, chosen on training (test part) | 1.7955 |
| Ours over 11 splits: best single, mean | 2.0013 |
| Ours over 11 splits: CFA's choice, mean | 1.8856 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svr | 1.9726 | 1.8132 | [1.4880, 2.1955] | - |
| cfa | WSCP of svr, xgb, mlp | 1.9855 | 1.7955 | [1.4556, 2.1935] | [-0.0766, +0.1106] no gain shown |
| type:ASC | ASC of svr, xgb | 1.9911 | 1.7889 | [1.4576, 2.1817] | [-0.0989, +0.1405] no gain shown |
| type:ARC | ARC of ridge, svr, xgb | 2.1088 | 1.9082 | [1.5616, 2.3044] | [-0.2706, +0.0822] no gain shown |
| type:WSCDS | WSCDS of svr, xgb, mlp | 1.9943 | 1.7947 | [1.4513, 2.1967] | [-0.0951, +0.1316] no gain shown |
| type:WRCDS | WRCDS of ridge, svr, xgb | 2.1075 | 1.8815 | [1.5345, 2.2666] | [-0.2261, +0.0964] no gain shown |
| type:WSCP | WSCP of svr, xgb, mlp | 1.9855 | 1.7955 | [1.4556, 2.1935] | [-0.0766, +0.1106] no gain shown |
| type:WRCP | WRCP of ridge, svr, xgb | 2.1117 | 1.9267 | [1.5756, 2.3214] | [-0.3018, +0.0680] no gain shown |
| k2 | WSCP of svr, xgb | 1.9872 | 1.7864 | [1.4565, 2.1813] | [-0.0912, +0.1374] no gain shown |
| k3 | WSCP of svr, xgb, mlp | 1.9855 | 1.7955 | [1.4556, 2.1935] | [-0.0766, +0.1106] no gain shown |
| k4 | WSCP of knn, svr, xgb, mlp | 2.0144 | 1.8351 | [1.4615, 2.2743] | [-0.1423, +0.0991] no gain shown |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 2.0354 | 1.9095 | [1.5452, 2.3461] | [-0.2366, +0.0412] no gain shown |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 2.6051 | 2.3326 | 2.7028 | 2.3147 | yes | A | 0.0 |
| nearest neighbours | neighbours | 2.2267 | 2.2783 | 2.1438 | 2.0719 | yes | B | 0.2 |
| SVR (RBF kernel) | kernel | 1.9726 | 2.1321 | 1.8132 | 1.9587 | yes | C | 0.0 |
| XGBoost | boosted trees | 2.1515 | 2.2629 | 1.9323 | 1.9354 | yes | D | 0.7 |
| neural network (MLP) | neural network | 2.2973 | 2.3797 | 1.9814 | 2.0446 | yes | E | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | svr (ASC): 2.4653 | WSCP of svr+xgb+mlp: 2.4888 | [-0.1484, +0.1028] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.2198 | ARC | -0.0591 |
| AB | ridge, knn | 0.1616 | ARC | +0.0553 |
| AC | ridge, svr | 0.1511 | WSCP | -0.2115 |
| AE | ridge, mlp | 0.1511 | WRCP | -0.1188 |
| BD | knn, xgb | 0.0929 | WSCDS | +0.0266 |
| CD | svr, xgb | 0.0842 | WSCP | +0.0269 |
| DE | xgb, mlp | 0.0707 | WSCDS | +0.1095 |
| BE | knn, mlp | 0.0560 | WSCDS | -0.0483 |
| CE | svr, mlp | 0.0360 | WSCP | -0.0563 |
| BC | knn, svr | 0.0292 | WSCP | -0.0898 |

## Notes

- Horsepower is missing for 6 cars: filled with the training median. The car's name is left out.
- 398 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

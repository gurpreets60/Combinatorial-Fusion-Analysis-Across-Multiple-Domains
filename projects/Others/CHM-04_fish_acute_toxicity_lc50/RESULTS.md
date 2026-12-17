# CHM-04: Fish acute toxicity (LC50)

Run 2026-12-13 07:15 (0.98 min). 908 rows. Measure: R2 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cassotti M., Ballabio D., Todeschini R., Consonni V. (2015). A similarity-based QSAR model for predicting acute toxicity towards the fathead minnow (Pimephales promelas). SAR and QSAR in Environmental Research 26(3), 217-243

## What was done, in order

1. **Split.** One random split (seed 0): 727 training items and 181 test items (6 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of R2: 0.0000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (nearest neighbours) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **nearest neighbours** (score form): training 0.6547, test **0.5280**.
- CFA's choice (chosen on training): **WSCDS of ABCD** (ridge regression, nearest neighbours, SVR (RBF kernel), XGBoost): training 0.6650, test **0.5550**.
- No skill on the test part (the training mean): -0.0099.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0019, +0.0564]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5651 (SVR (RBF kernel)), best combination 0.5838 (ASC of CD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0270** (sd 0.0083); corrected resampled t-test (Nadeau & Bengio 2003): t = 5.56, p < 0.001: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of ridge+knn+svr+xgb, test 0.5550; difference [+0.0019, +0.0564]: beat the best single model.

On the test part, 69 of 156 combinations score better than the best single model, and 13 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 23 of 26 | 0 of 26 |
| Diversity strength | 23 of 26 | 0 of 26 |
| Performance | 23 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5280 (knn (ASC)) | mean 0.6067, range 0.5280 to 0.6818 |
| CFA's choice, test | 0.5550 (WSCDS of ridge+knn+svr+xgb) | mean 0.6337, range 0.5550 to 0.6966 |
| CFA minus best single | +0.0270, 95% CI [+0.0019, +0.0564] | mean +0.0270, sd 0.0083, range +0.0128 to +0.0377 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 7, no gain shown: 4, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 5.56, p < 0.001: beat the best single model |

Between splits the best single model's test R2 moved over 0.1538 and the difference over 0.0249 (one split's 95% interval is 0.0590 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | knn (ASC): 0.5280 | yes | WSCDS of ridge+knn+svr+xgb | 0.5550 | +0.0270 [+0.0019, +0.0564] | beat the best single model | 7 of 10 | 44% |
| 1 | svr (ASC): 0.6183 | yes | WSCP of knn+svr+xgb+mlp | 0.6523 | +0.0340 [+0.0095, +0.0620] | beat the best single model | 5 of 10 | 71% |
| 2 | knn (ASC): 0.6595 | yes | WSCDS of ridge+knn+svr+xgb | 0.6966 | +0.0370 [+0.0140, +0.0678] | beat the best single model | 8 of 10 | 98% |
| 3 | knn (ASC): 0.5513 | yes | WSCDS of knn+svr+xgb | 0.5640 | +0.0128 [-0.0229, +0.0534] | no gain shown | 5 of 10 | 14% |
| 4 | svr (ASC): 0.6558 | yes | WSCDS of knn+svr+xgb | 0.6846 | +0.0288 [+0.0044, +0.0555] | beat the best single model | 4 of 10 | 51% |
| 5 | knn (ASC): 0.6432 | yes | WSCDS of knn+svr+xgb | 0.6716 | +0.0284 [+0.0002, +0.0645] | beat the best single model | 6 of 10 | 92% |
| 6 | knn (ASC): 0.6818 | yes | WSCP of ridge+knn+svr | 0.6950 | +0.0132 [-0.0073, +0.0370] | no gain shown | 5 of 10 | 46% |
| 7 | svr (ASC): 0.5545 | yes | WSCDS of knn+svr+xgb | 0.5922 | +0.0377 [+0.0037, +0.0740] | beat the best single model | 5 of 10 | 75% |
| 8 | svr (ASC): 0.5992 | yes | WSCP of ridge+knn+svr+xgb | 0.6240 | +0.0247 [-0.0090, +0.0604] | no gain shown | 6 of 10 | 44% |
| 9 | svr (ASC): 0.5954 | yes | WSCDS of knn+svr+xgb | 0.6185 | +0.0232 [-0.0077, +0.0567] | no gain shown | 5 of 10 | 22% |
| 10 | knn (ASC): 0.5862 | yes | WSCP of knn+svr+xgb+mlp | 0.6167 | +0.0306 [+0.0058, +0.0543] | beat the best single model | 4 of 10 | 97% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cassotti et al. 2015: kNN on the six descriptors, 726 training and 182 test chemicals; no open copy of the numbers could be checked | not checked |
| Reproduced here: our k-NN, 20 random 80/20 splits (copies on both sides) | R2 0.6247 (sd 0.0668), RMSE 0.8868 (sd 0.1023) |
| Ours: best single, chosen on training (test part) | 0.5280 |
| Ours: CFA's choice, chosen on training (test part) | 0.5550 |
| Ours over 11 splits: best single, mean | 0.6067 |
| Ours over 11 splits: CFA's choice, mean | 0.6337 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of knn | 0.6547 | 0.5280 | [0.3697, 0.6609] | - |
| cfa | WSCDS of ridge, knn, svr, xgb | 0.6650 | 0.5550 | [0.3921, 0.6839] | [+0.0019, +0.0564] beat the best single model |
| type:ASC | ASC of ridge, knn, svr | 0.6644 | 0.5368 | [0.3761, 0.6663] | [-0.0133, +0.0351] no gain shown |
| type:ARC | ARC of ridge, knn, svr | 0.6457 | 0.4917 | [0.3344, 0.6241] | [-0.0746, +0.0043] no gain shown |
| type:WSCDS | WSCDS of ridge, knn, svr, xgb | 0.6650 | 0.5550 | [0.3921, 0.6839] | [+0.0019, +0.0564] beat the best single model |
| type:WRCDS | WRCDS of ridge, knn, svr | 0.6449 | 0.4926 | [0.3343, 0.6239] | [-0.0735, +0.0059] no gain shown |
| type:WSCP | WSCP of ridge, knn, svr | 0.6647 | 0.5378 | [0.3779, 0.6665] | [-0.0118, +0.0350] no gain shown |
| type:WRCP | WRCP of ridge, knn, svr | 0.6456 | 0.4909 | [0.3332, 0.6236] | [-0.0757, +0.0041] no gain shown |
| k2 | WSCDS of knn, svr | 0.6624 | 0.5502 | [0.4034, 0.6760] | [+0.0057, +0.0440] beat the best single model |
| k3 | WSCDS of ridge, knn, svr | 0.6650 | 0.5366 | [0.3751, 0.6663] | [-0.0111, +0.0320] no gain shown |
| k4 | WSCDS of ridge, knn, svr, xgb | 0.6650 | 0.5550 | [0.3921, 0.6839] | [+0.0019, +0.0564] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.6592 | 0.5534 | [0.3922, 0.6785] | [-0.0026, +0.0588] no gain shown |

## Every model

Training = out-of-fold R2; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.6070 | 0.6105 | 0.4515 | 0.4290 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6547 | 0.6332 | 0.5280 | 0.4716 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 0.6454 | 0.6231 | 0.5651 | 0.5190 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.6043 | 0.5854 | 0.5650 | 0.5056 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.6144 | 0.6110 | 0.5266 | 0.4865 | yes | E | 2.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | knn (ASC): 1.0688 | WSCDS of ridge+knn+svr+xgb: 1.0378 | [+0.0022, +0.0579] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.0503 | WSCDS | -0.0038 |
| AB | ridge, knn | 0.0489 | WSCDS | -0.0135 |
| DE | xgb, mlp | 0.0413 | WSCDS | -0.0030 |
| AE | ridge, mlp | 0.0401 | WSCDS | -0.0215 |
| BC | knn, svr | 0.0391 | WSCDS | -0.0149 |
| CE | svr, mlp | 0.0365 | WSCP | -0.0120 |
| AC | ridge, svr | 0.0210 | WSCP | -0.0323 |
| BE | knn, mlp | 0.0205 | WSCDS | +0.0085 |
| CD | svr, xgb | 0.0201 | WSCP | +0.0187 |
| AD | ridge, xgb | 0.0101 | WSCP | -0.0278 |

## Notes

- 908 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

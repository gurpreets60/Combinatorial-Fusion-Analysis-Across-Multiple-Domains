# FIN-12: Real-estate valuation (Taipei)

Run 2026-12-13 05:34 (0.31 min). 414 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Yeh I-C., Hsu T.-K. (2018). Building real estate valuation models with comparative approach through case-based reasoning. Applied Soft Computing 65, 260-271 (random 2/3 training, 1/3 test, as the UCI page says)

## What was done, in order

1. **Split.** One random split (seed 0): 331 training items and 83 test items (6 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 13.6911; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = XGBoost, D = neural network (MLP). The best single model (SVR (RBF kernel)) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVR (RBF kernel)** (score form): training 8.0281, test **7.1241**.
- CFA's choice (chosen on training): **WSCDS of CD** (XGBoost, neural network (MLP)): training 7.8601, test **6.3502**.
- No skill on the test part (the training mean): 13.1795.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0541, +1.3789]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 6.6186 (XGBoost), best combination 6.2899 (WRCDS of ACD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.6763** (sd 0.5364); corrected resampled t-test (Nadeau & Bengio 2003): t = 2.16, p = 0.056: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svr+xgb, test 6.4278; difference [+0.2693, +1.0543]: beat the best single model.

On the test part, 64 of 66 combinations score better than the best single model, and 47 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 11 of 11 |
| Diversity strength | 10 of 11 | 10 of 11 |
| Performance | 11 of 11 | 11 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 7.1241 (svr (ASC)) | mean 7.8540, range 5.9124 to 11.0133 |
| CFA's choice, test | 6.3502 (WSCDS of xgb+mlp) | mean 7.1777, range 5.4532 to 10.6339 |
| CFA minus best single | +0.7739, 95% CI [+0.0541, +1.3789] | mean +0.6763, sd 0.5364, range +0.3176 to +2.1895 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 7, no gain shown: 4, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 2.16, p = 0.056: no gain shown |

Between splits the best single model's test RMSE moved over 5.1008 and the difference over 1.8719 (one split's 95% interval is 1.1479 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svr (ASC): 7.1241 | no | WSCDS of xgb+mlp | 6.3502 | +0.7739 [+0.0541, +1.3789] | beat the best single model | 3 of 10 | 97% |
| 1 | xgb (ASC): 8.4877 | yes | WSCDS of svr+xgb | 6.2981 | +2.1895 [+0.7716, +3.4620] | beat the best single model | 8 of 10 | 100% |
| 2 | xgb (ASC): 9.7039 | yes | WSCDS of xgb+mlp | 9.3863 | +0.3176 [-0.1027, +0.7957] | no gain shown | 3 of 10 | 45% |
| 3 | svr (ASC): 7.1882 | yes | WSCP of svr+xgb | 6.6795 | +0.5087 [+0.1858, +0.8600] | beat the best single model | 3 of 10 | 35% |
| 4 | svr (ASC): 8.4473 | yes | WSCP of svr+xgb | 8.0878 | +0.3595 [-0.0581, +0.8677] | no gain shown | 3 of 10 | 35% |
| 5 | svr (ASC): 7.1597 | no | WSCDS of xgb+mlp | 6.1933 | +0.9665 [+0.1233, +1.6949] | beat the best single model | 3 of 10 | 94% |
| 6 | svr (ASC): 8.3640 | yes | WSCP of svr+xgb+mlp | 7.9068 | +0.4572 [+0.2011, +0.6805] | beat the best single model | 5 of 10 | 62% |
| 7 | xgb (ASC): 6.2741 | yes | WSCDS of xgb+mlp | 5.7543 | +0.5198 [-0.0558, +1.1421] | no gain shown | 2 of 10 | 96% |
| 8 | svr (ASC): 5.9124 | yes | WSCP of svr+xgb | 5.4532 | +0.4592 [+0.0239, +0.9080] | beat the best single model | 5 of 10 | 41% |
| 9 | xgb (ASC): 11.0133 | yes | WSCDS of svr+xgb | 10.6339 | +0.3793 [+0.0746, +0.7341] | beat the best single model | 2 of 10 | 71% |
| 10 | xgb (ASC): 6.7192 | yes | WSCDS of svr+xgb | 6.2111 | +0.5081 [-0.1195, +1.2011] | no gain shown | 5 of 10 | 24% |

## Beside the paper's numbers

| | Value |
|---|---|
| Yeh & Hsu 2018: case-based reasoning against regression and neural networks (RMSE, MAPE); no open copy of its numbers could be checked | not checked |
| Reproduced here: our neural network, 30 random 2/3 : 1/3 splits (their split sizes) | RMSE 7.9435 (sd 1.2398), MAPE 15.6231 (sd 1.8487) |
| Ours: best single, chosen on training (test part) | 7.1241 |
| Ours: CFA's choice, chosen on training (test part) | 6.3502 |
| Ours over 11 splits: best single, mean | 7.8540 |
| Ours over 11 splits: CFA's choice, mean | 7.1777 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svr | 8.0281 | 7.1241 | [5.1331, 9.4394] | - |
| cfa | WSCDS of xgb, mlp | 7.8601 | 6.3502 | [4.6411, 8.3529] | [+0.0541, +1.3789] beat the best single model |
| type:ASC | ASC of xgb, mlp | 7.8659 | 6.3553 | [4.6355, 8.3612] | [+0.0620, +1.3597] beat the best single model |
| type:ARC | ARC of xgb, mlp | 8.1958 | 6.3255 | [4.6159, 8.3006] | [-0.0650, +1.5369] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 7.8601 | 6.3502 | [4.6411, 8.3529] | [+0.0541, +1.3789] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 8.1977 | 6.3297 | [4.6215, 8.3111] | [-0.0538, +1.5224] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 7.8635 | 6.3532 | [4.6374, 8.3588] | [+0.0580, +1.3626] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 8.1964 | 6.3270 | [4.6179, 8.3060] | [-0.0607, +1.5315] no gain shown |
| k2 | WSCDS of xgb, mlp | 7.8601 | 6.3502 | [4.6411, 8.3529] | [+0.0541, +1.3789] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 7.9222 | 6.4301 | [4.6092, 8.5279] | [+0.0460, +1.2428] beat the best single model |
| k4 | WSCP of ridge, knn, xgb, mlp | 8.0285 | 6.4467 | [4.6673, 8.5033] | [+0.1138, +1.1755] beat the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 9.2367 | 9.0345 | 7.7039 | 7.4978 | yes | A | 0.0 |
| nearest neighbours | neighbours | 8.4276 | 8.8605 | 7.0991 | 7.5777 | yes | B | 0.1 |
| SVR (RBF kernel) | kernel | 8.0281 | 8.2417 | 7.1241 | 7.1603 | yes |  | 0.0 |
| XGBoost | boosted trees | 8.1436 | 8.5301 | 6.6186 | 6.6417 | yes | C | 0.7 |
| neural network (MLP) | neural network | 8.3708 | 8.6020 | 6.8503 | 6.8780 | yes | D | 0.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAPE | ridge, knn, xgb, mlp | xgb (ASC): 12.7373 | WSCP of xgb+mlp: 12.6627 | [-1.3431, +1.5491] no gain shown |
| R2 | ridge, knn, xgb, mlp | svr (ASC): 0.7078 | WSCDS of xgb+mlp: 0.7678 | [+0.0044, +0.1165] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | ridge, xgb | 0.2462 | WSCP | +0.1434 |
| AB | ridge, knn | 0.2355 | WSCP | +0.0836 |
| AD | ridge, mlp | 0.1531 | WSCP | -0.0448 |
| CD | xgb, mlp | 0.1016 | WSCDS | +0.2684 |
| BD | knn, mlp | 0.0946 | ASC | -0.0030 |
| BC | knn, xgb | 0.0277 | WSCDS | +0.2014 |

## Notes

- The paper is behind Elsevier's paywall and no open source quoting its RMSE or MAPE was found.
- One sale has a price far above the rest (117.5 against a 75th percentile of 46.6); it is kept, as in the file.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

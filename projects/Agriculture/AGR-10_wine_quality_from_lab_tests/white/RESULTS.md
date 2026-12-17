# AGR-10: Wine quality from lab tests (white)

Run 2026-12-13 06:55 (3.04 min). 4,898 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cortez P., Cerdeira A., Almeida F., Matos T., Reis J. (2009). Modeling wine preferences by data mining from physicochemical properties. Decision Support Systems 47(4), 547-553

## What was done, in order

1. **Split.** One random split (seed 0): 3,921 training items and 977 test items (11 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 0.6289; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVR (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVR (RBF kernel)** (score form): training 0.5472, test **0.5406**.
- CFA's choice (chosen on training): **WSCP of ABCDE** (ridge regression, nearest neighbours, SVR (RBF kernel), XGBoost, neural network (MLP)): training 0.5356, test **0.5352**.
- No skill on the test part (the training median): 0.6366.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0027, +0.0137]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5406 (SVR (RBF kernel)), best combination 0.5291 (WSCDS of BCD).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.0061** (sd 0.0043); corrected resampled t-test (Nadeau & Bengio 2003): t = 2.42, p = 0.036: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+knn+svr+xgb+mlp, test 0.5352; difference [-0.0027, +0.0137]: no gain shown.

On the test part, 92 of 156 combinations score better than the best single model, and 117 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 15 of 26 | 16 of 26 |
| Diversity strength | 13 of 26 | 17 of 26 |
| Performance | 15 of 26 | 16 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5406 (svr (ASC)) | mean 0.5346, range 0.5100 to 0.5530 |
| CFA's choice, test | 0.5352 (WSCP of ridge+knn+svr+xgb+mlp) | mean 0.5285, range 0.5041 to 0.5552 |
| CFA minus best single | +0.0054, 95% CI [-0.0027, +0.0137] | mean +0.0061, sd 0.0043, range -0.0022 to +0.0116 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 2.42, p = 0.036: beat the best single model |

Between splits the best single model's test MAE moved over 0.0429 and the difference over 0.0138 (one split's 95% interval is 0.0186 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svr (ASC): 0.5406 | yes | WSCP of ridge+knn+svr+xgb+mlp | 0.5352 | +0.0054 [-0.0027, +0.0137] | no gain shown | 7 of 10 | 59% |
| 1 | svr (ASC): 0.5132 | yes | WSCP of ridge+knn+svr | 0.5101 | +0.0031 [-0.0050, +0.0115] | no gain shown | 2 of 10 | 38% |
| 2 | svr (ASC): 0.5388 | yes | WSCP of knn+svr+xgb | 0.5271 | +0.0116 [+0.0028, +0.0203] | beat the best single model | 5 of 10 | 56% |
| 3 | svr (ASC): 0.5424 | yes | WSCP of knn+svr+xgb+mlp | 0.5308 | +0.0116 [+0.0032, +0.0201] | beat the best single model | 8 of 10 | 38% |
| 4 | svr (ASC): 0.5388 | yes | WSCP of ridge+knn+svr+xgb+mlp | 0.5308 | +0.0080 [-0.0019, +0.0177] | no gain shown | 4 of 10 | 63% |
| 5 | svr (ASC): 0.5346 | no | WSCP of ridge+knn+xgb+mlp | 0.5331 | +0.0015 [-0.0089, +0.0119] | no gain shown | 3 of 10 | 17% |
| 6 | svr (ASC): 0.5363 | no | WSCP of ridge+knn+xgb+mlp | 0.5261 | +0.0103 [+0.0003, +0.0204] | beat the best single model | 3 of 10 | 68% |
| 7 | svr (ASC): 0.5530 | no | ASC of knn+mlp | 0.5552 | -0.0022 [-0.0136, +0.0101] | no gain shown | 1 of 10 | 0% |
| 8 | svr (ASC): 0.5473 | yes | WSCP of ridge+knn+svr+mlp | 0.5431 | +0.0042 [-0.0043, +0.0117] | no gain shown | 3 of 10 | 36% |
| 9 | svr (ASC): 0.5100 | yes | WSCP of ridge+knn+svr+xgb | 0.5041 | +0.0059 [-0.0029, +0.0148] | no gain shown | 7 of 10 | 38% |
| 10 | svr (ASC): 0.5257 | yes | WSCP of ridge+knn+svr+xgb | 0.5177 | +0.0080 [-0.0022, +0.0172] | no gain shown | 9 of 10 | 39% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cortez et al. 2009, Table 2, white, multiple regression, 20 runs of 5-fold cross-validation: MAE | 0.59 |
| ... share within 0.5 points | 0.646 |
| ... share within 1 point | 0.868 |
| Cortez et al. 2009, Table 2, white, neural network, 20 runs of 5-fold cross-validation: MAE | 0.58 |
| Cortez et al. 2009, Table 2, white, SVM, 20 runs of 5-fold cross-validation: MAE | 0.45 |
| Reproduced here: our SVR (fixed settings), 20 runs of 5-fold cross-validation, rows split at random (their set-up) | MAE 0.5168 (sd 0.0128), share within 0.5 points 0.5753 (sd 0.0134), share within 1 point 0.8647 (sd 0.0095) |
| Ours: best single, chosen on training (test part) | 0.5406 |
| Ours: CFA's choice, chosen on training (test part) | 0.5352 |
| Ours over 11 splits: best single, mean | 0.5346 |
| Ours over 11 splits: CFA's choice, mean | 0.5285 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svr | 0.5472 | 0.5406 | [0.5149, 0.5691] | - |
| cfa | WSCP of ridge, knn, svr, xgb, mlp | 0.5356 | 0.5352 | [0.5093, 0.5629] | [-0.0027, +0.0137] no gain shown |
| type:ASC | ASC of ridge, knn, svr, xgb, mlp | 0.5358 | 0.5354 | [0.5095, 0.5630] | [-0.0029, +0.0135] no gain shown |
| type:ARC | ARC of ridge, knn, svr, xgb, mlp | 0.5418 | 0.5344 | [0.5088, 0.5628] | [-0.0029, +0.0157] no gain shown |
| type:WSCDS | WSCDS of ridge, knn, svr, xgb, mlp | 0.5366 | 0.5369 | [0.5113, 0.5646] | [-0.0048, +0.0124] no gain shown |
| type:WRCDS | WRCDS of ridge, knn, svr, xgb, mlp | 0.5415 | 0.5334 | [0.5079, 0.5620] | [-0.0018, +0.0167] no gain shown |
| type:WSCP | WSCP of ridge, knn, svr, xgb, mlp | 0.5356 | 0.5352 | [0.5093, 0.5629] | [-0.0027, +0.0137] no gain shown |
| type:WRCP | WRCP of ridge, knn, svr, xgb, mlp | 0.5419 | 0.5346 | [0.5089, 0.5631] | [-0.0031, +0.0155] no gain shown |
| k2 | WSCP of svr, xgb | 0.5388 | 0.5354 | [0.5095, 0.5638] | [-0.0023, +0.0128] no gain shown |
| k3 | WSCP of knn, svr, xgb | 0.5371 | 0.5292 | [0.5027, 0.5571] | [+0.0031, +0.0197] beat the best single model |
| k4 | WSCP of ridge, knn, svr, xgb | 0.5364 | 0.5336 | [0.5071, 0.5618] | [-0.0012, +0.0153] no gain shown |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.5356 | 0.5352 | [0.5093, 0.5629] | [-0.0027, +0.0137] no gain shown |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.5860 | 0.5925 | 0.5828 | 0.5877 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5607 | 0.5691 | 0.5445 | 0.5498 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 0.5472 | 0.5606 | 0.5406 | 0.5455 | yes | C | 1.8 |
| XGBoost | boosted trees | 0.5518 | 0.5572 | 0.5460 | 0.5471 | yes | D | 1.2 |
| neural network (MLP) | neural network | 0.5548 | 0.5569 | 0.5708 | 0.5609 | yes | E | 6.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| share within 0.5 points | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.5507 | ARC of xgb+mlp: 0.5517 | [-0.0235, +0.0246] no gain shown |
| share within 1 point | ridge, knn, svr, xgb, mlp | mlp (ARC): 0.8669 | ASC of ridge+knn+xgb+mlp: 0.8669 | [-0.0133, +0.0133] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | xgb, mlp | 0.0861 | ASC | +0.0016 |
| AD | ridge, xgb | 0.0846 | WSCP | -0.0045 |
| BE | knn, mlp | 0.0845 | WSCDS | -0.0007 |
| CE | svr, mlp | 0.0802 | WSCP | -0.0061 |
| AB | ridge, knn | 0.0801 | WSCP | +0.0012 |
| AC | ridge, svr | 0.0789 | WSCP | -0.0074 |
| BD | knn, xgb | 0.0221 | WSCP | +0.0123 |
| BC | knn, svr | 0.0218 | WSCP | +0.0081 |
| AE | ridge, mlp | 0.0144 | WSCP | +0.0129 |
| CD | svr, xgb | 0.0117 | WSCP | +0.0052 |

## Notes

- The paper tuned the SVM's kernel width and picked inputs by sensitivity analysis; our SVR uses fixed settings and all 11 inputs.
- Copies of a wine stay on one side in the CFA run; the reproduction splits at random, as the paper did.
- 4,898 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# MED-11: Hepatitis C stage from blood tests

Run 2026-12-13 05:53 (1.12 min). 615 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Hoffmann G., Bietenbeck A., Lichtinghagen R., Klawonn F. (2018). Using machine learning techniques to generate laboratory diagnostic pathways: a case study. Journal of Laboratory and Precision Medicine 3, 58

## What was done, in order

1. **Split.** One random split (seed 0): 492 training items and 123 test items (12 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.1856; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.6739, test **0.5363**.
- CFA's choice (chosen on training): **WRCDS of AE** (logistic regression, neural network (MLP)): training 0.6739, test **0.5469**.
- No skill on the test part (the training class shares): 0.1861.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0436]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5677 (XGBoost), best combination 0.5853 (ARC of AD).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 0, behind in 6; mean difference **+0.0143** (sd 0.0668); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.37, p = 0.721: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+mlp, test 0.5469; difference [+0.0000, +0.0436]: no gain shown.

On the test part, 86 of 156 combinations score better than the best single model, and 39 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 12 of 26 | 17 of 26 |
| Diversity strength | 5 of 26 | 19 of 26 |
| Performance | 16 of 26 | 17 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5363 (lr (ASC)) | mean 0.5441, range 0.4162 to 0.7663 |
| CFA's choice, test | 0.5469 (WRCDS of lr+mlp) | mean 0.5585, range 0.4282 to 0.7781 |
| CFA minus best single | +0.0105, 95% CI [+0.0000, +0.0436] | mean +0.0143, sd 0.0668, range -0.0767 to +0.1608 |
| Verdict | no gain shown | CFA ahead in 5, tied in 0, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.37, p = 0.721: no gain shown |

Between splits the best single model's test macro F1 moved over 0.3501 and the difference over 0.2375 (one split's 95% interval is 0.1648 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.5363 | yes | WRCDS of lr+mlp | 0.5469 | +0.0105 [+0.0000, +0.0436] | no gain shown | 5 of 10 | 55% |
| 1 | xgb (ASC): 0.5476 | yes | WSCDS of xgb+mlp | 0.5310 | -0.0166 [-0.1000, +0.0325] | no gain shown | 5 of 10 | 6% |
| 2 | lr (ASC): 0.5159 | yes | WRCDS of lr+xgb | 0.4977 | -0.0182 [-0.0658, +0.0017] | no gain shown | 5 of 10 | 87% |
| 3 | lr (ASC): 0.4162 | yes | WRCP of lr+xgb+mlp | 0.5770 | +0.1608 [-0.0084, +0.3104] | no gain shown | 5 of 10 | 99% |
| 4 | xgb (ASC): 0.5652 | yes | WRCDS of lr+xgb+mlp | 0.6695 | +0.1044 [-0.0105, +0.2503] | no gain shown | 5 of 10 | 83% |
| 5 | xgb (ASC): 0.4493 | yes | WSCP of lr+knn+svm+xgb | 0.4412 | -0.0081 [-0.0689, +0.0427] | no gain shown | 5 of 10 | 44% |
| 6 | lr (ASC): 0.5288 | yes | WSCP of lr+knn+svm | 0.5688 | +0.0400 [-0.1178, +0.1940] | no gain shown | 5 of 10 | 87% |
| 7 | lr (ASC): 0.7663 | yes | WSCDS of lr+xgb | 0.7781 | +0.0118 [+0.0000, +0.0436] | no gain shown | 5 of 10 | 24% |
| 8 | xgb (ASC): 0.5048 | yes | ARC of lr+xgb+mlp | 0.4282 | -0.0767 [-0.2031, +0.0485] | no gain shown | 5 of 10 | 35% |
| 9 | xgb (ASC): 0.4717 | yes | WRCDS of lr+svm+xgb | 0.4617 | -0.0100 [-0.0521, +0.0364] | no gain shown | 5 of 10 | 33% |
| 10 | lr (ASC): 0.6833 | yes | WRCDS of lr+svm+xgb | 0.6430 | -0.0403 [-0.1501, +0.0329] | no gain shown | 5 of 10 | 40% |

## Beside the paper's numbers

| | Value |
|---|---|
| Hoffmann et al. 2018 build decision trees as diagnostic pathways; no single accuracy to compare could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.5363 |
| Ours: CFA's choice, chosen on training (test part) | 0.5469 |
| Ours over 11 splits: best single, mean | 0.5441 |
| Ours over 11 splits: CFA's choice, mean | 0.5585 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.6739 | 0.5363 | [0.3524, 0.6998] | - |
| cfa | WRCDS of lr, mlp | 0.6739 | 0.5469 | [0.3605, 0.7013] | [+0.0000, +0.0436] no gain shown |
| type:ASC | ASC of lr, mlp | 0.6199 | 0.5363 | [0.3524, 0.6998] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.6243 | 0.5800 | [0.4197, 0.7183] | [-0.0321, +0.1518] no gain shown |
| type:WSCDS | WSCDS of lr, mlp | 0.6199 | 0.5363 | [0.3524, 0.6998] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, mlp | 0.6739 | 0.5469 | [0.3605, 0.7013] | [+0.0000, +0.0436] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.6289 | 0.5125 | [0.3600, 0.6722] | [-0.1438, +0.0610] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.6243 | 0.5677 | [0.3966, 0.7122] | [-0.0353, +0.1417] no gain shown |
| k2 | WRCDS of lr, mlp | 0.6739 | 0.5469 | [0.3605, 0.7013] | [+0.0000, +0.0436] no gain shown |
| k3 | WRCDS of lr, xgb, mlp | 0.6338 | 0.5677 | [0.3966, 0.7122] | [-0.0353, +0.1417] no gain shown |
| k4 | WRCDS of lr, svm, xgb, mlp | 0.6243 | 0.5677 | [0.3966, 0.7122] | [-0.0353, +0.1417] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.6019 | 0.5487 | [0.3706, 0.7103] | [+0.0000, +0.0422] no gain shown |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6739 | 0.6739 | 0.5363 | 0.5363 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.3590 | 0.3590 | 0.2783 | 0.2783 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.4724 | 0.4724 | 0.4817 | 0.4817 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.5476 | 0.5476 | 0.5677 | 0.5677 | yes | D | 3.0 |
| neural network (MLP) | neural network | 0.6169 | 0.6169 | 0.5458 | 0.5458 | yes | E | 3.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | lr (ASC): 0.9350 | WRCDS of lr+xgb: 0.9431 | [+0.0000, +0.0244] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.6066 | WRCP | +0.0176 |
| CE | svm, mlp | 0.6053 | WSCP | -0.0333 |
| BC | knn, svm | 0.5897 | WSCDS | +0.0000 |
| AC | lr, svm | 0.5650 | WSCP | -0.0485 |
| AE | lr, mlp | 0.0726 | WRCDS | +0.0011 |
| AD | lr, xgb | 0.0679 | WRCDS | +0.0052 |
| BE | knn, mlp | 0.0561 | WSCP | +0.0152 |
| BD | knn, xgb | 0.0442 | WSCP | -0.0190 |
| DE | xgb, mlp | 0.0426 | ASC | -0.0342 |
| AB | lr, knn | 0.0343 | WSCP | -0.0546 |

## Notes

- 31 laboratory values are missing: filled with the training median.
- Only 7 suspect blood donors: with an 80/20 split the test part has 1 or 2, so macro F1 moves a lot between splits.
- 615 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

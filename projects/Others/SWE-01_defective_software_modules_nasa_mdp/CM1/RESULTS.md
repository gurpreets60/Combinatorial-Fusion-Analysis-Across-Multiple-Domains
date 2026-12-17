# SWE-01: Defective software modules (NASA CM1)

Run 2026-12-13 07:41 (3.73 min). 327 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 261 training items and 66 test items (37 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples). 1 resamples miss a class, so the measure is undefined there; the intervals use the rest.
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7795, test **0.7543**.
- CFA's choice (chosen on training): **WSCP of CD** (SVM (RBF kernel), XGBoost): training 0.8128, test **0.7716**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1138, +0.1452]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7629 (logistic regression), best combination 0.7909 (ARC of CD).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 1, behind in 5; mean difference **+0.0057** (sd 0.0522); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.19, p = 0.856: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.7716; difference [-0.1138, +0.1452]: no gain shown.

On the test part, 55 of 156 combinations score better than the best single model, and 31 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 8 of 26 | 10 of 26 |
| Diversity strength | 5 of 26 | 11 of 26 |
| Performance | 10 of 26 | 11 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7543 (xgb (ASC)) | mean 0.7620, range 0.6616 to 0.9224 |
| CFA's choice, test | 0.7716 (WSCP of svm+xgb) | mean 0.7676, range 0.6530 to 0.8556 |
| CFA minus best single | +0.0172, 95% CI [-0.1138, +0.1452] | mean +0.0057, sd 0.0522, range -0.0668 to +0.0819 |
| Verdict | no gain shown | CFA ahead in 5, tied in 1, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.19, p = 0.856: no gain shown |

Between splits the best single model's test AUC moved over 0.2608 and the difference over 0.1487 (one split's 95% interval is 0.1879 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7543 | yes | WSCP of svm+xgb | 0.7716 | +0.0172 [-0.1138, +0.1452] | no gain shown | 5 of 10 | 35% |
| 1 | lr (ASC): 0.8664 | yes | WRCDS of lr+knn+xgb+mlp | 0.8297 | -0.0366 [-0.0833, +0.0000] | no gain shown | 7 of 10 | 18% |
| 2 | xgb (ASC): 0.7565 | yes | ARC of lr+svm+xgb | 0.7349 | -0.0216 [-0.0711, +0.0282] | no gain shown | 4 of 10 | 0% |
| 3 | xgb (ASC): 0.7371 | yes | WSCP of svm+xgb | 0.7759 | +0.0388 [-0.0517, +0.1452] | no gain shown | 7 of 10 | 78% |
| 4 | xgb (ASC): 0.8276 | yes | ARC of xgb+mlp | 0.7931 | -0.0345 [-0.1016, +0.0328] | no gain shown | 2 of 10 | 0% |
| 5 | xgb (ASC): 0.6810 | yes | WSCP of knn+xgb | 0.7629 | +0.0819 [-0.0889, +0.2435] | no gain shown | 5 of 10 | 98% |
| 6 | xgb (ASC): 0.7026 | yes | WRCP of lr+xgb | 0.6530 | -0.0496 [-0.1410, +0.0357] | no gain shown | 5 of 10 | 11% |
| 7 | svm (ASC): 0.6616 | yes | ARC of knn+svm+xgb | 0.7177 | +0.0560 [-0.0412, +0.1613] | no gain shown | 6 of 10 | 84% |
| 8 | xgb (ASC): 0.6918 | yes | WSCDS of lr+svm+xgb+mlp | 0.7694 | +0.0776 [-0.0083, +0.1937] | no gain shown | 4 of 10 | 100% |
| 9 | xgb (ASC): 0.7802 | yes | WSCP of lr+knn+xgb | 0.7802 | +0.0000 [-0.0751, +0.0703] | no gain shown | 7 of 10 | 86% |
| 10 | xgb (ASC): 0.9224 | yes | WSCDS of svm+xgb+mlp | 0.8556 | -0.0668 [-0.2034, +0.0314] | no gain shown | 6 of 10 | 3% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.7543 |
| Ours: CFA's choice, chosen on training (test part) | 0.7716 |
| Ours over 11 splits: best single, mean | 0.7620 |
| Ours over 11 splits: CFA's choice, mean | 0.7676 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7795 | 0.7543 | [0.5403, 0.9278] | - |
| cfa | WSCP of svm, xgb | 0.8128 | 0.7716 | [0.5133, 0.9569] | [-0.1138, +0.1452] no gain shown |
| type:ASC | ASC of svm, xgb | 0.8117 | 0.7716 | [0.5133, 0.9537] | [-0.1148, +0.1504] no gain shown |
| type:ARC | ARC of knn, svm, xgb | 0.7770 | 0.7489 | [0.5254, 0.9298] | [-0.1188, +0.1066] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.8117 | 0.7716 | [0.5133, 0.9537] | [-0.1148, +0.1504] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.7818 | 0.7565 | [0.5234, 0.9377] | [-0.1107, +0.1111] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.8128 | 0.7716 | [0.5133, 0.9569] | [-0.1138, +0.1452] no gain shown |
| type:WRCP | WRCP of lr, knn, svm, xgb | 0.7755 | 0.7543 | [0.5320, 0.9321] | [-0.1096, +0.1042] no gain shown |
| k2 | WSCP of svm, xgb | 0.8128 | 0.7716 | [0.5133, 0.9569] | [-0.1138, +0.1452] no gain shown |
| k3 | WSCDS of lr, svm, xgb | 0.7953 | 0.7586 | [0.5044, 0.9591] | [-0.1139, +0.1008] no gain shown |
| k4 | WRCDS of lr, knn, svm, xgb | 0.7765 | 0.7629 | [0.5439, 0.9429] | [-0.0887, +0.1111] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.7527 | 0.7694 | [0.5555, 0.9418] | [-0.0721, +0.1025] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7100 | 0.7100 | 0.7629 | 0.7619 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6991 | 0.6991 | 0.6110 | 0.6099 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6889 | 0.6889 | 0.7565 | 0.7554 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7795 | 0.7795 | 0.7543 | 0.7565 | yes | D | 0.6 |
| neural network (MLP) | neural network | 0.5923 | 0.5923 | 0.7004 | 0.7026 | yes | E | 0.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.3443 | WSCP of svm+xgb: 0.2446 | [-0.2793, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.2577 | ARC | -0.0216 |
| BD | knn, xgb | 0.2476 | WRCDS | -0.0140 |
| AB | lr, knn | 0.2074 | ASC | -0.0625 |
| BE | knn, mlp | 0.1954 | WSCDS | -0.0754 |
| CD | svm, xgb | 0.1171 | WSCP | +0.0151 |
| CE | svm, mlp | 0.0935 | ARC | +0.0000 |
| AC | lr, svm | 0.0794 | WSCDS | -0.0065 |
| DE | xgb, mlp | 0.0729 | ARC | -0.0043 |
| AD | lr, xgb | 0.0684 | WSCDS | +0.0000 |
| AE | lr, mlp | 0.0303 | WSCP | -0.0216 |

## Notes

- 327 modules, 42 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

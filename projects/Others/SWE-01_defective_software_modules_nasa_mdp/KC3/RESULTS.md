# SWE-01: Defective software modules (NASA KC3)

Run 2026-12-13 07:37 (0.19 min). 194 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 155 training items and 39 test items (39 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.7455, test **0.6205**.
- CFA's choice (chosen on training): **WSCP of ABCD** (logistic regression, nearest neighbours, SVM (RBF kernel), XGBoost): training 0.7687, test **0.6562**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1082, +0.1706]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6964 (nearest neighbours), best combination 0.6964 (WSCDS of AB).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0404** (sd 0.0424); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.63, p = 0.135: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+knn+svm+xgb, test 0.6562; difference [-0.1082, +0.1706]: no gain shown.

On the test part, 31 of 66 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 11 | 3 of 11 |
| Diversity strength | 7 of 11 | 4 of 11 |
| Performance | 7 of 11 | 3 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6205 (svm (ASC)) | mean 0.6394, range 0.4241 to 0.8705 |
| CFA's choice, test | 0.6562 (WSCP of lr+knn+svm+xgb) | mean 0.6798, range 0.5312 to 0.8527 |
| CFA minus best single | +0.0357, 95% CI [-0.1082, +0.1706] | mean +0.0404, sd 0.0424, range -0.0179 to +0.1071 |
| Verdict | no gain shown | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.63, p = 0.135: no gain shown |

Between splits the best single model's test AUC moved over 0.4464 and the difference over 0.1250 (one split's 95% interval is 0.2343 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.6205 | yes | WSCP of lr+knn+svm+xgb | 0.6562 | +0.0357 [-0.1082, +0.1706] | no gain shown | 5 of 10 | 47% |
| 1 | knn (ASC): 0.5848 | yes | WSCP of knn+svm | 0.6250 | +0.0402 [-0.0593, +0.1296] | no gain shown | 2 of 10 | 100% |
| 2 | svm (ASC): 0.6161 | yes | WSCDS of knn+svm+xgb | 0.7232 | +0.1071 [+0.0101, +0.2273] | beat the best single model | 2 of 10 | 100% |
| 3 | xgb (ASC): 0.6384 | yes | ASC of lr+knn+svm+xgb | 0.6652 | +0.0268 [-0.0606, +0.1296] | no gain shown | 9 of 10 | 39% |
| 4 | lr (ASC): 0.8705 | yes | WSCP of lr+knn | 0.8527 | -0.0179 [-0.2353, +0.1618] | no gain shown | 4 of 6 | 76% |
| 5 | svm (ASC): 0.6250 | yes | WRCDS of knn+svm | 0.6562 | +0.0312 [-0.0605, +0.1575] | no gain shown | 3 of 10 | 91% |
| 6 | knn (ASC): 0.6518 | yes | WSCDS of knn+svm | 0.7277 | +0.0759 [-0.0858, +0.2787] | no gain shown | 4 of 10 | 97% |
| 7 | lr (ASC): 0.4241 | yes | WRCP of lr+svm | 0.5312 | +0.1071 [-0.0059, +0.2830] | no gain shown | 8 of 10 | 100% |
| 8 | knn (ASC): 0.7098 | yes | ASC of lr+knn+svm | 0.7545 | +0.0446 [-0.0235, +0.1452] | no gain shown | 5 of 10 | 87% |
| 9 | knn (ASC): 0.6317 | yes | WSCDS of knn+svm | 0.6161 | -0.0156 [-0.0806, +0.0321] | no gain shown | 2 of 6 | 0% |
| 10 | knn (ASC): 0.6607 | yes | WSCP of knn+svm | 0.6696 | +0.0089 [-0.0657, +0.0859] | no gain shown | 2 of 10 | 83% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.6205 |
| Ours: CFA's choice, chosen on training (test part) | 0.6562 |
| Ours over 11 splits: best single, mean | 0.6394 |
| Ours over 11 splits: CFA's choice, mean | 0.6798 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.7455 | 0.6205 | [0.3570, 0.8590] | - |
| cfa | WSCP of lr, knn, svm, xgb | 0.7687 | 0.6562 | [0.4043, 0.8840] | [-0.1082, +0.1706] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb | 0.7674 | 0.6562 | [0.4043, 0.8840] | [-0.1082, +0.1706] no gain shown |
| type:ARC | ARC of lr, knn, svm, xgb | 0.7682 | 0.6027 | [0.3357, 0.8704] | [-0.1946, +0.1340] no gain shown |
| type:WSCDS | WSCDS of lr, knn, svm, xgb | 0.7646 | 0.6518 | [0.3999, 0.8840] | [-0.1111, +0.1654] no gain shown |
| type:WRCDS | WRCDS of lr, knn, svm, xgb | 0.7666 | 0.6027 | [0.3425, 0.8611] | [-0.2001, +0.1313] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb | 0.7687 | 0.6562 | [0.4043, 0.8840] | [-0.1082, +0.1706] no gain shown |
| type:WRCP | WRCP of lr, knn, svm, xgb | 0.7668 | 0.6027 | [0.3357, 0.8704] | [-0.1946, +0.1340] no gain shown |
| k2 | WRCP of lr, svm | 0.7644 | 0.6205 | [0.3736, 0.8647] | [-0.2237, +0.1795] no gain shown |
| k3 | ARC of lr, knn, svm | 0.7670 | 0.6295 | [0.3911, 0.8643] | [-0.1718, +0.1690] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.7687 | 0.6562 | [0.4043, 0.8840] | [-0.1082, +0.1706] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7417 | 0.7417 | 0.5357 | 0.5536 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6810 | 0.6810 | 0.6942 | 0.6964 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7455 | 0.7455 | 0.6205 | 0.6161 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7274 | 0.7274 | 0.5446 | 0.5536 | yes | D | 0.5 |
| neural network (MLP) | neural network | 0.6281 | 0.6281 | 0.5312 | 0.5357 | yes |  | 0.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb | lr (ASC): -0.0446 | ARC of lr+knn+xgb: 0.2362 | [-0.0428, +0.6398] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.1513 | WSCP | -0.0424 |
| CD | svm, xgb | 0.1371 | WRCDS | -0.0357 |
| AB | lr, knn | 0.1272 | WSCP | -0.0201 |
| BC | knn, svm | 0.1251 | WRCDS | -0.0424 |
| AC | lr, svm | 0.0967 | WRCP | +0.0000 |
| AD | lr, xgb | 0.0649 | WRCP | +0.0089 |

## Notes

- 194 modules, 36 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

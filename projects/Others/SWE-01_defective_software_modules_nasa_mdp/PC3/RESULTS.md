# SWE-01: Defective software modules (NASA PC3)

Run 2026-12-13 07:44 (0.48 min). 1,077 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 861 training items and 216 test items (37 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = XGBoost. The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.8225, test **0.8005**.
- CFA's choice (chosen on training): **ARC of AB** (SVM (RBF kernel), XGBoost): training 0.7766, test **0.7997**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0910, +0.0756]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8416 (nearest neighbours), best combination 0.7997 (ARC of AB).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0120** (sd 0.0273); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.75, p = 0.470: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm+mlp, test 0.8080; difference [-0.0245, +0.0388]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8005 (lr (ASC)) | mean 0.8180, range 0.7639 to 0.8765 |
| CFA's choice, test | 0.7997 (ARC of svm+xgb) | mean 0.8300, range 0.7774 to 0.8660 |
| CFA minus best single | -0.0008, 95% CI [-0.0910, +0.0756] | mean +0.0120, sd 0.0273, range -0.0231 to +0.0664 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.75, p = 0.470: no gain shown |

Between splits the best single model's test AUC moved over 0.1127 and the difference over 0.0896 (one split's 95% interval is 0.1254 wide on average). The best single model was among the selected models in 1 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.8005 | no | ARC of svm+xgb | 0.7997 | -0.0008 [-0.0910, +0.0756] | no gain shown | 1 of 10 | 0% |
| 1 | lr (ASC): 0.8140 | no | WSCP of knn+svm+xgb | 0.8413 | +0.0272 [-0.0367, +0.1067] | no gain shown | 2 of 10 | 62% |
| 2 | lr (ASC): 0.8713 | no | ARC of xgb+mlp | 0.8595 | -0.0118 [-0.0653, +0.0413] | no gain shown | 1 of 10 | 0% |
| 3 | mlp (ASC): 0.8471 | no | WRCDS of knn+xgb | 0.8600 | +0.0128 [-0.0410, +0.0716] | no gain shown | 2 of 10 | 17% |
| 4 | mlp (ASC): 0.8765 | no | WRCDS of lr+xgb | 0.8660 | -0.0106 [-0.0422, +0.0197] | no gain shown | 4 of 10 | 2% |
| 5 | mlp (ASC): 0.8134 | yes | WSCDS of xgb+mlp | 0.7995 | -0.0139 [-0.0348, +0.0076] | no gain shown | 2 of 10 | 0% |
| 6 | lr (ASC): 0.8377 | no | WRCP of knn+xgb | 0.8654 | +0.0276 [-0.0212, +0.0750] | no gain shown | 2 of 10 | 62% |
| 7 | mlp (ASC): 0.7764 | no | WRCDS of knn+xgb | 0.7931 | +0.0167 [-0.1212, +0.1442] | no gain shown | 2 of 10 | 29% |
| 8 | lr (ASC): 0.7639 | no | WRCP of knn+xgb | 0.8303 | +0.0664 [-0.0122, +0.1458] | no gain shown | 2 of 10 | 75% |
| 9 | lr (ASC): 0.7964 | no | WRCDS of knn+xgb | 0.8379 | +0.0415 [-0.0044, +0.0956] | no gain shown | 2 of 10 | 62% |
| 10 | lr (ASC): 0.8005 | no | ARC of knn+xgb | 0.7774 | -0.0231 [-0.0900, +0.0359] | no gain shown | 1 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.8005 |
| Ours: CFA's choice, chosen on training (test part) | 0.7997 |
| Ours over 11 splits: best single, mean | 0.8180 |
| Ours over 11 splits: CFA's choice, mean | 0.8300 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8225 | 0.8005 | [0.7186, 0.8732] | - |
| cfa | ARC of svm, xgb | 0.7766 | 0.7997 | [0.7023, 0.8845] | [-0.0910, +0.0756] no gain shown |
| type:ASC | ASC of svm, xgb | 0.7717 | 0.7721 | [0.6468, 0.8819] | [-0.1372, +0.0666] no gain shown |
| type:ARC | ARC of svm, xgb | 0.7766 | 0.7997 | [0.7023, 0.8845] | [-0.0910, +0.0756] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.7717 | 0.7721 | [0.6468, 0.8819] | [-0.1372, +0.0666] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.7766 | 0.7997 | [0.7023, 0.8845] | [-0.0910, +0.0756] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.7731 | 0.7743 | [0.6527, 0.8814] | [-0.1338, +0.0667] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.7748 | 0.7985 | [0.6997, 0.8846] | [-0.0923, +0.0746] no gain shown |
| k2 | ARC of svm, xgb | 0.7766 | 0.7997 | [0.7023, 0.8845] | [-0.0910, +0.0756] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8225 | 0.8225 | 0.8005 | 0.7997 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.7829 | 0.7829 | 0.8415 | 0.8416 | yes |  | 0.0 |
| SVM (RBF kernel) | kernel | 0.7260 | 0.7260 | 0.7253 | 0.7255 | yes | A | 0.1 |
| XGBoost | boosted trees | 0.7880 | 0.7880 | 0.8305 | 0.8304 | yes | B | 1.9 |
| neural network (MLP) | neural network | 0.8085 | 0.8085 | 0.8328 | 0.8322 | yes |  | 1.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | svm, xgb | lr (ASC): 0.2657 | WRCP of svm+xgb: 0.2780 | [-0.1812, +0.1895] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, xgb | 0.1644 | ARC | -0.0308 |

## Notes

- 1,077 modules, 134 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

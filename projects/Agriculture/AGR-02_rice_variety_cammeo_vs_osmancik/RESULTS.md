# AGR-02: Rice variety (Cammeo vs Osmancik)

Run 2026-12-13 06:50 (1.96 min). 3,810 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cinar I., Koklu M. (2019). Classification of rice varieties using artificial intelligence methods. International Journal of Intelligent Systems and Applications in Engineering 7(3), 188-194

## What was done, in order

1. **Split.** One random split (seed 0): 3,048 training items and 762 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5722; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.9321, test **0.9173**.
- CFA's choice (chosen on training): **WRCDS of AC** (logistic regression, SVM (RBF kernel)): training 0.9318, test **0.9199**.
- No skill on the test part (the training class shares): 0.5722.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0079, +0.0132]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9239 (nearest neighbours), best combination 0.9265 (ARC of BC).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 3, behind in 3; mean difference **-0.0002** (sd 0.0036); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.11, p = 0.911: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+svm, test 0.9199; difference [-0.0079, +0.0132]: no gain shown.

On the test part, 129 of 156 combinations score better than the best single model, and 14 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 21 of 26 | 22 of 26 |
| Diversity strength | 22 of 26 | 20 of 26 |
| Performance | 22 of 26 | 22 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9173 (lr (ASC)) | mean 0.9290, range 0.9173 to 0.9475 |
| CFA's choice, test | 0.9199 (WRCDS of lr+svm) | mean 0.9288, range 0.9199 to 0.9475 |
| CFA minus best single | +0.0026, 95% CI [-0.0079, +0.0132] | mean -0.0002, sd 0.0036, range -0.0066 to +0.0039 |
| Verdict | no gain shown | CFA ahead in 5, tied in 3, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.11, p = 0.911: no gain shown |

Between splits the best single model's test accuracy moved over 0.0302 and the difference over 0.0105 (one split's 95% interval is 0.0159 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.9173 | yes | WRCDS of lr+svm | 0.9199 | +0.0026 [-0.0079, +0.0132] | no gain shown | 5 of 10 | 83% |
| 1 | mlp (ASC): 0.9475 | yes | WSCDS of knn+svm | 0.9475 | +0.0000 [-0.0066, +0.0066] | no gain shown | 5 of 10 | 4% |
| 2 | lr (ASC): 0.9213 | yes | WRCDS of lr+svm+xgb+mlp | 0.9252 | +0.0039 [-0.0039, +0.0131] | no gain shown | 5 of 10 | 21% |
| 3 | lr (ASC): 0.9370 | yes | WRCDS of lr+knn | 0.9318 | -0.0052 [-0.0144, +0.0026] | no gain shown | 5 of 10 | 40% |
| 4 | lr (ASC): 0.9409 | yes | ASC of lr+mlp | 0.9370 | -0.0039 [-0.0092, +0.0000] | no gain shown | 5 of 10 | 3% |
| 5 | svm (ASC): 0.9304 | yes | WSCP of lr+svm | 0.9304 | +0.0000 [-0.0092, +0.0092] | no gain shown | 5 of 10 | 57% |
| 6 | lr (ASC): 0.9291 | yes | WRCDS of lr+xgb | 0.9226 | -0.0066 [-0.0157, +0.0026] | no gain shown | 5 of 10 | 17% |
| 7 | mlp (ASC): 0.9265 | yes | ASC of lr+knn+mlp | 0.9304 | +0.0039 [-0.0039, +0.0118] | no gain shown | 5 of 10 | 73% |
| 8 | mlp (ASC): 0.9226 | yes | WRCDS of lr+xgb+mlp | 0.9226 | +0.0000 [-0.0092, +0.0092] | no gain shown | 5 of 10 | 44% |
| 9 | svm (ASC): 0.9213 | yes | ASC of lr+svm | 0.9226 | +0.0013 [-0.0052, +0.0079] | no gain shown | 5 of 10 | 20% |
| 10 | knn (ASC): 0.9252 | yes | WRCDS of lr+knn+xgb | 0.9265 | +0.0013 [-0.0052, +0.0079] | no gain shown | 5 of 10 | 78% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cinar & Koklu 2019 (abstract), 10-fold cross-validation, accuracy: logistic regression | 0.9302 |
| ... multi-layer perceptron | 0.9286 |
| ... SVM | 0.9283 |
| ... decision tree | 0.9249 |
| ... random forest | 0.9239 |
| ... naive Bayes | 0.9171 |
| ... k nearest neighbours | 0.8858 |
| Reproduced here: our lr, 10-fold cross-validation (their set-up) | accuracy 0.9281 (sd 0.0081) |
| Reproduced here: our mlp, 10-fold cross-validation (their set-up) | accuracy 0.9310 (sd 0.0088) |
| Reproduced here: our svm, 10-fold cross-validation (their set-up) | accuracy 0.9294 (sd 0.0095) |
| Reproduced here: our knn, 10-fold cross-validation (their set-up) | accuracy 0.9247 (sd 0.0124) |
| Ours: best single, chosen on training (test part) | 0.9173 |
| Ours: CFA's choice, chosen on training (test part) | 0.9199 |
| Ours over 11 splits: best single, mean | 0.9290 |
| Ours over 11 splits: CFA's choice, mean | 0.9288 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9321 | 0.9173 | [0.8963, 0.9370] | - |
| cfa | WRCDS of lr, svm | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| type:ASC | ASC of lr, svm, mlp | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| type:ARC | ARC of lr, mlp | 0.9311 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.9311 | 0.9239 | [0.9055, 0.9436] | [+0.0000, +0.0131] no gain shown |
| type:WRCDS | WRCDS of lr, svm | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| type:WSCP | WSCP of lr, svm, mlp | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| type:WRCP | WRCP of lr, mlp | 0.9314 | 0.9213 | [0.9016, 0.9409] | [-0.0066, +0.0144] no gain shown |
| k2 | WRCDS of lr, svm | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| k3 | ASC of lr, svm, mlp | 0.9318 | 0.9199 | [0.9003, 0.9396] | [-0.0079, +0.0132] no gain shown |
| k4 | ARC of lr, knn, svm, mlp | 0.9311 | 0.9226 | [0.9029, 0.9423] | [-0.0066, +0.0171] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.9298 | 0.9186 | [0.8976, 0.9383] | [-0.0052, +0.0092] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9321 | 0.9321 | 0.9173 | 0.9173 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.9265 | 0.9265 | 0.9239 | 0.9226 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9308 | 0.9308 | 0.9239 | 0.9239 | yes | C | 0.2 |
| XGBoost | boosted trees | 0.9173 | 0.9173 | 0.9108 | 0.9108 | yes | D | 1.3 |
| neural network (MLP) | neural network | 0.9304 | 0.9304 | 0.9213 | 0.9213 | yes | E | 2.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | lr (ASC): 0.9752 | ASC of lr+mlp: 0.9751 | [-0.0004, +0.0003] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1496 | ARC | -0.0013 |
| CE | svm, mlp | 0.1245 | WRCDS | -0.0026 |
| BC | knn, svm | 0.1221 | WSCDS | +0.0000 |
| AC | lr, svm | 0.1184 | WRCDS | -0.0039 |
| BD | knn, xgb | 0.0490 | WRCDS | -0.0079 |
| AD | lr, xgb | 0.0451 | WRCDS | +0.0013 |
| DE | xgb, mlp | 0.0358 | WRCDS | -0.0013 |
| BE | knn, mlp | 0.0192 | WRCDS | -0.0013 |
| AE | lr, mlp | 0.0127 | WRCP | +0.0000 |
| AB | lr, knn | 0.0127 | ARC | +0.0000 |

## Notes

- The published models are within 1.5 points of each other (except k-NN): a natural test for CFA.
- 3,810 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

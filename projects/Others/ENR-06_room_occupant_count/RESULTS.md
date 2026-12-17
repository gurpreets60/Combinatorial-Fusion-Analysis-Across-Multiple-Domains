# ENR-06: Room occupant count

Run 2026-12-13 07:12 (11.26 min). 10,129 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Singh A.P., Jain V., Chaudhari S., Kraemer F.A., Werner S., Garg V. (2018). Machine learning-based occupancy estimation using multivariate sensor nodes. IEEE Globecom Workshops (GC Wkshps 2018)

## What was done, in order

1. **Split.** One random split (seed 0): 8,159 training items and 1,970 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.2230; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9663, test **0.7277**.
- CFA's choice (chosen on training): **WSCDS of ABCDE** (logistic regression, nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9733, test **0.7263**.
- No skill on the test part (the training class shares): 0.2285.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0148, +0.0075]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7466 (logistic regression), best combination 0.7674 (ARC of AC).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **-0.0120** (sd 0.0332); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.63, p = 0.544: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+svm+xgb+mlp, test 0.7263; difference [-0.0148, +0.0075]: no gain shown.

On the test part, 57 of 156 combinations score better than the best single model, and 19 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 5 of 26 | 16 of 26 |
| Diversity strength | 5 of 26 | 12 of 26 |
| Performance | 6 of 26 | 13 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7277 (svm (ASC)) | mean 0.8809, range 0.7277 to 0.9853 |
| CFA's choice, test | 0.7263 (WSCDS of lr+knn+svm+xgb+mlp) | mean 0.8689, range 0.7263 to 0.9757 |
| CFA minus best single | -0.0014, 95% CI [-0.0148, +0.0075] | mean -0.0120, sd 0.0332, range -0.0860 to +0.0340 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 5, worse: 4 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.63, p = 0.544: no gain shown |

Between splits the best single model's test macro F1 moved over 0.2576 and the difference over 0.1200 (one split's 95% interval is 0.0285 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.7277 | yes | WSCDS of lr+knn+svm+xgb+mlp | 0.7263 | -0.0014 [-0.0148, +0.0075] | no gain shown | 6 of 10 | 37% |
| 1 | svm (ASC): 0.9853 | yes | WRCP of knn+svm+xgb+mlp | 0.9580 | -0.0273 [-0.0405, -0.0154] | worse than the best single model | 6 of 10 | 1% |
| 2 | svm (ASC): 0.9658 | yes | ARC of lr+svm | 0.9688 | +0.0030 [-0.0066, +0.0119] | no gain shown | 6 of 10 | 51% |
| 3 | svm (ASC): 0.9674 | yes | WSCDS of svm+xgb+mlp | 0.9757 | +0.0082 [+0.0000, +0.0174] | beat the best single model | 5 of 10 | 57% |
| 4 | mlp (ASC): 0.9293 | yes | ASC of knn+mlp | 0.9632 | +0.0340 [+0.0193, +0.0490] | beat the best single model | 6 of 10 | 95% |
| 5 | svm (ASC): 0.9658 | yes | ARC of svm+xgb | 0.9147 | -0.0511 [-0.0716, -0.0321] | worse than the best single model | 6 of 10 | 63% |
| 6 | svm (ASC): 0.7326 | yes | WSCDS of lr+knn+svm+xgb+mlp | 0.7363 | +0.0038 [-0.0109, +0.0190] | no gain shown | 6 of 10 | 33% |
| 7 | svm (ASC): 0.7326 | yes | ASC of lr+knn+svm | 0.7345 | +0.0019 [-0.0121, +0.0157] | no gain shown | 6 of 10 | 38% |
| 8 | svm (ASC): 0.9853 | yes | WRCP of knn+svm+xgb+mlp | 0.9610 | -0.0243 [-0.0367, -0.0143] | worse than the best single model | 6 of 10 | 0% |
| 9 | svm (ASC): 0.7326 | yes | WSCDS of lr+knn+svm+mlp | 0.7392 | +0.0067 [-0.0090, +0.0249] | no gain shown | 6 of 10 | 44% |
| 10 | svm (ASC): 0.9658 | yes | ARC of svm+xgb | 0.8797 | -0.0860 [-0.1099, -0.0630] | worse than the best single model | 6 of 10 | 54% |

## Beside the paper's numbers

| | Value |
|---|---|
| Singh et al. 2018 (abstract): best accuracy | 0.984 |
| ... best F1 | 0.953 |
| Reproduced here: our random forest, 5 random 80/20 splits of readings (neighbours on both sides) | accuracy 0.9976 (sd 0.0011), macro F1 0.9918 (sd 0.0036) |
| Ours: best single, chosen on training (test part) | 0.7277 |
| Ours: CFA's choice, chosen on training (test part) | 0.7263 |
| Ours over 11 splits: best single, mean | 0.8809 |
| Ours over 11 splits: CFA's choice, mean | 0.8689 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9663 | 0.7277 | [0.6986, 0.7591] | - |
| cfa | WSCDS of lr, knn, svm, xgb, mlp | 0.9733 | 0.7263 | [0.6967, 0.7565] | [-0.0148, +0.0075] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb, mlp | 0.9708 | 0.7160 | [0.6893, 0.7473] | [-0.0342, +0.0095] no gain shown |
| type:ARC | ARC of lr, knn, svm | 0.9715 | 0.7276 | [0.6982, 0.7591] | [-0.0006, +0.0001] no gain shown |
| type:WSCDS | WSCDS of lr, knn, svm, xgb, mlp | 0.9733 | 0.7263 | [0.6967, 0.7565] | [-0.0148, +0.0075] no gain shown |
| type:WRCDS | WRCDS of lr, knn, svm | 0.9722 | 0.7276 | [0.6982, 0.7591] | [-0.0006, +0.0001] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb, mlp | 0.9708 | 0.7160 | [0.6893, 0.7473] | [-0.0342, +0.0095] no gain shown |
| type:WRCP | WRCP of lr, knn, svm, xgb, mlp | 0.9701 | 0.7212 | [0.6935, 0.7549] | [-0.0302, +0.0172] no gain shown |
| k2 | ASC of lr, xgb | 0.9685 | 0.7233 | [0.6930, 0.7548] | [-0.0325, +0.0249] no gain shown |
| k3 | WRCDS of lr, knn, svm | 0.9722 | 0.7276 | [0.6982, 0.7591] | [-0.0006, +0.0001] no gain shown |
| k4 | WSCDS of lr, knn, svm, mlp | 0.9722 | 0.7296 | [0.7002, 0.7617] | [-0.0127, +0.0167] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9733 | 0.7263 | [0.6967, 0.7565] | [-0.0148, +0.0075] no gain shown |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9629 | 0.9629 | 0.7466 | 0.7466 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.9394 | 0.9394 | 0.7354 | 0.7354 | yes | B | 0.4 |
| SVM (RBF kernel) | kernel | 0.9663 | 0.9663 | 0.7277 | 0.7277 | yes | C | 0.6 |
| XGBoost | boosted trees | 0.9206 | 0.9206 | 0.6962 | 0.6962 | yes | D | 363.9 |
| neural network (MLP) | neural network | 0.9563 | 0.9563 | 0.6941 | 0.6941 | yes | E | 19.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | svm (ASC): 0.9548 | WSCDS of lr+knn+svm+xgb+mlp: 0.9553 | [-0.0010, +0.0020] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.1848 | WSCDS | -0.0077 |
| CE | svm, mlp | 0.1843 | WSCDS | +0.0000 |
| CD | svm, xgb | 0.1820 | WSCDS | +0.0000 |
| AC | lr, svm | 0.1772 | WSCDS | -0.0189 |
| BE | knn, mlp | 0.0759 | WSCP | -0.0194 |
| BD | knn, xgb | 0.0464 | ASC | -0.0027 |
| AB | lr, knn | 0.0450 | ASC | -0.0112 |
| DE | xgb, mlp | 0.0331 | WSCDS | -0.0079 |
| AE | lr, mlp | 0.0328 | ASC | -0.0525 |
| AD | lr, xgb | 0.0129 | ASC | -0.0233 |

## Notes

- People were in the room on three of the seven days only, so whole days cannot be held out; hours can.
- The rarest count has 459 readings: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

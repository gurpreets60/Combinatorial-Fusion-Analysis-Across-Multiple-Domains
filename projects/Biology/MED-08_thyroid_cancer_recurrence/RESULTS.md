# MED-08: Thyroid-cancer recurrence

Run 2026-12-13 05:51 (0.52 min). 383 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Borzooei S., Briganti G., Golparian M., Lechien J.R., Tarokhian A. (2024). Machine learning for risk stratification of thyroid cancer patients: a 15-year cohort study. European Archives of Oto-Rhino-Laryngology 281, 2095-2104

## What was done, in order

1. **Split.** One random split (seed 0): 306 training items and 77 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7190; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9641, test **0.9740**.
- CFA's choice (chosen on training): **ARC of ACD** (logistic regression, SVM (RBF kernel), XGBoost): training 0.9706, test **0.9740**.
- No skill on the test part (the training class shares): 0.7143.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9740 (logistic regression), best combination 0.9740 (ASC of AC).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 7, behind in 0; mean difference **+0.0083** (sd 0.0120); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.18, p = 0.267: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+svm+xgb, test 0.9740; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9740 (svm (ASC)) | mean 0.9622, range 0.9351 to 1.0000 |
| CFA's choice, test | 0.9740 (ARC of lr+svm+xgb) | mean 0.9705, range 0.9351 to 1.0000 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0083, sd 0.0120, range +0.0000 to +0.0260 |
| Verdict | no gain shown | CFA ahead in 4, tied in 7, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.18, p = 0.267: no gain shown |

Between splits the best single model's test accuracy moved over 0.0649 and the difference over 0.0260 (one split's 95% interval is 0.0283 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9740 | yes | ARC of lr+svm+xgb | 0.9740 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 0% |
| 1 | svm (ASC): 0.9740 | yes | ARC of svm+xgb | 1.0000 | +0.0260 [+0.0000, +0.0649] | no gain shown | 2 of 10 | 62% |
| 2 | xgb (ASC): 0.9610 | yes | ASC of lr+xgb | 0.9610 | +0.0000 [-0.0390, +0.0390] | no gain shown | 7 of 10 | 15% |
| 3 | lr (ASC): 0.9740 | no | ASC of svm+xgb | 0.9740 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 4 | lr (ASC): 1.0000 | yes | ASC of lr+svm | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 0% |
| 5 | xgb (ASC): 0.9481 | yes | ASC of svm+xgb | 0.9740 | +0.0260 [+0.0000, +0.0649] | no gain shown | 6 of 10 | 60% |
| 6 | xgb (ASC): 0.9481 | no | ARC of svm+mlp | 0.9610 | +0.0130 [+0.0000, +0.0390] | no gain shown | 1 of 10 | 100% |
| 7 | svm (ASC): 0.9610 | yes | ARC of svm+xgb | 0.9610 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 12% |
| 8 | svm (ASC): 0.9610 | yes | ASC of svm+xgb | 0.9870 | +0.0260 [+0.0000, +0.0649] | no gain shown | 2 of 10 | 83% |
| 9 | svm (ASC): 0.9351 | yes | ARC of lr+svm | 0.9351 | +0.0000 [+0.0000, +0.0000] | no gain shown | 7 of 10 | 0% |
| 10 | svm (ASC): 0.9481 | yes | ASC of lr+svm | 0.9481 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Borzooei et al. 2024: several classifiers on the same 383 patients; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9740 |
| Ours: CFA's choice, chosen on training (test part) | 0.9740 |
| Ours over 11 splits: best single, mean | 0.9622 |
| Ours over 11 splits: CFA's choice, mean | 0.9705 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9641 | 0.9740 | [0.9351, 1.0000] | - |
| cfa | ARC of lr, svm, xgb | 0.9706 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of lr, svm | 0.9673 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of lr, svm, xgb | 0.9706 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of svm, xgb, mlp | 0.9706 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9673 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of lr, svm | 0.9673 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, svm | 0.9673 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k2 | ASC of lr, svm | 0.9673 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | ARC of lr, svm, xgb | 0.9706 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9706 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9608 | 0.9740 | [0.9351, 1.0000] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9608 | 0.9608 | 0.9740 | 0.9740 | yes | A | 0.5 |
| nearest neighbours | neighbours | 0.9183 | 0.9183 | 0.8961 | 0.8961 | yes | B | 0.4 |
| SVM (RBF kernel) | kernel | 0.9641 | 0.9641 | 0.9740 | 0.9740 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9542 | 0.9542 | 0.9740 | 0.9740 | yes | D | 3.7 |
| neural network (MLP) | neural network | 0.9444 | 0.9444 | 0.9610 | 0.9610 | yes | E | 2.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | svm (ASC): 0.9884 | ASC of knn+svm+xgb: 0.9893 | [-0.0041, +0.0079] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1553 | ARC | +0.0000 |
| CE | svm, mlp | 0.1366 | ARC | -0.0130 |
| BD | knn, xgb | 0.1323 | ASC | -0.0519 |
| BE | knn, mlp | 0.1305 | ASC | -0.0260 |
| BC | knn, svm | 0.1270 | WSCDS | -0.0909 |
| AC | lr, svm | 0.1124 | ASC | +0.0000 |
| AB | lr, knn | 0.0961 | ASC | -0.0519 |
| AD | lr, xgb | 0.0666 | WRCDS | +0.0000 |
| AE | lr, mlp | 0.0449 | ASC | -0.0130 |
| DE | xgb, mlp | 0.0429 | ASC | +0.0000 |

## Notes

- Every input but age is a category (one-hot encoded).
- 'Response' (to the first treatment) is measured after treatment; it is kept, as in the data set and the paper, but it makes this a follow-up prediction rather than one at diagnosis.
- 383 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

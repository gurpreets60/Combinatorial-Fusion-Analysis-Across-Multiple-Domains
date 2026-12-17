# VIS-05: Handwritten digits, all six feature sets pooled (five models)

Run 2026-12-13 22:37 (7.81 min). 2,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Jain A.K., Duin R.P.W., Mao J. (2000). Statistical pattern recognition: a review. IEEE Transactions on Pattern Analysis and Machine Intelligence 22(1), 4-37 (Section 6.4)

## What was done, in order

1. **Split.** One random split (seed 0): 1,600 training items and 400 test items (649 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.9844, test **0.9850**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.9888, test **0.9975**.
- No skill on the test part (the training class shares): 0.1000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0025, +0.0250]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9925 (SVM (RBF kernel)), best combination 0.9975 (ASC of AD).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 1, behind in 2; mean difference **+0.0050** (sd 0.0057); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.50, p = 0.164: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9975; difference [+0.0025, +0.0250]: beat the best single model.

On the test part, 122 of 156 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 23 of 26 | 18 of 26 |
| Diversity strength | 24 of 26 | 16 of 26 |
| Performance | 23 of 26 | 18 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9850 (lr (ASC)) | mean 0.9820, range 0.9675 to 0.9925 |
| CFA's choice, test | 0.9975 (ASC of xgb+mlp) | mean 0.9870, range 0.9750 to 0.9975 |
| CFA minus best single | +0.0125, 95% CI [+0.0025, +0.0250] | mean +0.0050, sd 0.0057, range -0.0025 to +0.0125 |
| Verdict | beat the best single model | CFA ahead in 8, tied in 1, behind in 2 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.50, p = 0.164: no gain shown |

Between splits the best single model's test accuracy moved over 0.0250 and the difference over 0.0150 (one split's 95% interval is 0.0155 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.9850 | yes | ASC of xgb+mlp | 0.9975 | +0.0125 [+0.0025, +0.0250] | beat the best single model | 5 of 10 | 78% |
| 1 | lr (ASC): 0.9700 | yes | ASC of lr+xgb | 0.9750 | +0.0050 [-0.0050, +0.0150] | no gain shown | 8 of 10 | 94% |
| 2 | svm (ASC): 0.9675 | yes | ASC of knn+xgb | 0.9800 | +0.0125 [-0.0025, +0.0275] | no gain shown | 6 of 10 | 53% |
| 3 | svm (ASC): 0.9800 | yes | WRCDS of lr+knn+svm+xgb | 0.9875 | +0.0075 [+0.0000, +0.0175] | no gain shown | 5 of 10 | 45% |
| 4 | lr (ASC): 0.9825 | yes | WSCDS of knn+xgb | 0.9950 | +0.0125 [+0.0025, +0.0250] | beat the best single model | 5 of 10 | 94% |
| 5 | svm (ASC): 0.9925 | yes | ASC of svm+xgb | 0.9900 | -0.0025 [-0.0075, +0.0000] | no gain shown | 5 of 10 | 1% |
| 6 | svm (ASC): 0.9850 | yes | ASC of lr+knn+svm+xgb | 0.9875 | +0.0025 [-0.0050, +0.0101] | no gain shown | 5 of 10 | 46% |
| 7 | svm (ASC): 0.9750 | yes | ASC of lr+svm+xgb | 0.9800 | +0.0050 [+0.0000, +0.0125] | no gain shown | 8 of 10 | 92% |
| 8 | svm (ASC): 0.9925 | yes | ASC of lr+xgb | 0.9900 | -0.0025 [-0.0075, +0.0000] | no gain shown | 5 of 10 | 2% |
| 9 | lr (ASC): 0.9875 | yes | ASC of lr+knn+svm+xgb | 0.9875 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 10 | lr (ASC): 0.9850 | yes | ASC of lr+knn+xgb | 0.9875 | +0.0025 [-0.0050, +0.0100] | no gain shown | 5 of 10 | 63% |

## Beside the paper's numbers

| | Value |
|---|---|
| Jain et al. 2000, best overall error (trained combiner over the six feature sets; 500 training, 1,000 test) | 0.015 |
| Reproduced here: their set-up (500 training, 1,000 test), CFA over the six views | 2.60% error |
| Reproduced here: ... best single view model | 4.30% error (fac) |
| Reproduced here: ... best single model on all inputs pooled | 3.30% error (xgb) |
| Reproduced here: ... CFA over the five models on all inputs pooled | 1.60% error |
| Ours: best single, chosen on training (test part) | 0.9850 |
| Ours: CFA's choice, chosen on training (test part) | 0.9975 |
| Ours over 11 splits: best single, mean | 0.9820 |
| Ours over 11 splits: CFA's choice, mean | 0.9870 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9844 | 0.9850 | [0.9725, 0.9950] | - |
| cfa | ASC of xgb, mlp | 0.9888 | 0.9975 | [0.9925, 1.0000] | [+0.0025, +0.0250] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9888 | 0.9975 | [0.9925, 1.0000] | [+0.0025, +0.0250] beat the best single model |
| type:ARC | ARC of lr, knn, xgb | 0.9869 | 0.9875 | [0.9750, 0.9975] | [-0.0050, +0.0125] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9881 | 0.9975 | [0.9925, 1.0000] | [+0.0025, +0.0250] beat the best single model |
| type:WRCDS | WRCDS of lr, knn, xgb | 0.9875 | 0.9900 | [0.9800, 0.9975] | [-0.0050, +0.0150] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9888 | 0.9975 | [0.9925, 1.0000] | [+0.0025, +0.0250] beat the best single model |
| type:WRCP | WRCP of lr, knn, xgb | 0.9862 | 0.9875 | [0.9750, 0.9975] | [-0.0050, +0.0125] no gain shown |
| k2 | ASC of xgb, mlp | 0.9888 | 0.9975 | [0.9925, 1.0000] | [+0.0025, +0.0250] beat the best single model |
| k3 | ASC of lr, knn, xgb | 0.9881 | 0.9925 | [0.9850, 1.0000] | [+0.0000, +0.0175] no gain shown |
| k4 | ASC of lr, knn, xgb, mlp | 0.9875 | 0.9900 | [0.9800, 1.0000] | [+0.0000, +0.0125] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9869 | 0.9925 | [0.9850, 1.0000] | [+0.0000, +0.0175] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9844 | 0.9844 | 0.9850 | 0.9850 | yes | A | 1.6 |
| nearest neighbours | neighbours | 0.9762 | 0.9762 | 0.9825 | 0.9825 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9831 | 0.9831 | 0.9925 | 0.9925 | yes | C | 1.1 |
| XGBoost | boosted trees | 0.9806 | 0.9806 | 0.9900 | 0.9900 | yes | D | 42.2 |
| neural network (MLP) | neural network | 0.9819 | 0.9819 | 0.9850 | 0.9850 | yes | E | 1.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.9850 | ASC of xgb+mlp: 0.9975 | [+0.0025, +0.0250] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.8601 | ASC | -0.0050 |
| AC | lr, svm | 0.8593 | ASC | -0.0025 |
| CD | svm, xgb | 0.8466 | ASC | +0.0050 |
| BC | knn, svm | 0.8238 | ASC | +0.0000 |
| AB | lr, knn | 0.1009 | ASC | +0.0050 |
| BE | knn, mlp | 0.1002 | WSCDS | +0.0025 |
| BD | knn, xgb | 0.0664 | ASC | +0.0050 |
| AD | lr, xgb | 0.0456 | ASC | +0.0075 |
| DE | xgb, mlp | 0.0401 | ASC | +0.0075 |
| AE | lr, mlp | 0.0159 | ASC | -0.0025 |

## Notes

- Two designs on the same splits (seed 0 and 1-10): pooled/ (five models on all 649 inputs) and views/ (one model per feature set, the best of the five on the training part). The project's RESULTS.md compares them.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

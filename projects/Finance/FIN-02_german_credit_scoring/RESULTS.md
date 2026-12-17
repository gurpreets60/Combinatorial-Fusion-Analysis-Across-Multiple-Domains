# FIN-02: German credit scoring

Run 2026-12-13 05:10 (0.38 min). 1,000 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lessmann S., Baesens B., Seow H.-V., Thomas L.C. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring: an update of research. European Journal of Operational Research 247(1), 124-136 (10 x 2-fold cross-validation for this data set; accepted manuscript, Tables 5 and 6)

## What was done, in order

1. **Split.** One random split (seed 0): 800 training items and 200 test items (20 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost. The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.7914, test **0.7865**.
- CFA's choice (chosen on training): **WSCP of ABC** (logistic regression, SVM (RBF kernel), XGBoost): training 0.8044, test **0.8025**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0119, +0.0450]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8163 (SVM (RBF kernel)), best combination 0.8114 (WRCP of AB).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.0119** (sd 0.0177); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.15, p = 0.277: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+xgb+mlp, test 0.7865; difference [-0.0318, +0.0329]: no gain shown.

On the test part, 24 of 24 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7865 (lr (ASC)) | mean 0.7737, range 0.6765 to 0.8339 |
| CFA's choice, test | 0.8025 (WSCP of lr+svm+xgb) | mean 0.7856, range 0.6894 to 0.8385 |
| CFA minus best single | +0.0160, 95% CI [-0.0119, +0.0450] | mean +0.0119, sd 0.0177, range -0.0179 to +0.0539 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.15, p = 0.277: no gain shown |

Between splits the best single model's test AUC moved over 0.1574 and the difference over 0.0718 (one split's 95% interval is 0.0494 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.7865 | yes | WSCP of lr+svm+xgb | 0.8025 | +0.0160 [-0.0119, +0.0450] | no gain shown | 2 of 10 | 100% |
| 1 | lr (ASC): 0.8105 | yes | WRCDS of lr+svm+xgb | 0.8257 | +0.0152 [-0.0083, +0.0397] | no gain shown | 2 of 10 | 100% |
| 2 | svm (ASC): 0.7632 | yes | WRCP of knn+svm+xgb | 0.7454 | -0.0179 [-0.0456, +0.0089] | no gain shown | 2 of 10 | 25% |
| 3 | svm (ASC): 0.7755 | yes | ARC of svm+xgb | 0.7756 | +0.0001 [-0.0232, +0.0233] | no gain shown | 2 of 10 | 96% |
| 4 | svm (ASC): 0.7767 | yes | WRCDS of svm+xgb | 0.7945 | +0.0178 [-0.0087, +0.0450] | no gain shown | 2 of 10 | 96% |
| 5 | svm (ASC): 0.7529 | yes | WRCDS of svm+xgb | 0.7564 | +0.0036 [-0.0190, +0.0260] | no gain shown | 2 of 10 | 75% |
| 6 | mlp (ASC): 0.7714 | no | WRCDS of lr+svm+xgb | 0.8254 | +0.0539 [+0.0114, +0.0929] | beat the best single model | 3 of 10 | 100% |
| 7 | svm (ASC): 0.8339 | yes | ARC of lr+svm | 0.8385 | +0.0045 [-0.0108, +0.0209] | no gain shown | 2 of 10 | 88% |
| 8 | svm (ASC): 0.6765 | yes | WSCDS of lr+svm | 0.6894 | +0.0129 [-0.0043, +0.0308] | no gain shown | 2 of 10 | 100% |
| 9 | svm (ASC): 0.8008 | yes | WSCDS of lr+svm | 0.8044 | +0.0036 [-0.0159, +0.0212] | no gain shown | 2 of 10 | 100% |
| 10 | svm (ASC): 0.7632 | yes | WSCDS of lr+knn+svm+xgb | 0.7843 | +0.0211 [-0.0040, +0.0489] | no gain shown | 5 of 10 | 94% |

## Beside the paper's numbers

| | Value |
|---|---|
| Lessmann et al. 2015, logistic regression, AUC | 0.784 |
| ... SVM (RBF kernel) | 0.799 |
| ... k nearest neighbours | 0.772 |
| ... neural network | 0.791 |
| ... random forest | 0.789 |
| ... simple average of all their base models (AvgS; best heterogeneous ensemble on this data set) | 0.807 |
| Reproduced here: our lr, 10 x 2-fold cross-validation (their set-up) | AUC 0.7787 (sd 0.0176) |
| Reproduced here: our svm, 10 x 2-fold cross-validation (their set-up) | AUC 0.7775 (sd 0.0185) |
| Reproduced here: our knn, 10 x 2-fold cross-validation (their set-up) | AUC 0.7346 (sd 0.0231) |
| Ours: best single, chosen on training (test part) | 0.7865 |
| Ours: CFA's choice, chosen on training (test part) | 0.8025 |
| Ours over 11 splits: best single, mean | 0.7737 |
| Ours over 11 splits: CFA's choice, mean | 0.7856 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.7914 | 0.7865 | [0.7208, 0.8473] | - |
| cfa | WSCP of lr, svm, xgb | 0.8044 | 0.8025 | [0.7360, 0.8633] | [-0.0119, +0.0450] no gain shown |
| type:ASC | ASC of lr, svm, xgb | 0.8043 | 0.8025 | [0.7360, 0.8632] | [-0.0121, +0.0450] no gain shown |
| type:ARC | ARC of lr, svm, xgb | 0.8024 | 0.8043 | [0.7389, 0.8642] | [-0.0112, +0.0473] no gain shown |
| type:WSCDS | WSCDS of lr, svm, xgb | 0.8037 | 0.8056 | [0.7390, 0.8660] | [-0.0109, +0.0518] no gain shown |
| type:WRCDS | WRCDS of lr, svm, xgb | 0.8027 | 0.8018 | [0.7343, 0.8623] | [-0.0111, +0.0411] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.8044 | 0.8025 | [0.7360, 0.8633] | [-0.0119, +0.0450] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb | 0.8024 | 0.8043 | [0.7385, 0.8642] | [-0.0112, +0.0473] no gain shown |
| k2 | WSCP of lr, xgb | 0.8037 | 0.7919 | [0.7232, 0.8534] | [-0.0216, +0.0327] no gain shown |
| k3 | WSCP of lr, svm, xgb | 0.8044 | 0.8025 | [0.7360, 0.8633] | [-0.0119, +0.0450] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7914 | 0.7914 | 0.7865 | 0.7865 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7539 | 0.7539 | 0.7206 | 0.7206 | yes |  | 0.0 |
| SVM (RBF kernel) | kernel | 0.7850 | 0.7850 | 0.8161 | 0.8163 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.7868 | 0.7868 | 0.7596 | 0.7595 | yes | C | 0.9 |
| neural network (MLP) | neural network | 0.7723 | 0.7723 | 0.7798 | 0.7792 | yes |  | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| Brier score | lr, svm, xgb | lr (ARC): 0.1657 | WRCDS of lr+svm+xgb: 0.1597 | [-0.0029, +0.0156] no gain shown |
| accuracy | lr, svm, xgb | xgb (ASC): 0.7500 | WRCDS of lr+xgb: 0.7500 | [-0.0350, +0.0400] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.2396 | ARC | -0.0159 |
| AB | lr, svm | 0.1639 | WSCP | -0.0101 |
| AC | lr, xgb | 0.0867 | WSCP | +0.0054 |

## Notes

- Categories are the file's codes (A11, A12, ...), one-hot encoded; nothing else is changed.
- Lessmann et al. tune each model's settings on inner cross-validation; our models use fixed settings, so a small gap to their numbers is expected.
- The all-five reference (WSCDS of lr+knn+xgb+mlp) and logistic regression have the same test AUC, 0.7865, by coincidence: both order exactly 6,607 of the 8,400 (bad, good) pairs correctly, with different scores (checked from arrays.npz; their test scores correlate 0.92).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

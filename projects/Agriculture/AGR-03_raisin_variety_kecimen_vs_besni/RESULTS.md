# AGR-03: Raisin variety (Kecimen vs Besni)

Run 2026-12-13 06:46 (0.55 min). 900 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cinar I., Koklu M., Tasdemir S. (2020). Classification of raisin grains using machine vision and artificial intelligence methods. Gazi Journal of Engineering Sciences 6(3), 200-209

## What was done, in order

1. **Split.** One random split (seed 0): 720 training items and 180 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8653, test **0.8944**.
- CFA's choice (chosen on training): **WRCDS of ABC** (nearest neighbours, SVM (RBF kernel), XGBoost): training 0.8639, test **0.8889**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0278, +0.0168]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9000 (nearest neighbours), best combination 0.9111 (WRCDS of AC).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 2, behind in 3; mean difference **+0.0056** (sd 0.0096); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.99, p = 0.346: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+svm+xgb, test 0.8944; difference [-0.0167, +0.0167]: no gain shown.

On the test part, 1 of 24 combinations score better than the best single model, and 1 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 1 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8944 (svm (ASC)) | mean 0.8581, range 0.8222 to 0.8944 |
| CFA's choice, test | 0.8889 (WRCDS of knn+svm+xgb) | mean 0.8636, range 0.8333 to 0.8944 |
| CFA minus best single | -0.0056, 95% CI [-0.0278, +0.0168] | mean +0.0056, sd 0.0096, range -0.0056 to +0.0222 |
| Verdict | no gain shown | CFA ahead in 6, tied in 2, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.99, p = 0.346: no gain shown |

Between splits the best single model's test accuracy moved over 0.0722 and the difference over 0.0278 (one split's 95% interval is 0.0440 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.8944 | yes | WRCDS of knn+svm+xgb | 0.8889 | -0.0056 [-0.0278, +0.0168] | no gain shown | 2 of 10 | 4% |
| 1 | mlp (ASC): 0.8667 | no | ARC of svm+xgb | 0.8833 | +0.0167 [-0.0111, +0.0500] | no gain shown | 2 of 10 | 42% |
| 2 | svm (ASC): 0.8722 | yes | WSCDS of knn+svm+xgb | 0.8667 | -0.0056 [-0.0389, +0.0222] | no gain shown | 2 of 10 | 4% |
| 3 | lr (ASC): 0.8278 | yes | ARC of lr+knn | 0.8389 | +0.0111 [-0.0167, +0.0389] | no gain shown | 8 of 10 | 97% |
| 4 | svm (ASC): 0.8722 | yes | ASC of svm+mlp | 0.8722 | +0.0000 [-0.0167, +0.0167] | no gain shown | 2 of 10 | 12% |
| 5 | lr (ASC): 0.8222 | no | WRCP of knn+svm | 0.8333 | +0.0111 [-0.0111, +0.0333] | no gain shown | 2 of 10 | 100% |
| 6 | lr (ASC): 0.8611 | no | ARC of svm+xgb | 0.8722 | +0.0111 [-0.0167, +0.0444] | no gain shown | 2 of 10 | 83% |
| 7 | svm (ASC): 0.8556 | yes | WRCDS of svm+xgb+mlp | 0.8556 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 25% |
| 8 | knn (ASC): 0.8722 | yes | ARC of knn+svm | 0.8944 | +0.0222 [+0.0056, +0.0444] | beat the best single model | 2 of 10 | 88% |
| 9 | svm (ASC): 0.8444 | yes | WRCDS of svm+xgb | 0.8389 | -0.0056 [-0.0390, +0.0278] | no gain shown | 2 of 10 | 33% |
| 10 | svm (ASC): 0.8500 | yes | WRCDS of knn+svm+xgb | 0.8556 | +0.0056 [+0.0000, +0.0167] | no gain shown | 8 of 10 | 12% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cinar et al. 2020 (abstract), 10-fold cross-validation, accuracy: logistic regression | 0.8522 |
| ... multi-layer perceptron | 0.8633 |
| ... SVM | 0.8644 |
| Reproduced here: our lr, 10-fold cross-validation (their set-up) | accuracy 0.8656 (sd 0.0231) |
| Reproduced here: our mlp, 10-fold cross-validation (their set-up) | accuracy 0.8722 (sd 0.0352) |
| Reproduced here: our svm, 10-fold cross-validation (their set-up) | accuracy 0.8644 (sd 0.0286) |
| Ours: best single, chosen on training (test part) | 0.8944 |
| Ours: CFA's choice, chosen on training (test part) | 0.8889 |
| Ours over 11 splits: best single, mean | 0.8581 |
| Ours over 11 splits: CFA's choice, mean | 0.8636 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8653 | 0.8944 | [0.8500, 0.9389] | - |
| cfa | WRCDS of knn, svm, xgb | 0.8639 | 0.8889 | [0.8389, 0.9333] | [-0.0278, +0.0168] no gain shown |
| type:ASC | ASC of knn, svm, xgb | 0.8611 | 0.8889 | [0.8443, 0.9333] | [-0.0333, +0.0222] no gain shown |
| type:ARC | ARC of knn, svm, xgb | 0.8625 | 0.8944 | [0.8444, 0.9389] | [-0.0278, +0.0278] no gain shown |
| type:WSCDS | WSCDS of knn, svm | 0.8611 | 0.8889 | [0.8443, 0.9333] | [-0.0167, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.8639 | 0.8889 | [0.8389, 0.9333] | [-0.0278, +0.0168] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb | 0.8611 | 0.8889 | [0.8443, 0.9333] | [-0.0333, +0.0222] no gain shown |
| type:WRCP | WRCP of knn, svm, xgb | 0.8639 | 0.8889 | [0.8443, 0.9333] | [-0.0333, +0.0222] no gain shown |
| k2 | WSCDS of knn, svm | 0.8611 | 0.8889 | [0.8443, 0.9333] | [-0.0167, +0.0000] no gain shown |
| k3 | WRCDS of knn, svm, xgb | 0.8639 | 0.8889 | [0.8389, 0.9333] | [-0.0278, +0.0168] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8625 | 0.8625 | 0.8889 | 0.8889 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.8556 | 0.8556 | 0.9000 | 0.9000 | yes | A | 0.1 |
| SVM (RBF kernel) | kernel | 0.8653 | 0.8653 | 0.8944 | 0.8944 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8486 | 0.8486 | 0.8778 | 0.8722 | yes | C | 1.6 |
| neural network (MLP) | neural network | 0.8653 | 0.8653 | 0.8889 | 0.8889 | yes |  | 2.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | knn, svm, xgb | lr (ASC): 0.9519 | WSCP of knn+svm+xgb: 0.9507 | [-0.0158, +0.0147] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1963 | ARC | -0.0056 |
| AB | knn, svm | 0.1265 | WSCDS | -0.0111 |
| AC | knn, xgb | 0.1020 | WRCDS | +0.0111 |

## Notes

- 900 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

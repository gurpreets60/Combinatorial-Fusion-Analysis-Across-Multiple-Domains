# AGR-04: Pumpkin-seed variety

Run 2026-12-13 06:48 (0.96 min). 2,500 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Koklu M., Sarigil S., Ozbek O. (2021). The use of machine learning methods in classification of pumpkin seeds (Cucurbita pepo L.). Genetic Resources and Crop Evolution 68(7), 2713-2726

## What was done, in order

1. **Split.** One random split (seed 0): 2,000 training items and 500 test items (12 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5200; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8890, test **0.8880**.
- CFA's choice (chosen on training): **WRCDS of CE** (SVM (RBF kernel), neural network (MLP)): training 0.8905, test **0.8780**.
- No skill on the test part (the training class shares): 0.5200.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0240, +0.0020]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9000 (XGBoost), best combination 0.8980 (WSCDS of BDE).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 4, behind in 4; mean difference **+0.0000** (sd 0.0073); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.00, p = 1.000: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+mlp, test 0.8780; difference [-0.0240, +0.0020]: no gain shown.

On the test part, 45 of 156 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 12 of 26 | 3 of 26 |
| Diversity strength | 13 of 26 | 2 of 26 |
| Performance | 12 of 26 | 3 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8880 (svm (ASC)) | mean 0.8878, range 0.8800 to 0.8980 |
| CFA's choice, test | 0.8780 (WRCDS of svm+mlp) | mean 0.8878, range 0.8780 to 0.9020 |
| CFA minus best single | -0.0100, 95% CI [-0.0240, +0.0020] | mean +0.0000, sd 0.0073, range -0.0120 to +0.0100 |
| Verdict | no gain shown | CFA ahead in 3, tied in 4, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.00, p = 1.000: no gain shown |

Between splits the best single model's test accuracy moved over 0.0180 and the difference over 0.0220 (one split's 95% interval is 0.0275 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.8880 | yes | WRCDS of svm+mlp | 0.8780 | -0.0100 [-0.0240, +0.0020] | no gain shown | 8 of 10 | 29% |
| 1 | svm (ASC): 0.8880 | yes | WRCDS of svm+mlp | 0.8880 | +0.0000 [-0.0160, +0.0160] | no gain shown | 2 of 10 | 67% |
| 2 | svm (ASC): 0.8880 | yes | ARC of svm+mlp | 0.8860 | -0.0020 [-0.0140, +0.0100] | no gain shown | 2 of 10 | 0% |
| 3 | svm (ASC): 0.8800 | yes | ARC of svm+xgb+mlp | 0.8800 | +0.0000 [-0.0140, +0.0160] | no gain shown | 5 of 10 | 7% |
| 4 | svm (ASC): 0.8900 | yes | WSCDS of knn+svm+xgb | 0.8860 | -0.0040 [-0.0180, +0.0100] | no gain shown | 7 of 10 | 0% |
| 5 | mlp (ASC): 0.8920 | yes | ASC of svm+xgb+mlp | 0.9020 | +0.0100 [-0.0060, +0.0280] | no gain shown | 7 of 10 | 79% |
| 6 | svm (ASC): 0.8980 | yes | ARC of svm+xgb+mlp | 0.8980 | +0.0000 [-0.0100, +0.0120] | no gain shown | 7 of 10 | 49% |
| 7 | svm (ASC): 0.8800 | yes | WSCDS of svm+xgb+mlp | 0.8880 | +0.0080 [-0.0061, +0.0220] | no gain shown | 5 of 10 | 73% |
| 8 | svm (ASC): 0.8900 | yes | WSCDS of svm+xgb | 0.8780 | -0.0120 [-0.0280, +0.0020] | no gain shown | 8 of 10 | 29% |
| 9 | svm (ASC): 0.8900 | yes | WSCDS of knn+svm+mlp | 0.8900 | +0.0000 [-0.0120, +0.0120] | no gain shown | 7 of 10 | 21% |
| 10 | mlp (ASC): 0.8820 | yes | WRCP of knn+xgb+mlp | 0.8920 | +0.0100 [-0.0020, +0.0220] | no gain shown | 7 of 10 | 94% |

## Beside the paper's numbers

| | Value |
|---|---|
| Koklu et al. 2021 (abstract), 10-fold cross-validation, accuracy: logistic regression | 0.8792 |
| ... multi-layer perceptron | 0.8852 |
| ... SVM | 0.8864 |
| ... random forest | 0.8756 |
| ... k nearest neighbours | 0.8764 |
| Reproduced here: our lr, 10-fold cross-validation (their set-up) | accuracy 0.8792 (sd 0.0219) |
| Reproduced here: our mlp, 10-fold cross-validation (their set-up) | accuracy 0.8820 (sd 0.0244) |
| Reproduced here: our svm, 10-fold cross-validation (their set-up) | accuracy 0.8848 (sd 0.0238) |
| Reproduced here: our knn, 10-fold cross-validation (their set-up) | accuracy 0.8836 (sd 0.0268) |
| Ours: best single, chosen on training (test part) | 0.8880 |
| Ours: CFA's choice, chosen on training (test part) | 0.8780 |
| Ours over 11 splits: best single, mean | 0.8878 |
| Ours over 11 splits: CFA's choice, mean | 0.8878 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8890 | 0.8880 | [0.8579, 0.9140] | - |
| cfa | WRCDS of svm, mlp | 0.8905 | 0.8780 | [0.8480, 0.9060] | [-0.0240, +0.0020] no gain shown |
| type:ASC | ASC of svm, mlp | 0.8900 | 0.8800 | [0.8500, 0.9061] | [-0.0200, +0.0020] no gain shown |
| type:ARC | ARC of knn, svm | 0.8900 | 0.8820 | [0.8520, 0.9100] | [-0.0160, +0.0040] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.8900 | 0.8820 | [0.8520, 0.9081] | [-0.0140, +0.0020] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.8905 | 0.8780 | [0.8480, 0.9060] | [-0.0240, +0.0020] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.8900 | 0.8800 | [0.8500, 0.9061] | [-0.0200, +0.0020] no gain shown |
| type:WRCP | WRCP of knn, svm | 0.8900 | 0.8820 | [0.8520, 0.9100] | [-0.0160, +0.0040] no gain shown |
| k2 | WRCDS of svm, mlp | 0.8905 | 0.8780 | [0.8480, 0.9060] | [-0.0240, +0.0020] no gain shown |
| k3 | WSCDS of knn, svm, mlp | 0.8895 | 0.8840 | [0.8540, 0.9120] | [-0.0120, +0.0040] no gain shown |
| k4 | WSCDS of lr, knn, svm, mlp | 0.8885 | 0.8800 | [0.8519, 0.9080] | [-0.0220, +0.0060] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.8855 | 0.8840 | [0.8560, 0.9120] | [-0.0181, +0.0100] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8825 | 0.8825 | 0.8720 | 0.8720 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.8860 | 0.8860 | 0.8820 | 0.8840 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.8890 | 0.8890 | 0.8880 | 0.8880 | yes | C | 0.3 |
| XGBoost | boosted trees | 0.8740 | 0.8740 | 0.9000 | 0.9000 | yes | D | 1.6 |
| neural network (MLP) | neural network | 0.8880 | 0.8880 | 0.8780 | 0.8780 | yes | E | 2.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9460 | WRCDS of svm+mlp: 0.9482 | [-0.0006, +0.0052] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2057 | ARC | -0.0060 |
| CE | svm, mlp | 0.1616 | WRCDS | -0.0100 |
| BC | knn, svm | 0.1496 | ARC | -0.0060 |
| AC | lr, svm | 0.1420 | WSCDS | +0.0020 |
| AD | lr, xgb | 0.0958 | WRCDS | -0.0220 |
| BD | knn, xgb | 0.0809 | ARC | -0.0060 |
| DE | xgb, mlp | 0.0645 | WRCDS | -0.0160 |
| AE | lr, mlp | 0.0337 | WRCDS | +0.0000 |
| AB | lr, knn | 0.0273 | ASC | -0.0060 |
| BE | knn, mlp | 0.0248 | ASC | +0.0020 |

## Notes

- Data from the authors' site (muratkoklu.com/datasets), as the paper's citation note gives.
- 2,500 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

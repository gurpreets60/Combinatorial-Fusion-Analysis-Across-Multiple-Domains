# MED-02: Breast-cancer diagnosis (Wisconsin, WDBC)

Run 2026-12-13 05:51 (0.73 min). 569 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Street W.N., Wolberg W.H., Mangasarian O.L. (1993). Nuclear feature extraction for breast tumor diagnosis. Proceedings of SPIE 1905, Biomedical Image Processing and Biomedical Visualization, 861-870

## What was done, in order

1. **Split.** One random split (seed 0): 455 training items and 114 test items (30 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6264; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9868, test **0.9474**.
- CFA's choice (chosen on training): **ARC of AC** (logistic regression, SVM (RBF kernel)): training 0.9868, test **0.9474**.
- No skill on the test part (the training class shares): 0.6316.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9737 (logistic regression), best combination 0.9825 (ARC of DE).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 2, behind in 2; mean difference **+0.0072** (sd 0.0116); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.05, p = 0.317: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+svm, test 0.9474; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 36 of 156 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 6 of 26 |
| Diversity strength | 6 of 26 | 7 of 26 |
| Performance | 6 of 26 | 5 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9474 (svm (ASC)) | mean 0.9641, range 0.9211 to 0.9825 |
| CFA's choice, test | 0.9474 (ARC of lr+svm) | mean 0.9713, range 0.9474 to 0.9912 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0072, sd 0.0116, range -0.0088 to +0.0263 |
| Verdict | no gain shown | CFA ahead in 7, tied in 2, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.05, p = 0.317: no gain shown |

Between splits the best single model's test accuracy moved over 0.0614 and the difference over 0.0351 (one split's 95% interval is 0.0383 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9474 | yes | ARC of lr+svm | 0.9474 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 23% |
| 1 | lr (ASC): 0.9825 | yes | WSCDS of lr+svm | 0.9737 | -0.0088 [-0.0263, +0.0000] | no gain shown | 5 of 10 | 0% |
| 2 | svm (ASC): 0.9561 | yes | ARC of knn+svm+xgb+mlp | 0.9649 | +0.0088 [+0.0000, +0.0263] | no gain shown | 5 of 10 | 69% |
| 3 | knn (ASC): 0.9649 | yes | WSCDS of lr+svm+xgb | 0.9912 | +0.0263 [+0.0000, +0.0614] | no gain shown | 8 of 10 | 99% |
| 4 | mlp (ASC): 0.9211 | yes | ASC of lr+svm | 0.9474 | +0.0263 [+0.0000, +0.0614] | no gain shown | 8 of 10 | 90% |
| 5 | lr (ASC): 0.9825 | yes | ASC of lr+svm | 0.9912 | +0.0088 [+0.0000, +0.0263] | no gain shown | 5 of 10 | 4% |
| 6 | lr (ASC): 0.9561 | yes | WSCDS of lr+knn+mlp | 0.9649 | +0.0088 [+0.0000, +0.0263] | no gain shown | 8 of 10 | 91% |
| 7 | svm (ASC): 0.9649 | yes | ASC of lr+xgb | 0.9561 | -0.0088 [-0.0353, +0.0175] | no gain shown | 5 of 10 | 15% |
| 8 | lr (ASC): 0.9825 | yes | WSCDS of knn+xgb+mlp | 0.9825 | +0.0000 [-0.0263, +0.0263] | no gain shown | 5 of 10 | 54% |
| 9 | svm (ASC): 0.9737 | yes | ASC of lr+svm+xgb | 0.9825 | +0.0088 [-0.0175, +0.0439] | no gain shown | 8 of 10 | 54% |
| 10 | mlp (ASC): 0.9737 | yes | WSCDS of svm+mlp | 0.9825 | +0.0088 [+0.0000, +0.0263] | no gain shown | 5 of 10 | 63% |

## Beside the paper's numbers

| | Value |
|---|---|
| Street et al. 1993 (abstract): one separating plane on three features, 10-fold cross-validation accuracy | 0.97 |
| the data set's notes: the same plane, repeated 10-fold cross-validation | 0.975 |
| Reproduced here: our logistic regression on the same three features, 10-fold CV repeated 10 times: accuracy | 0.9649 (sd over repeats 0.0014) |
| Reproduced here: our logistic regression on all 30 features, 10-fold CV | accuracy 0.9807 (sd 0.0210), AUC 0.9955 (sd 0.0083) |
| Ours: best single, chosen on training (test part) | 0.9474 |
| Ours: CFA's choice, chosen on training (test part) | 0.9474 |
| Ours over 11 splits: best single, mean | 0.9641 |
| Ours over 11 splits: CFA's choice, mean | 0.9713 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9868 | 0.9474 | [0.9035, 0.9825] | - |
| cfa | ARC of lr, svm | 0.9868 | 0.9474 | [0.9035, 0.9825] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of lr, knn, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |
| type:ARC | ARC of lr, svm | 0.9868 | 0.9474 | [0.9035, 0.9825] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of lr, knn, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb, mlp | 0.9868 | 0.9298 | [0.8860, 0.9737] | [-0.0526, +0.0175] no gain shown |
| type:WSCP | WSCP of lr, knn, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, svm | 0.9868 | 0.9474 | [0.9035, 0.9825] | [+0.0000, +0.0000] no gain shown |
| k2 | ARC of lr, svm | 0.9868 | 0.9474 | [0.9035, 0.9825] | [+0.0000, +0.0000] no gain shown |
| k3 | ASC of lr, knn, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |
| k4 | ASC of lr, knn, svm, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9868 | 0.9211 | [0.8684, 0.9649] | [-0.0614, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9802 | 0.9802 | 0.9561 | 0.9737 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.9736 | 0.9736 | 0.8947 | 0.8947 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9868 | 0.9868 | 0.9474 | 0.9474 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9736 | 0.9736 | 0.9649 | 0.9649 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.9824 | 0.9824 | 0.9123 | 0.9211 | yes | E | 3.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | svm (ASC): 0.9940 | WSCDS of svm+mlp: 0.9924 | [-0.0060, +0.0008] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2228 | ASC | -0.0175 |
| CD | svm, xgb | 0.2085 | ARC | -0.0088 |
| AC | lr, svm | 0.1985 | ARC | -0.0088 |
| BC | knn, svm | 0.1730 | ARC | -0.0175 |
| BE | knn, mlp | 0.1064 | ASC | +0.0000 |
| BD | knn, xgb | 0.0935 | ASC | -0.0175 |
| AB | lr, knn | 0.0703 | ASC | -0.0175 |
| DE | xgb, mlp | 0.0481 | ASC | -0.0439 |
| AE | lr, mlp | 0.0472 | ASC | +0.0088 |
| AD | lr, xgb | 0.0404 | ASC | -0.0088 |

## Notes

- Their plane comes from a linear program (MSM-T); a logistic regression is the closest of our models.
- 569 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

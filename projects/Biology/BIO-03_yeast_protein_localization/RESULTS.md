# BIO-03: Yeast protein localization

Run 2026-12-13 05:50 (1.42 min). 1,484 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Horton P., Nakai K. (1996). A probabilistic classification system for predicting the cellular localization sites of proteins. Proceedings of the 4th International Conference on Intelligent Systems for Molecular Biology (ISMB-96), 109-115 (10-fold cross-validation)

## What was done, in order

1. **Split.** One random split (seed 0): 1,187 training items and 297 test items (8 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3117; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (nearest neighbours) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **nearest neighbours** (score form): training 0.5981, test **0.6094**.
- CFA's choice (chosen on training): **WRCP of ABD** (logistic regression, nearest neighbours, XGBoost): training 0.6184, test **0.6229**.
- No skill on the test part (the training class shares): 0.3131.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0135, +0.0438]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6397 (SVM (RBF kernel)), best combination 0.6566 (ARC of CD).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 1, behind in 3; mean difference **+0.0083** (sd 0.0232); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.61, p = 0.555: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCP of lr+knn+xgb, test 0.6229; difference [-0.0135, +0.0438]: no gain shown.

On the test part, 148 of 156 combinations score better than the best single model, and 48 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 26 | 23 of 26 |
| Diversity strength | 25 of 26 | 23 of 26 |
| Performance | 26 of 26 | 25 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6094 (knn (ASC)) | mean 0.5944, range 0.5522 to 0.6296 |
| CFA's choice, test | 0.6229 (WRCP of lr+knn+xgb) | mean 0.6027, range 0.5791 to 0.6229 |
| CFA minus best single | +0.0135, 95% CI [-0.0135, +0.0438] | mean +0.0083, sd 0.0232, range -0.0337 to +0.0438 |
| Verdict | no gain shown | CFA ahead in 7, tied in 1, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.61, p = 0.555: no gain shown |

Between splits the best single model's test accuracy moved over 0.0774 and the difference over 0.0774 (one split's 95% interval is 0.0652 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | knn (ASC): 0.6094 | yes | WRCP of lr+knn+xgb | 0.6229 | +0.0135 [-0.0135, +0.0438] | no gain shown | 8 of 10 | 95% |
| 1 | knn (ASC): 0.5690 | yes | WRCP of lr+knn+xgb | 0.5892 | +0.0202 [-0.0067, +0.0505] | no gain shown | 8 of 10 | 87% |
| 2 | knn (ASC): 0.6195 | yes | WSCP of knn+svm+xgb | 0.5993 | -0.0202 [-0.0572, +0.0168] | no gain shown | 8 of 10 | 9% |
| 3 | knn (ASC): 0.6128 | yes | WSCDS of lr+knn+svm+xgb | 0.5791 | -0.0337 [-0.0674, +0.0034] | no gain shown | 8 of 10 | 1% |
| 4 | knn (ASC): 0.5859 | yes | WRCDS of lr+knn+svm+xgb | 0.5859 | +0.0000 [-0.0202, +0.0202] | no gain shown | 8 of 10 | 28% |
| 5 | mlp (ASC): 0.5859 | yes | ASC of lr+knn+xgb+mlp | 0.6195 | +0.0337 [+0.0000, +0.0708] | no gain shown | 8 of 10 | 74% |
| 6 | knn (ASC): 0.5825 | yes | WRCP of knn+xgb+mlp | 0.5859 | +0.0034 [-0.0303, +0.0370] | no gain shown | 8 of 10 | 36% |
| 7 | svm (ASC): 0.5522 | yes | ASC of lr+knn+xgb | 0.5960 | +0.0438 [+0.0101, +0.0808] | beat the best single model | 8 of 10 | 93% |
| 8 | knn (ASC): 0.5926 | yes | WSCP of lr+knn+xgb+mlp | 0.6094 | +0.0168 [-0.0236, +0.0539] | no gain shown | 8 of 10 | 35% |
| 9 | knn (ASC): 0.6296 | yes | WRCDS of knn+svm+xgb+mlp | 0.6195 | -0.0101 [-0.0404, +0.0202] | no gain shown | 8 of 10 | 15% |
| 10 | mlp (ASC): 0.5993 | yes | ASC of lr+knn+mlp | 0.6229 | +0.0236 [-0.0101, +0.0606] | no gain shown | 8 of 10 | 62% |

## Beside the paper's numbers

| | Value |
|---|---|
| Horton & Nakai 1996, their probabilistic system, accuracy over 10 classes | 0.55 |
| Reproduced here: our lr, 10-fold cross-validation (their set-up) | accuracy 0.5937 (sd 0.0369) |
| Reproduced here: our knn, 10-fold cross-validation (their set-up) | accuracy 0.6071 (sd 0.0250) |
| Ours: best single, chosen on training (test part) | 0.6094 |
| Ours: CFA's choice, chosen on training (test part) | 0.6229 |
| Ours over 11 splits: best single, mean | 0.5944 |
| Ours over 11 splits: CFA's choice, mean | 0.6027 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of knn | 0.5981 | 0.6094 | [0.5522, 0.6634] | - |
| cfa | WRCP of lr, knn, xgb | 0.6184 | 0.6229 | [0.5690, 0.6802] | [-0.0135, +0.0438] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb, mlp | 0.6133 | 0.6263 | [0.5657, 0.6836] | [-0.0202, +0.0505] no gain shown |
| type:ARC | ARC of lr, knn, xgb | 0.6150 | 0.6263 | [0.5724, 0.6835] | [-0.0068, +0.0438] no gain shown |
| type:WSCDS | WSCDS of lr, knn, svm, xgb | 0.6142 | 0.6465 | [0.5859, 0.7038] | [+0.0000, +0.0741] no gain shown |
| type:WRCDS | WRCDS of lr, knn, xgb | 0.6158 | 0.6263 | [0.5724, 0.6835] | [-0.0067, +0.0438] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb | 0.6133 | 0.6364 | [0.5791, 0.6936] | [-0.0067, +0.0606] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.6184 | 0.6229 | [0.5690, 0.6802] | [-0.0135, +0.0438] no gain shown |
| k2 | WSCDS of lr, knn | 0.6091 | 0.6128 | [0.5556, 0.6667] | [-0.0236, +0.0303] no gain shown |
| k3 | WRCP of lr, knn, xgb | 0.6184 | 0.6229 | [0.5690, 0.6802] | [-0.0135, +0.0438] no gain shown |
| k4 | WRCP of lr, knn, svm, xgb | 0.6175 | 0.6364 | [0.5791, 0.6903] | [-0.0001, +0.0573] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.6133 | 0.6263 | [0.5657, 0.6836] | [-0.0202, +0.0505] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5948 | 0.5948 | 0.6027 | 0.6027 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.5981 | 0.5981 | 0.6094 | 0.6094 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.5973 | 0.5973 | 0.6397 | 0.6397 | yes | C | 0.2 |
| XGBoost | boosted trees | 0.5653 | 0.5653 | 0.6296 | 0.6296 | yes | D | 4.8 |
| neural network (MLP) | neural network | 0.5889 | 0.5889 | 0.6229 | 0.6229 | yes | E | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.5736 | ARC of lr+knn+xgb+mlp: 0.6051 | [-0.0271, +0.0633] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, svm | 0.3080 | ARC | -0.0269 |
| BC | knn, svm | 0.2860 | ASC | +0.0101 |
| CE | svm, mlp | 0.2683 | WSCDS | +0.0000 |
| AD | lr, xgb | 0.2500 | WRCDS | -0.0269 |
| CD | svm, xgb | 0.2304 | WSCDS | +0.0034 |
| BD | knn, xgb | 0.2024 | WRCDS | -0.0135 |
| DE | xgb, mlp | 0.1800 | WRCDS | -0.0034 |
| AE | lr, mlp | 0.0710 | ASC | +0.0034 |
| AB | lr, knn | 0.0522 | WSCDS | +0.0034 |
| BE | knn, mlp | 0.0254 | WSCDS | +0.0067 |

## Notes

- Five proteins are in the smallest class (endoplasmic-reticulum lumen); with 80/20 splits it has 4 in training and 1 in the test part, so macro F1 moves a lot between splits.
- 1,484 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

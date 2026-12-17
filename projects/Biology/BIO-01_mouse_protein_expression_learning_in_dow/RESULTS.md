# BIO-01: Mouse protein expression (Down syndrome model)

Run 2026-12-13 05:47 (2.84 min). 1,080 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Higuera C., Gardiner K.J., Cios K.J. (2015). Self-organizing feature maps identify proteins critical to learning in a mouse model of Down syndrome. PLOS ONE 10(6), e0129126

## What was done, in order

1. **Split.** One random split (seed 0): 855 training items and 225 test items (77 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1404; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.5579, test **0.7289**.
- CFA's choice (chosen on training): **WRCDS of BC** (SVM (RBF kernel), neural network (MLP)): training 0.5544, test **0.7022**.
- No skill on the test part (the training class shares): 0.1333.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0489, -0.0089]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8756 (logistic regression), best combination 0.7644 (ASC of BC).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0105** (sd 0.0273); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.64, p = 0.534: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCP of svm+xgb+mlp, test 0.6889; difference [-0.0844, +0.0000]: no gain shown.

On the test part, 5 of 24 combinations score better than the best single model, and 4 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 2 of 4 | 1 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7289 (svm (ASC)) | mean 0.6764, range 0.5556 to 0.7667 |
| CFA's choice, test | 0.7022 (WRCDS of svm+mlp) | mean 0.6660, range 0.5238 to 0.7708 |
| CFA minus best single | -0.0267, 95% CI [-0.0489, -0.0089] | mean -0.0105, sd 0.0273, range -0.0711 to +0.0311 |
| Verdict | worse than the best single model | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 9, worse: 2 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.64, p = 0.534: no gain shown |

Between splits the best single model's test accuracy moved over 0.2111 and the difference over 0.1022 (one split's 95% interval is 0.0678 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.7289 | yes | WRCDS of svm+mlp | 0.7022 | -0.0267 [-0.0489, -0.0089] | worse than the best single model | 2 of 10 | 21% |
| 1 | lr (ASC): 0.6222 | yes | ASC of lr+svm | 0.6533 | +0.0311 [-0.0178, +0.0756] | no gain shown | 3 of 10 | 44% |
| 2 | mlp (ASC): 0.7625 | yes | WSCDS of svm+mlp | 0.7708 | +0.0083 [-0.0208, +0.0375] | no gain shown | 2 of 10 | 21% |
| 3 | mlp (ASC): 0.5556 | yes | WSCP of knn+mlp | 0.5422 | -0.0133 [-0.0400, +0.0133] | no gain shown | 2 of 10 | 25% |
| 4 | svm (ASC): 0.7619 | no | WSCP of lr+knn | 0.7524 | -0.0095 [-0.0667, +0.0524] | no gain shown | 2 of 10 | 25% |
| 5 | lr (ASC): 0.7333 | yes | ASC of lr+mlp | 0.7381 | +0.0048 [-0.0190, +0.0286] | no gain shown | 2 of 10 | 42% |
| 6 | lr (ASC): 0.6756 | no | WSCP of knn+mlp | 0.6044 | -0.0711 [-0.1201, -0.0267] | worse than the best single model | 2 of 10 | 0% |
| 7 | svm (ASC): 0.6190 | yes | WRCDS of svm+mlp | 0.6143 | -0.0048 [-0.0190, +0.0095] | no gain shown | 2 of 10 | 54% |
| 8 | lr (ASC): 0.5619 | no | WRCDS of svm+mlp | 0.5238 | -0.0381 [-0.0905, +0.0143] | no gain shown | 2 of 10 | 12% |
| 9 | lr (ASC): 0.7667 | yes | ASC of lr+svm | 0.7619 | -0.0048 [-0.0429, +0.0287] | no gain shown | 3 of 10 | 9% |
| 10 | mlp (ASC): 0.6533 | yes | WSCP of knn+mlp | 0.6622 | +0.0089 [-0.0089, +0.0267] | no gain shown | 3 of 10 | 61% |

## Beside the paper's numbers

| | Value |
|---|---|
| Higuera et al. 2015 cluster the mice without labels (self-organizing maps); the paper reports no classifier's accuracy | none given |
| Ours: best single, chosen on training (test part) | 0.7289 |
| Ours: CFA's choice, chosen on training (test part) | 0.7022 |
| Ours over 11 splits: best single, mean | 0.6764 |
| Ours over 11 splits: CFA's choice, mean | 0.6660 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.5579 | 0.7289 | [0.6711, 0.7822] | - |
| cfa | WRCDS of svm, mlp | 0.5544 | 0.7022 | [0.6444, 0.7600] | [-0.0489, -0.0089] worse than the best single model |
| type:ASC | ASC of knn, svm | 0.5497 | 0.6667 | [0.6044, 0.7246] | [-0.0933, -0.0311] worse than the best single model |
| type:ARC | ARC of svm, mlp | 0.5368 | 0.7156 | [0.6578, 0.7689] | [-0.0444, +0.0178] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.5474 | 0.7600 | [0.6978, 0.8133] | [-0.0044, +0.0711] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.5544 | 0.7022 | [0.6444, 0.7600] | [-0.0489, -0.0089] worse than the best single model |
| type:WSCP | WSCP of knn, svm | 0.5532 | 0.7156 | [0.6578, 0.7689] | [-0.0311, +0.0000] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.5368 | 0.7556 | [0.7022, 0.8046] | [-0.0178, +0.0711] no gain shown |
| k2 | WRCDS of svm, mlp | 0.5544 | 0.7022 | [0.6444, 0.7600] | [-0.0489, -0.0089] worse than the best single model |
| k3 | WSCP of knn, svm, mlp | 0.5427 | 0.7467 | [0.6889, 0.8000] | [-0.0133, +0.0533] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5298 | 0.5298 | 0.8756 | 0.8756 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.4468 | 0.4468 | 0.3911 | 0.3911 | yes | A | 0.2 |
| SVM (RBF kernel) | kernel | 0.5579 | 0.5579 | 0.7289 | 0.7289 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.5029 | 0.5029 | 0.6178 | 0.6178 | yes |  | 8.8 |
| neural network (MLP) | neural network | 0.5532 | 0.5532 | 0.7467 | 0.7467 | yes | C | 6.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | knn, svm, mlp | mlp (ASC): 0.7502 | WSCP of knn+svm: 0.7051 | [-0.1010, +0.0035] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | knn, mlp | 0.3666 | WSCDS | -0.0400 |
| BC | svm, mlp | 0.2706 | WRCDS | -0.0444 |
| AB | knn, svm | 0.2331 | WSCP | -0.0133 |

## Notes

- Each mouse's 15 measurements are technical repeats, so splits and folds keep a mouse whole (72 mice: about 58 for training and 14 for testing, with every class on both sides where possible). A random split of rows would test on mice the models already saw and overstate accuracy.
- 1.6% of the protein values are missing: filled with the training median.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

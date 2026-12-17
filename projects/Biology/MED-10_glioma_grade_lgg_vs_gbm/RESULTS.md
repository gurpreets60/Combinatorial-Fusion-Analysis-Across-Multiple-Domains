# MED-10: Glioma grade (LGG vs GBM)

Run 2026-12-13 05:52 (0.74 min). 839 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tasci E., Zhuge Y., Kaur H., Camphausen K., Krauze A.V. (2022). Hierarchical voting-based feature selection and ensemble learning model scheme for glioma grading with clinical and molecular characteristics. International Journal of Molecular Sciences 23(22), 14155

## What was done, in order

1. **Split.** One random split (seed 0): 671 training items and 168 test items (23 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5797; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.8808, test **0.8512**.
- CFA's choice (chosen on training): **ASC of ABC** (nearest neighbours, SVM (RBF kernel), XGBoost): training 0.8882, test **0.8155**.
- No skill on the test part (the training class shares): 0.5833.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0714, -0.0060]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8512 (logistic regression), best combination 0.8333 (WSCP of BC).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 2, behind in 6; mean difference **-0.0076** (sd 0.0158); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.82, p = 0.430: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm+xgb, test 0.8393; difference [-0.0417, +0.0179]: no gain shown.

On the test part, 0 of 24 combinations score better than the best single model, and 4 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8512 (lr (ASC)) | mean 0.8718, range 0.8452 to 0.9048 |
| CFA's choice, test | 0.8155 (ASC of knn+svm+xgb) | mean 0.8642, range 0.8155 to 0.8929 |
| CFA minus best single | -0.0357, 95% CI [-0.0714, -0.0060] | mean -0.0076, sd 0.0158, range -0.0357 to +0.0119 |
| Verdict | worse than the best single model | CFA ahead in 3, tied in 2, behind in 6 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 9, worse: 2 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.82, p = 0.430: no gain shown |

Between splits the best single model's test accuracy moved over 0.0595 and the difference over 0.0476 (one split's 95% interval is 0.0449 wide on average). The best single model was among the selected models in 7 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.8512 | no | ASC of knn+svm+xgb | 0.8155 | -0.0357 [-0.0714, -0.0060] | worse than the best single model | 2 of 10 | 0% |
| 1 | lr (ASC): 0.8988 | yes | ASC of lr+svm | 0.8929 | -0.0060 [-0.0179, +0.0000] | no gain shown | 3 of 10 | 0% |
| 2 | lr (ASC): 0.8869 | yes | ASC of lr+mlp | 0.8869 | +0.0000 [-0.0179, +0.0179] | no gain shown | 5 of 10 | 5% |
| 3 | mlp (ASC): 0.8810 | yes | WSCDS of lr+knn+svm+xgb+mlp | 0.8810 | +0.0000 [-0.0179, +0.0179] | no gain shown | 5 of 10 | 39% |
| 4 | lr (ASC): 0.8631 | no | ARC of svm+xgb | 0.8452 | -0.0179 [-0.0476, +0.0060] | no gain shown | 2 of 10 | 17% |
| 5 | lr (ASC): 0.8571 | no | WSCDS of svm+xgb | 0.8333 | -0.0238 [-0.0536, +0.0060] | no gain shown | 2 of 10 | 12% |
| 6 | lr (ASC): 0.8452 | yes | ASC of lr+svm | 0.8512 | +0.0060 [+0.0000, +0.0179] | no gain shown | 6 of 10 | 60% |
| 7 | lr (ASC): 0.8571 | yes | ASC of svm+xgb | 0.8512 | -0.0060 [-0.0357, +0.0238] | no gain shown | 5 of 10 | 25% |
| 8 | lr (ASC): 0.8810 | yes | WRCDS of lr+svm+xgb+mlp | 0.8929 | +0.0119 [-0.0119, +0.0357] | no gain shown | 7 of 10 | 42% |
| 9 | lr (ASC): 0.8631 | yes | ASC of lr+xgb+mlp | 0.8750 | +0.0119 [-0.0179, +0.0417] | no gain shown | 6 of 10 | 46% |
| 10 | lr (ASC): 0.9048 | no | WSCDS of svm+mlp | 0.8810 | -0.0238 [-0.0476, -0.0058] | worse than the best single model | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tasci et al. 2022 (abstract): their feature selection and ensemble, accuracy on TCGA | 0.87606 |
| Reproduced here: our lr, 10-fold cross-validation | accuracy 0.8724 (sd 0.0391) |
| Reproduced here: our svm, 10-fold cross-validation | accuracy 0.8641 (sd 0.0431) |
| Ours: best single, chosen on training (test part) | 0.8512 |
| Ours: CFA's choice, chosen on training (test part) | 0.8155 |
| Ours over 11 splits: best single, mean | 0.8718 |
| Ours over 11 splits: CFA's choice, mean | 0.8642 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8808 | 0.8512 | [0.7976, 0.9048] | - |
| cfa | ASC of knn, svm, xgb | 0.8882 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |
| type:ASC | ASC of knn, svm, xgb | 0.8882 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |
| type:ARC | ARC of knn, svm, xgb | 0.8867 | 0.8214 | [0.7619, 0.8750] | [-0.0655, +0.0000] no gain shown |
| type:WSCDS | WSCDS of knn, svm, xgb | 0.8882 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.8852 | 0.8214 | [0.7619, 0.8750] | [-0.0655, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb | 0.8882 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |
| type:WRCP | WRCP of knn, svm, xgb | 0.8852 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |
| k2 | ARC of svm, xgb | 0.8838 | 0.8155 | [0.7560, 0.8750] | [-0.0714, +0.0000] no gain shown |
| k3 | ASC of knn, svm, xgb | 0.8882 | 0.8155 | [0.7560, 0.8750] | [-0.0714, -0.0060] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8808 | 0.8808 | 0.8512 | 0.8512 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8674 | 0.8674 | 0.7619 | 0.7619 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.8748 | 0.8748 | 0.8393 | 0.8333 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8629 | 0.8629 | 0.7976 | 0.7917 | yes | C | 0.6 |
| neural network (MLP) | neural network | 0.8793 | 0.8793 | 0.7976 | 0.7976 | yes |  | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | knn, svm, xgb | lr (ASC): 0.9157 | ARC of knn+svm+xgb: 0.8780 | [-0.0780, -0.0007] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1304 | ARC | -0.0238 |
| AB | knn, svm | 0.1026 | WSCDS | -0.0179 |
| AC | knn, xgb | 0.0817 | ARC | +0.0060 |

## Notes

- The paper's own validation details could not be checked here; 10-fold cross-validation is the common set-up for this data set.
- 839 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

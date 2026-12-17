# MED-19: Mammographic mass malignancy

Run 2026-12-13 06:02 (0.45 min). 961 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Elter M., Schulz-Wendtland R., Wittenberg T. (2007). The prediction of breast cancer biopsy outcomes using two CAD approaches that both emphasize an intelligible decision process. Medical Physics 34(11), 4164-4172

## What was done, in order

1. **Split.** One random split (seed 0): 768 training items and 193 test items (4 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.8644, test **0.8688**.
- CFA's choice (chosen on training): **WSCP of AC** (logistic regression, SVM (RBF kernel)): training 0.8610, test **0.8680**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0067, +0.0040]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8689 (logistic regression), best combination 0.8700 (WSCP of ABC).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.0187** (sd 0.0176); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.82, p = 0.098: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+mlp, test 0.8678; difference [-0.0047, +0.0024]: no gain shown.

On the test part, 3 of 24 combinations score better than the best single model, and 9 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 1 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8688 (lr (ASC)) | mean 0.8729, range 0.8416 to 0.8985 |
| CFA's choice, test | 0.8680 (WSCP of lr+svm) | mean 0.8542, range 0.8027 to 0.8845 |
| CFA minus best single | -0.0009, 95% CI [-0.0067, +0.0040] | mean -0.0187, sd 0.0176, range -0.0456 to +0.0051 |
| Verdict | no gain shown | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 7, worse: 4 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.82, p = 0.098: no gain shown |

Between splits the best single model's test AUC moved over 0.0569 and the difference over 0.0507 (one split's 95% interval is 0.0421 wide on average). The best single model was among the selected models in 3 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.8688 | yes | WSCP of lr+svm | 0.8680 | -0.0009 [-0.0067, +0.0040] | no gain shown | 2 of 10 | 12% |
| 1 | lr (ASC): 0.8769 | yes | WSCP of lr+svm | 0.8777 | +0.0008 [-0.0067, +0.0087] | no gain shown | 2 of 10 | 38% |
| 2 | lr (ASC): 0.8741 | no | WSCDS of svm+xgb | 0.8285 | -0.0456 [-0.0759, -0.0186] | worse than the best single model | 2 of 10 | 0% |
| 3 | lr (ASC): 0.8808 | no | ARC of svm+xgb | 0.8552 | -0.0256 [-0.0518, +0.0013] | no gain shown | 2 of 10 | 0% |
| 4 | lr (ASC): 0.8985 | no | WSCDS of knn+svm | 0.8786 | -0.0199 [-0.0476, +0.0095] | no gain shown | 2 of 10 | 0% |
| 5 | lr (ASC): 0.8416 | no | WSCDS of knn+svm | 0.8328 | -0.0088 [-0.0369, +0.0166] | no gain shown | 2 of 10 | 0% |
| 6 | lr (ASC): 0.8720 | no | ARC of svm+xgb | 0.8341 | -0.0380 [-0.0715, -0.0057] | worse than the best single model | 2 of 10 | 0% |
| 7 | lr (ASC): 0.8437 | no | WSCDS of knn+svm | 0.8027 | -0.0409 [-0.0737, -0.0089] | worse than the best single model | 2 of 10 | 0% |
| 8 | mlp (ASC): 0.8794 | yes | WRCP of lr+mlp | 0.8845 | +0.0051 [-0.0018, +0.0137] | no gain shown | 7 of 10 | 52% |
| 9 | lr (ASC): 0.8899 | no | WRCDS of knn+mlp | 0.8679 | -0.0219 [-0.0473, +0.0012] | no gain shown | 2 of 10 | 0% |
| 10 | lr (ASC): 0.8761 | no | WSCDS of svm+mlp | 0.8659 | -0.0102 [-0.0219, -0.0001] | worse than the best single model | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Elter et al. 2007 (abstract): case-based reasoning, AUC, on 2,100 DDSM masses | 0.89 |
| ... decision tree, AUC | 0.87 |
| Ours: best single, chosen on training (test part) | 0.8688 |
| Ours: CFA's choice, chosen on training (test part) | 0.8680 |
| Ours over 11 splits: best single, mean | 0.8729 |
| Ours over 11 splits: CFA's choice, mean | 0.8542 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8644 | 0.8688 | [0.8185, 0.9149] | - |
| cfa | WSCP of lr, svm | 0.8610 | 0.8680 | [0.8173, 0.9153] | [-0.0067, +0.0040] no gain shown |
| type:ASC | ASC of lr, svm | 0.8610 | 0.8680 | [0.8173, 0.9153] | [-0.0067, +0.0040] no gain shown |
| type:ARC | ARC of lr, svm | 0.8573 | 0.8658 | [0.8106, 0.9135] | [-0.0159, +0.0092] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.8602 | 0.8683 | [0.8180, 0.9155] | [-0.0064, +0.0052] no gain shown |
| type:WRCDS | WRCDS of lr, svm | 0.8591 | 0.8685 | [0.8152, 0.9163] | [-0.0111, +0.0104] no gain shown |
| type:WSCP | WSCP of lr, svm | 0.8610 | 0.8680 | [0.8173, 0.9153] | [-0.0067, +0.0040] no gain shown |
| type:WRCP | WRCP of lr, svm | 0.8572 | 0.8659 | [0.8109, 0.9134] | [-0.0157, +0.0097] no gain shown |
| k2 | WSCP of lr, svm | 0.8610 | 0.8680 | [0.8173, 0.9153] | [-0.0067, +0.0040] no gain shown |
| k3 | WRCDS of lr, knn, svm | 0.8569 | 0.8671 | [0.8123, 0.9138] | [-0.0169, +0.0135] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8644 | 0.8644 | 0.8688 | 0.8689 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8197 | 0.8197 | 0.8237 | 0.8234 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8406 | 0.8406 | 0.8523 | 0.8524 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.8126 | 0.8126 | 0.8526 | 0.8530 | yes |  | 0.6 |
| neural network (MLP) | neural network | 0.8542 | 0.8542 | 0.8680 | 0.8680 | yes |  | 2.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm | lr (ASC): 0.7979 | ARC of lr+knn+svm: 0.7979 | [-0.0363, +0.0363] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.1044 | ARC | +0.0049 |
| AC | lr, svm | 0.0752 | WSCP | -0.0009 |
| AB | lr, knn | 0.0669 | WRCDS | -0.0045 |

## Notes

- The paper's AUCs come from 2,100 masses of the DDSM database; this file holds 961 masses from the authors' own clinic, so the numbers are related, not the same experiment.
- 131 masses have a missing value: age and density get the training median, shape and margin a 'missing' level.
- 961 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

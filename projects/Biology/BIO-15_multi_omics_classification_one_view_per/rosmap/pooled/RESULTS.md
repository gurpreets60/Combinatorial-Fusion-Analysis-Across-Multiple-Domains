# BIO-15: Alzheimer's disease from three omics types (ROSMAP), all inputs pooled (five models)

Run 2026-12-14 18:52 (3.66 min). 351 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wang T. et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. Nature Communications 12, 3445

## What was done, in order

1. **Split.** The authors' own training and test part (70% and 30%): 245 training items and 106 test items (600 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5184; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten random 70/30 splits beside the authors' one). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.7755, test **0.8019**.
- CFA's choice (chosen on training): **WRCDS of AC** (logistic regression, SVM (RBF kernel)): training 0.7837, test **0.8113**.
- No skill on the test part (the training class shares): 0.5189.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0377, +0.0566]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8019 (logistic regression), best combination 0.8396 (WSCP of ABE).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 2, behind in 4; mean difference **+0.0026** (sd 0.0169); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.21, p = 0.838: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+svm, test 0.8113; difference [-0.0377, +0.0566]: no gain shown.

On the test part, 75 of 156 combinations score better than the best single model, and 77 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 16 of 26 | 11 of 26 |
| Diversity strength | 14 of 26 | 10 of 26 |
| Performance | 15 of 26 | 9 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8019 (lr (ASC)) | mean 0.7736, range 0.7264 to 0.8396 |
| CFA's choice, test | 0.8113 (WRCDS of lr+svm) | mean 0.7762, range 0.7170 to 0.8396 |
| CFA minus best single | +0.0094, 95% CI [-0.0377, +0.0566] | mean +0.0026, sd 0.0169, range -0.0283 to +0.0283 |
| Verdict | no gain shown | CFA ahead in 5, tied in 2, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.21, p = 0.838: no gain shown |

Between splits the best single model's test accuracy moved over 0.1132 and the difference over 0.0566 (one split's 95% interval is 0.0738 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.8019 | yes | WRCDS of lr+svm | 0.8113 | +0.0094 [-0.0377, +0.0566] | no gain shown | 4 of 10 | 48% |
| 1 | lr (ASC): 0.7642 | yes | ASC of lr+svm | 0.7925 | +0.0283 [-0.0094, +0.0660] | no gain shown | 4 of 10 | 32% |
| 2 | lr (ASC): 0.7830 | yes | ASC of lr+svm | 0.7830 | +0.0000 [-0.0283, +0.0283] | no gain shown | 8 of 10 | 8% |
| 3 | lr (ASC): 0.7547 | yes | ARC of lr+xgb | 0.7830 | +0.0283 [-0.0283, +0.0849] | no gain shown | 5 of 10 | 43% |
| 4 | lr (ASC): 0.7453 | yes | WSCDS of lr+svm | 0.7358 | -0.0094 [-0.0377, +0.0189] | no gain shown | 8 of 10 | 6% |
| 5 | lr (ASC): 0.8019 | yes | ARC of lr+knn+svm | 0.8113 | +0.0094 [-0.0566, +0.0849] | no gain shown | 8 of 10 | 7% |
| 6 | lr (ASC): 0.7358 | yes | ASC of lr+knn | 0.7264 | -0.0094 [-0.0472, +0.0283] | no gain shown | 5 of 10 | 63% |
| 7 | lr (ASC): 0.7264 | yes | WSCDS of lr+svm | 0.7264 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 21% |
| 8 | lr (ASC): 0.8396 | yes | WSCDS of lr+xgb | 0.8113 | -0.0283 [-0.0849, +0.0189] | no gain shown | 8 of 10 | 2% |
| 9 | lr (ASC): 0.8302 | yes | WSCDS of lr+xgb | 0.8396 | +0.0094 [+0.0000, +0.0283] | no gain shown | 6 of 10 | 6% |
| 10 | lr (ASC): 0.7264 | yes | ASC of lr+svm | 0.7170 | -0.0094 [-0.0472, +0.0189] | no gain shown | 3 of 10 | 23% |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang et al., MOGONET (mean of five random 70/30 splits) | 0.815 |
| Wang et al., MOGONET with plain networks per view (mean of five random 70/30 splits) | 0.804 |
| Wang et al., SVM, all inputs (mean of five random 70/30 splits) | 0.77 |
| Wang et al., XGBoost, all inputs (mean of five random 70/30 splits) | 0.76 |
| Wang et al., neural network, all inputs (mean of five random 70/30 splits) | 0.755 |
| Wang et al., nearest neighbours, all inputs (mean of five random 70/30 splits) | 0.657 |
| Wang et al., MOGONET, AUC (mean of five random 70/30 splits) | 0.874 |
| Ours: best single, chosen on training (test part) | 0.8019 |
| Ours: CFA's choice, chosen on training (test part) | 0.8113 |
| Ours over 11 splits: best single, mean | 0.7736 |
| Ours over 11 splits: CFA's choice, mean | 0.7762 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.7755 | 0.8019 | [0.7170, 0.8679] | - |
| cfa | WRCDS of lr, svm | 0.7837 | 0.8113 | [0.7358, 0.8774] | [-0.0377, +0.0566] no gain shown |
| type:ASC | ASC of lr, svm, xgb | 0.7796 | 0.8113 | [0.7358, 0.8868] | [-0.0566, +0.0849] no gain shown |
| type:ARC | ARC of lr, svm | 0.7796 | 0.8113 | [0.7358, 0.8774] | [-0.0377, +0.0566] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.7796 | 0.7925 | [0.7075, 0.8585] | [-0.0568, +0.0377] no gain shown |
| type:WRCDS | WRCDS of lr, svm | 0.7837 | 0.8113 | [0.7358, 0.8774] | [-0.0377, +0.0566] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.7796 | 0.8113 | [0.7358, 0.8868] | [-0.0566, +0.0849] no gain shown |
| type:WRCP | WRCP of lr, svm | 0.7796 | 0.8113 | [0.7358, 0.8774] | [-0.0377, +0.0566] no gain shown |
| k2 | WRCDS of lr, svm | 0.7837 | 0.8113 | [0.7358, 0.8774] | [-0.0377, +0.0566] no gain shown |
| k3 | ASC of lr, svm, xgb | 0.7796 | 0.8113 | [0.7358, 0.8868] | [-0.0566, +0.0849] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.7755 | 0.8208 | [0.7453, 0.8868] | [-0.0566, +0.1038] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.7673 | 0.8208 | [0.7453, 0.8868] | [-0.0566, +0.0943] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7755 | 0.7755 | 0.8019 | 0.8019 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6816 | 0.6816 | 0.7264 | 0.7264 | yes | B | 0.6 |
| SVM (RBF kernel) | kernel | 0.7306 | 0.7306 | 0.8019 | 0.8019 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.7469 | 0.7469 | 0.7925 | 0.7925 | yes | D | 11.4 |
| neural network (MLP) | neural network | 0.7673 | 0.7673 | 0.8019 | 0.7925 | yes | E | 3.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | lr (ASC): 0.8799 | WSCDS of lr+mlp: 0.8995 | [-0.0021, +0.0442] no gain shown |
| F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.8000 | WSCDS of lr+mlp: 0.8000 | [-0.0459, +0.0373] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.2517 | ASC | +0.0094 |
| AC | lr, svm | 0.2176 | WRCDS | +0.0094 |
| BD | knn, xgb | 0.1886 | WSCP | +0.0094 |
| BE | knn, mlp | 0.1635 | WSCP | +0.0000 |
| CD | svm, xgb | 0.1500 | ASC | +0.0094 |
| CE | svm, mlp | 0.1271 | ASC | +0.0094 |
| AE | lr, mlp | 0.1049 | WSCDS | -0.0189 |
| AD | lr, xgb | 0.0826 | ASC | +0.0094 |
| BC | knn, svm | 0.0494 | WSCP | -0.0377 |
| DE | xgb, mlp | 0.0390 | ARC | -0.0094 |

## Notes

- The authors chose the inputs (by analysis of variance) on their own training part. In the ten random splits that choice has therefore seen some of the test rows, which flatters every model a little.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

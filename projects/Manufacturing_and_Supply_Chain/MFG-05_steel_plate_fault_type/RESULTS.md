# MFG-05: Steel-plate fault type

Run 2026-12-13 06:41 (4.41 min). 1,941 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tian Y., Fu M., Wu F. (2015). Steel plates fault diagnosis on the basis of support vector machines. Neurocomputing 151, 296-303

## What was done, in order

1. **Split.** One random split (seed 0): 1,552 training items and 389 test items (27 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3466; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = neural network (MLP). The best single model (XGBoost) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7951, test **0.8072**.
- CFA's choice (chosen on training): **WRCP of BCD** (nearest neighbours, SVM (RBF kernel), neural network (MLP)): training 0.7513, test **0.7789**.
- No skill on the test part (the training class shares): 0.3470.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0643, +0.0103]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8072 (XGBoost), best combination 0.7918 (ASC of ABD).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.0416** (sd 0.0260); corrected resampled t-test (Nadeau & Bengio 2003): t = -2.74, p = 0.021: **worse than the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+xgb, test 0.8072; difference [-0.0154, +0.0154]: no gain shown.

On the test part, 0 of 66 combinations score better than the best single model, and 26 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 0 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8072 (xgb (ASC)) | mean 0.8037, range 0.7738 to 0.8303 |
| CFA's choice, test | 0.7789 (WRCP of knn+svm+mlp) | mean 0.7621, range 0.7044 to 0.8149 |
| CFA minus best single | -0.0283, 95% CI [-0.0643, +0.0103] | mean -0.0416, sd 0.0260, range -0.1003 to -0.0154 |
| Verdict | no gain shown | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 7, worse: 4 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -2.74, p = 0.021: worse than the best single model |

Between splits the best single model's test accuracy moved over 0.0566 and the difference over 0.0848 (one split's 95% interval is 0.0685 wide on average). The best single model was among the selected models in 2 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8072 | no | WRCP of knn+svm+mlp | 0.7789 | -0.0283 [-0.0643, +0.0103] | no gain shown | 3 of 10 | 0% |
| 1 | xgb (ASC): 0.8072 | no | WSCP of lr+svm | 0.7609 | -0.0463 [-0.0823, -0.0129] | worse than the best single model | 1 of 10 | 0% |
| 2 | xgb (ASC): 0.7918 | no | ASC of knn+svm | 0.7584 | -0.0334 [-0.0694, +0.0000] | no gain shown | 1 of 10 | 0% |
| 3 | xgb (ASC): 0.8072 | no | ASC of knn+svm | 0.7301 | -0.0771 [-0.1131, -0.0360] | worse than the best single model | 1 of 10 | 0% |
| 4 | xgb (ASC): 0.7738 | no | ARC of lr+svm | 0.7249 | -0.0488 [-0.0900, -0.0103] | worse than the best single model | 1 of 10 | 0% |
| 5 | xgb (ASC): 0.8021 | no | ASC of lr+svm | 0.7686 | -0.0334 [-0.0746, +0.0103] | no gain shown | 1 of 10 | 0% |
| 6 | xgb (ASC): 0.8303 | yes | WSCDS of xgb+mlp | 0.8149 | -0.0154 [-0.0334, +0.0000] | no gain shown | 9 of 10 | 0% |
| 7 | xgb (ASC): 0.8046 | no | ASC of lr+svm | 0.7044 | -0.1003 [-0.1388, -0.0617] | worse than the best single model | 1 of 10 | 0% |
| 8 | xgb (ASC): 0.7918 | no | WSCP of lr+svm | 0.7635 | -0.0283 [-0.0643, +0.0077] | no gain shown | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.8303 | yes | WSCDS of knn+xgb | 0.8149 | -0.0154 [-0.0334, +0.0026] | no gain shown | 8 of 10 | 0% |
| 10 | xgb (ASC): 0.7943 | no | ASC of knn+svm | 0.7635 | -0.0308 [-0.0720, +0.0077] | no gain shown | 1 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tian et al. 2015: SVM accuracy; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.8072 |
| Ours: CFA's choice, chosen on training (test part) | 0.7789 |
| Ours over 11 splits: best single, mean | 0.8037 |
| Ours over 11 splits: CFA's choice, mean | 0.7621 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7951 | 0.8072 | [0.7686, 0.8458] | - |
| cfa | WRCP of knn, svm, mlp | 0.7513 | 0.7789 | [0.7352, 0.8201] | [-0.0643, +0.0103] no gain shown |
| type:ASC | ASC of knn, mlp | 0.7474 | 0.7815 | [0.7378, 0.8227] | [-0.0617, +0.0103] no gain shown |
| type:ARC | ARC of knn, svm, mlp | 0.7500 | 0.7789 | [0.7352, 0.8201] | [-0.0643, +0.0103] no gain shown |
| type:WSCDS | WSCDS of knn, mlp | 0.7481 | 0.7815 | [0.7378, 0.8227] | [-0.0617, +0.0103] no gain shown |
| type:WRCDS | WRCDS of knn, svm, mlp | 0.7500 | 0.7789 | [0.7352, 0.8201] | [-0.0643, +0.0103] no gain shown |
| type:WSCP | WSCP of knn, mlp | 0.7481 | 0.7866 | [0.7455, 0.8278] | [-0.0540, +0.0154] no gain shown |
| type:WRCP | WRCP of knn, svm, mlp | 0.7513 | 0.7789 | [0.7352, 0.8201] | [-0.0643, +0.0103] no gain shown |
| k2 | WSCDS of knn, mlp | 0.7481 | 0.7815 | [0.7378, 0.8227] | [-0.0617, +0.0103] no gain shown |
| k3 | WRCP of knn, svm, mlp | 0.7513 | 0.7789 | [0.7352, 0.8201] | [-0.0643, +0.0103] no gain shown |
| k4 | ARC of lr, knn, svm, mlp | 0.7461 | 0.7841 | [0.7404, 0.8252] | [-0.0591, +0.0129] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7133 | 0.7133 | 0.7352 | 0.7352 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.7210 | 0.7210 | 0.7481 | 0.7481 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.7410 | 0.7410 | 0.7738 | 0.7738 | yes | C | 0.3 |
| XGBoost | boosted trees | 0.7951 | 0.7951 | 0.8072 | 0.8072 | yes |  | 7.3 |
| neural network (MLP) | neural network | 0.7461 | 0.7461 | 0.7789 | 0.7789 | yes | D | 2.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, mlp | xgb (ASC): 0.8282 | WSCDS of knn+mlp: 0.8181 | [-0.0440, +0.0228] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.3293 | ASC | +0.0000 |
| AC | lr, svm | 0.3102 | ASC | +0.0000 |
| CD | svm, mlp | 0.2637 | WSCDS | -0.0051 |
| AD | lr, mlp | 0.1127 | ASC | +0.0026 |
| BD | knn, mlp | 0.1006 | WSCDS | +0.0026 |
| AB | lr, knn | 0.0414 | ARC | +0.0206 |

## Notes

- 1,941 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

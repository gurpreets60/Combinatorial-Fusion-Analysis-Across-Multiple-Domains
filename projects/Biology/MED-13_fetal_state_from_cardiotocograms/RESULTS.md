# MED-13: Fetal state from cardiotocograms

Run 2026-12-13 05:59 (1.91 min). 2,126 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Ayres de Campos D., Bernardes J., Garrido A., Marques de Sá J., Pereira-Leite L. (2000). SisPorto 2.0: a program for automated analysis of cardiotocograms. Journal of Maternal-Fetal Medicine 9(5), 311-318

## What was done, in order

1. **Split.** One random split (seed 0): 1,700 training items and 426 test items (21 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.2918; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9065, test **0.9209**.
- CFA's choice (chosen on training): **WRCDS of BC** (SVM (RBF kernel), XGBoost): training 0.9088, test **0.9209**.
- No skill on the test part (the training class shares): 0.2920.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9209 (XGBoost), best combination 0.9209 (WRCDS of BC).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 1, behind in 8; mean difference **-0.0244** (sd 0.0375); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.12, p = 0.291: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+xgb, test 0.9209; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 66 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 0 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9209 (xgb (ASC)) | mean 0.9212, range 0.8878 to 0.9473 |
| CFA's choice, test | 0.9209 (WRCDS of svm+xgb) | mean 0.8967, range 0.8293 to 0.9343 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean -0.0244, sd 0.0375, range -0.0894 to +0.0157 |
| Verdict | no gain shown | CFA ahead in 2, tied in 1, behind in 8 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 8, worse: 3 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.12, p = 0.291: no gain shown |

Between splits the best single model's test macro F1 moved over 0.0595 and the difference over 0.1051 (one split's 95% interval is 0.0470 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9209 | yes | WRCDS of svm+xgb | 0.9209 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |
| 1 | xgb (ASC): 0.9468 | no | WSCP of lr+svm | 0.8626 | -0.0841 [-0.1309, -0.0359] | worse than the best single model | 1 of 10 | 0% |
| 2 | xgb (ASC): 0.8878 | yes | WSCP of lr+xgb | 0.9035 | +0.0157 [-0.0032, +0.0414] | no gain shown | 2 of 10 | 25% |
| 3 | xgb (ASC): 0.9119 | yes | WRCDS of svm+xgb | 0.8933 | -0.0186 [-0.0499, +0.0096] | no gain shown | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.9473 | yes | WSCP of knn+xgb | 0.9343 | -0.0130 [-0.0318, +0.0000] | no gain shown | 1 of 10 | 0% |
| 5 | xgb (ASC): 0.9205 | yes | WSCDS of lr+xgb | 0.9178 | -0.0027 [-0.0164, +0.0075] | no gain shown | 8 of 10 | 3% |
| 6 | xgb (ASC): 0.9262 | yes | WSCDS of lr+xgb | 0.9232 | -0.0029 [-0.0093, +0.0000] | no gain shown | 8 of 10 | 1% |
| 7 | xgb (ASC): 0.9041 | yes | WRCDS of svm+xgb | 0.9070 | +0.0028 [+0.0000, +0.0092] | no gain shown | 2 of 10 | 17% |
| 8 | xgb (ASC): 0.9357 | no | ASC of lr+svm | 0.8463 | -0.0894 [-0.1441, -0.0368] | worse than the best single model | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.9338 | yes | ASC of knn+xgb | 0.9258 | -0.0080 [-0.0207, +0.0000] | no gain shown | 2 of 10 | 0% |
| 10 | xgb (ASC): 0.8978 | no | ASC of knn+svm | 0.8293 | -0.0685 [-0.1246, -0.0092] | worse than the best single model | 1 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Ayres de Campos et al. 2000: the program's alerts predicted poor neonatal outcome in a preliminary study of 85 tracings (sensitivity 100%, specificity 99%); a different question from this data set's 3-class label | not comparable |
| Ours: best single, chosen on training (test part) | 0.9209 |
| Ours: CFA's choice, chosen on training (test part) | 0.9209 |
| Ours over 11 splits: best single, mean | 0.9212 |
| Ours over 11 splits: CFA's choice, mean | 0.8967 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9065 | 0.9209 | [0.8794, 0.9575] | - |
| cfa | WRCDS of svm, xgb | 0.9088 | 0.9209 | [0.8794, 0.9575] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9050 | 0.9068 | [0.8589, 0.9475] | [-0.0346, +0.0000] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.8760 | 0.8648 | [0.8101, 0.9106] | [-0.0911, -0.0240] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9088 | 0.9068 | [0.8589, 0.9475] | [-0.0346, +0.0000] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.9088 | 0.9209 | [0.8794, 0.9575] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.9080 | 0.9107 | [0.8632, 0.9487] | [-0.0355, +0.0153] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.8754 | 0.8648 | [0.8101, 0.9106] | [-0.0911, -0.0240] worse than the best single model |
| k2 | WRCDS of svm, xgb | 0.9088 | 0.9209 | [0.8794, 0.9575] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of lr, xgb, mlp | 0.8884 | 0.8930 | [0.8433, 0.9355] | [-0.0581, +0.0001] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.8811 | 0.8665 | [0.8123, 0.9112] | [-0.0890, -0.0236] worse than the best single model |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7898 | 0.7898 | 0.8108 | 0.8108 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.7794 | 0.7794 | 0.8178 | 0.8178 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.8187 | 0.8187 | 0.8432 | 0.8432 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.9065 | 0.9065 | 0.9209 | 0.9209 | yes | C | 2.8 |
| neural network (MLP) | neural network | 0.8595 | 0.8595 | 0.8541 | 0.8541 | yes | D | 4.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, svm, xgb, mlp | xgb (ASC): 0.9601 | WSCDS of xgb+mlp: 0.9531 | [-0.0164, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.3047 | WRCDS | +0.0000 |
| BD | svm, mlp | 0.2622 | WRCDS | +0.0025 |
| AC | lr, xgb | 0.1999 | WSCDS | -0.0148 |
| AB | lr, svm | 0.1502 | WSCDS | +0.0000 |
| AD | lr, mlp | 0.1445 | WRCDS | +0.0000 |
| CD | xgb, mlp | 0.0667 | WSCDS | -0.0140 |

## Notes

- The 21 inputs are the ones UCI lists; the expert's baseline (LBE), the repeated-deceleration count (always 0) and the 10-class pattern label are left out.
- 176 pathologic: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

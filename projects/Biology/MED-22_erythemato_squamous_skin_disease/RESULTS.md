# MED-22: Erythemato-squamous skin disease

Run 2026-12-13 06:13 (8.1 min). 366 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Güvenir H.A., Demiröz G., İlter N. (1998). Learning differential diagnosis of erythemato-squamous diseases using voting feature intervals. Artificial Intelligence in Medicine 13(3), 147-165

## What was done, in order

1. **Split.** One random split (seed 0): 292 training items and 74 test items (34 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3048; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9795, test **0.9595**.
- CFA's choice (chosen on training): **ASC of AC** (logistic regression, SVM (RBF kernel)): training 0.9795, test **0.9595**.
- No skill on the test part (the training class shares): 0.3108.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9595 (logistic regression), best combination 0.9595 (ARC of AB).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 7, behind in 3; mean difference **-0.0025** (sd 0.0081); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.51, p = 0.619: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm, test 0.9595; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9595 (svm (ASC)) | mean 0.9730, range 0.9459 to 1.0000 |
| CFA's choice, test | 0.9595 (ASC of lr+svm) | mean 0.9705, range 0.9459 to 0.9865 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean -0.0025, sd 0.0081, range -0.0135 to +0.0135 |
| Verdict | no gain shown | CFA ahead in 1, tied in 7, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.51, p = 0.619: no gain shown |

Between splits the best single model's test accuracy moved over 0.0541 and the difference over 0.0270 (one split's 95% interval is 0.0307 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9595 | yes | ASC of lr+svm | 0.9595 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 1 | svm (ASC): 0.9459 | yes | ARC of svm+xgb+mlp | 0.9459 | +0.0000 [-0.0405, +0.0405] | no gain shown | 5 of 10 | 14% |
| 2 | svm (ASC): 0.9865 | yes | ARC of lr+svm+xgb | 0.9730 | -0.0135 [-0.0541, +0.0000] | no gain shown | 5 of 10 | 0% |
| 3 | lr (ASC): 1.0000 | yes | ASC of svm+xgb | 0.9865 | -0.0135 [-0.0405, +0.0000] | no gain shown | 5 of 10 | 0% |
| 4 | svm (ASC): 0.9730 | yes | ASC of lr+svm | 0.9730 | +0.0000 [+0.0000, +0.0000] | no gain shown | 8 of 10 | 7% |
| 5 | mlp (ASC): 1.0000 | yes | ASC of knn+mlp | 0.9865 | -0.0135 [-0.0405, +0.0000] | no gain shown | 5 of 10 | 0% |
| 6 | lr (ASC): 0.9459 | yes | ARC of lr+svm | 0.9459 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 16% |
| 7 | svm (ASC): 0.9595 | yes | ASC of lr+knn | 0.9595 | +0.0000 [-0.0405, +0.0405] | no gain shown | 5 of 10 | 23% |
| 8 | lr (ASC): 0.9865 | yes | ASC of svm+xgb | 0.9865 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 35% |
| 9 | lr (ASC): 0.9730 | yes | ASC of lr+svm+mlp | 0.9865 | +0.0135 [+0.0000, +0.0405] | no gain shown | 5 of 10 | 46% |
| 10 | lr (ASC): 0.9730 | yes | ASC of knn+xgb | 0.9730 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 50% |

## Beside the paper's numbers

| | Value |
|---|---|
| Güvenir et al. 1998: VFI5 accuracy, as cited by a 2022 paper (the original and its set-up could not be checked) | 0.962 |
| Reproduced here: our nb, 10-fold cross-validation | accuracy 0.8633 (sd 0.0293) |
| Reproduced here: our knn, 10-fold cross-validation | accuracy 0.9564 (sd 0.0227) |
| Ours: best single, chosen on training (test part) | 0.9595 |
| Ours: CFA's choice, chosen on training (test part) | 0.9595 |
| Ours over 11 splits: best single, mean | 0.9730 |
| Ours over 11 splits: CFA's choice, mean | 0.9705 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | - |
| cfa | ASC of lr, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of lr, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of knn, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.9760 | 0.9595 | [0.9186, 1.0000] | [-0.0541, +0.0541] no gain shown |
| type:WSCP | WSCP of lr, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.9795 | 0.9595 | [0.9186, 1.0000] | [-0.0541, +0.0541] no gain shown |
| k2 | ASC of lr, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | ARC of lr, knn, svm | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k4 | WSCDS of lr, knn, svm, xgb | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9795 | 0.9595 | [0.9054, 1.0000] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9726 | 0.9726 | 0.9595 | 0.9595 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.9623 | 0.9623 | 0.9324 | 0.9324 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9795 | 0.9795 | 0.9595 | 0.9595 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9658 | 0.9658 | 0.9595 | 0.9595 | yes | D | 1.5 |
| neural network (MLP) | neural network | 0.9623 | 0.9623 | 0.9595 | 0.9595 | yes | E | 1.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | svm (ASC): 0.9537 | ARC of svm+xgb: 0.9521 | [-0.0447, +0.0449] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.5842 | ASC | +0.0000 |
| CD | svm, xgb | 0.5673 | ASC | -0.0135 |
| AC | lr, svm | 0.5585 | ASC | +0.0000 |
| BC | knn, svm | 0.5033 | ASC | +0.0000 |
| BE | knn, mlp | 0.1287 | ASC | +0.0000 |
| BD | knn, xgb | 0.1091 | ASC | -0.0270 |
| AB | lr, knn | 0.0891 | ARC | +0.0000 |
| AE | lr, mlp | 0.0512 | WRCDS | +0.0000 |
| AD | lr, xgb | 0.0335 | ASC | -0.0135 |
| DE | xgb, mlp | 0.0251 | ASC | -0.0270 |

## Notes

- VFI5 (voting feature intervals) is not among our models; naive Bayes is the closest in spirit (each input votes on its own).
- Age is missing for 8 patients: filled with the training median.
- 366 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# SOC-03: Two-year recidivism (COMPAS data)

Run 2026-12-13 07:44 (0.18 min). 7,214 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Dressel J., Farid H. (2018). The accuracy, fairness, and limits of predicting recidivism. Science Advances 4(1), eaao5580

## What was done, in order

1. **Split.** One random split (seed 0): 5,771 training items and 1,443 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5493; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.6867, test **0.6715**.
- CFA's choice (chosen on training): **WSCDS of AC** (logistic regression, SVM (RBF kernel)): training 0.6838, test **0.6722**.
- No skill on the test part (the training class shares): 0.5495.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0090, +0.0104]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6757 (neural network (MLP)), best combination 0.6722 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+knn+svm+mlp, test 0.6736; difference [-0.0104, +0.0159]: no gain shown.

On the test part, 1 of 24 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Dressel & Farid 2018, Table 2, 1,000 random 80/20 splits: logistic regression on the 7 inputs, accuracy | 0.666 |
| ... logistic regression on age and prior convictions only | 0.668 |
| ... nonlinear SVM on the 7 inputs | 0.652 |
| ... COMPAS (137 inputs), all defendants | 0.654 |
| Reproduced here: our logistic regression on the 7 inputs, 200 random 80/20 splits | accuracy 0.6751 (sd 0.0121), AUC 0.7246 (sd 0.0131) |
| Reproduced here: our logistic regression on age and prior convictions, 200 random 80/20 splits | accuracy 0.6774 (sd 0.0109), AUC 0.7221 (sd 0.0125) |
| Reproduced here: COMPAS's own score (decile 5 or above = will re-offend), all 7,214 defendants: accuracy | 0.6537 |
| Ours: best single, chosen on training (test part) | 0.6715 |
| Ours: CFA's choice, chosen on training (test part) | 0.6722 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.6867 | 0.6715 | [0.6473, 0.6944] | - |
| cfa | WSCDS of lr, svm | 0.6838 | 0.6722 | [0.6486, 0.6951] | [-0.0090, +0.0104] no gain shown |
| type:ASC | ASC of lr, svm | 0.6832 | 0.6701 | [0.6466, 0.6930] | [-0.0090, +0.0069] no gain shown |
| type:ARC | ARC of lr, svm | 0.6831 | 0.6715 | [0.6472, 0.6944] | [-0.0097, +0.0090] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.6838 | 0.6722 | [0.6486, 0.6951] | [-0.0090, +0.0104] no gain shown |
| type:WRCDS | WRCDS of lr, svm | 0.6832 | 0.6715 | [0.6466, 0.6951] | [-0.0097, +0.0090] no gain shown |
| type:WSCP | WSCP of lr, svm | 0.6832 | 0.6701 | [0.6466, 0.6930] | [-0.0090, +0.0069] no gain shown |
| type:WRCP | WRCP of lr, svm | 0.6831 | 0.6715 | [0.6472, 0.6944] | [-0.0097, +0.0090] no gain shown |
| k2 | WSCDS of lr, svm | 0.6838 | 0.6722 | [0.6486, 0.6951] | [-0.0090, +0.0104] no gain shown |
| k3 | ARC of lr, knn, svm | 0.6831 | 0.6667 | [0.6417, 0.6916] | [-0.0180, +0.0090] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6786 | 0.6786 | 0.6722 | 0.6722 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.6524 | 0.6524 | 0.6306 | 0.6306 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.6867 | 0.6867 | 0.6715 | 0.6715 | yes | C | 4.4 |
| XGBoost | boosted trees | 0.6642 | 0.6642 | 0.6556 | 0.6556 | yes |  | 1.2 |
| neural network (MLP) | neural network | 0.6845 | 0.6845 | 0.6757 | 0.6757 | yes |  | 4.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm | mlp (ASC): 0.7167 | WSCDS of lr+svm: 0.7145 | [-0.0077, +0.0033] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.1686 | WRCDS | -0.0201 |
| AB | lr, knn | 0.1316 | WRCDS | -0.0146 |
| AC | lr, svm | 0.1266 | WSCDS | +0.0000 |

## Notes

- The paper also compares error rates between black and white defendants; the CFA report does not.
- 7,214 rows and 3,251 re-arrests: above both small-data limits, so one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

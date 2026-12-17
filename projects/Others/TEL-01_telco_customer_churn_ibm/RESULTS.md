# TEL-01: Telco customer churn (IBM)

Run 2026-12-13 07:47 (0.19 min). 7,043 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lalwani P., Mishra M.K., Chadha J.S., Sethi P. (2022). Customer churn prediction system: a machine learning approach. Computing 104, 271-294

## What was done, in order

1. **Split.** One random split (seed 0): 5,634 training items and 1,409 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.8432, test **0.8516**.
- CFA's choice (chosen on training): **WRCDS of AD** (logistic regression, XGBoost): training 0.8453, test **0.8491**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0076, +0.0021]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8516 (logistic regression), best combination 0.8522 (ASC of AE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+xgb, test 0.8491; difference [-0.0076, +0.0021]: no gain shown.

On the test part, 6 of 156 combinations score better than the best single model, and 29 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 1 of 26 |
| Diversity strength | 1 of 26 | 1 of 26 |
| Performance | 1 of 26 | 1 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Lalwani et al. 2022: accuracy and AUC of several classifiers; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.8516 |
| Ours: CFA's choice, chosen on training (test part) | 0.8491 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8432 | 0.8516 | [0.8298, 0.8716] | - |
| cfa | WRCDS of lr, xgb | 0.8453 | 0.8491 | [0.8276, 0.8695] | [-0.0076, +0.0021] no gain shown |
| type:ASC | ASC of lr, xgb, mlp | 0.8447 | 0.8498 | [0.8285, 0.8701] | [-0.0064, +0.0027] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.8447 | 0.8505 | [0.8289, 0.8708] | [-0.0055, +0.0032] no gain shown |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.8442 | 0.8479 | [0.8264, 0.8685] | [-0.0094, +0.0019] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.8453 | 0.8491 | [0.8276, 0.8695] | [-0.0076, +0.0021] no gain shown |
| type:WSCP | WSCP of lr, xgb, mlp | 0.8448 | 0.8498 | [0.8286, 0.8702] | [-0.0064, +0.0027] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.8446 | 0.8504 | [0.8289, 0.8708] | [-0.0056, +0.0032] no gain shown |
| k2 | WRCDS of lr, xgb | 0.8453 | 0.8491 | [0.8276, 0.8695] | [-0.0076, +0.0021] no gain shown |
| k3 | WSCP of lr, xgb, mlp | 0.8448 | 0.8498 | [0.8286, 0.8702] | [-0.0064, +0.0027] no gain shown |
| k4 | WRCDS of lr, svm, xgb, mlp | 0.8433 | 0.8504 | [0.8290, 0.8707] | [-0.0053, +0.0027] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8407 | 0.8454 | [0.8236, 0.8665] | [-0.0117, -0.0011] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8432 | 0.8432 | 0.8516 | 0.8516 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8019 | 0.8019 | 0.8093 | 0.8093 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.7977 | 0.7977 | 0.8005 | 0.8005 | yes | C | 4.0 |
| XGBoost | boosted trees | 0.8282 | 0.8282 | 0.8257 | 0.8257 | yes | D | 1.5 |
| neural network (MLP) | neural network | 0.8391 | 0.8391 | 0.8515 | 0.8515 | yes | E | 4.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | lr (ASC): 0.8077 | WRCDS of lr+svm+mlp: 0.8013 | [-0.0128, +0.0007] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1307 | WRCDS | +0.0052 |
| AC | lr, svm | 0.1164 | WRCDS | -0.0052 |
| BC | knn, svm | 0.1139 | WSCDS | +0.0143 |
| CE | svm, mlp | 0.1123 | WRCDS | -0.0045 |
| AD | lr, xgb | 0.0686 | WRCDS | -0.0025 |
| BD | knn, xgb | 0.0620 | WSCDS | +0.0023 |
| DE | xgb, mlp | 0.0544 | WRCDS | -0.0028 |
| AB | lr, knn | 0.0241 | WSCP | -0.0116 |
| BE | knn, mlp | 0.0230 | WSCP | -0.0122 |
| AE | lr, mlp | 0.0163 | WSCDS | +0.0006 |

## Notes

- 7,043 rows and 1,869 leavers: above both small-data limits, so one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

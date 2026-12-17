# VIS-01: Letter recognition

Run 2026-12-13 07:51 (3.79 min). 20,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Frey P.W., Slate D.J. (1991). Letter recognition using Holland-style adaptive classifiers. Machine Learning 6(2), 161-182

## What was done, in order

1. **Split.** The paper's split: the first 16,000 for training, the last 4,000 for testing: 16,000 training items and 4,000 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0405; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9681, test **0.9725**.
- CFA's choice (chosen on training): **WSCDS of BDE** (nearest neighbours, XGBoost, neural network (MLP)): training 0.9726, test **0.9782**.
- No skill on the test part (the training class shares): 0.0360.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0025, +0.0093]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9725 (neural network (MLP)), best combination 0.9782 (WSCDS of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+xgb+mlp, test 0.9782; difference [+0.0025, +0.0093]: beat the best single model.

On the test part, 26 of 156 combinations score better than the best single model, and 29 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 26 | 1 of 26 |
| Diversity strength | 6 of 26 | 2 of 26 |
| Performance | 8 of 26 | 2 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Frey & Slate 1991 (as summarised in the data set's notes): best accuracy, Holland-style adaptive classifiers | a little over 0.80 |
| Ours: best single, chosen on training (test part) | 0.9725 |
| Ours: CFA's choice, chosen on training (test part) | 0.9782 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9681 | 0.9725 | [0.9672, 0.9772] | - |
| cfa | WSCDS of knn, xgb, mlp | 0.9726 | 0.9782 | [0.9732, 0.9825] | [+0.0025, +0.0093] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9721 | 0.9775 | [0.9725, 0.9818] | [+0.0018, +0.0085] beat the best single model |
| type:ARC | ARC of knn, xgb, mlp | 0.9688 | 0.9780 | [0.9735, 0.9820] | [+0.0012, +0.0100] beat the best single model |
| type:WSCDS | WSCDS of knn, xgb, mlp | 0.9726 | 0.9782 | [0.9732, 0.9825] | [+0.0025, +0.0093] beat the best single model |
| type:WRCDS | WRCDS of knn, xgb, mlp | 0.9671 | 0.9752 | [0.9702, 0.9798] | [-0.0018, +0.0072] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9721 | 0.9775 | [0.9725, 0.9818] | [+0.0018, +0.0085] beat the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9671 | 0.9752 | [0.9702, 0.9798] | [-0.0018, +0.0072] no gain shown |
| k2 | WSCP of xgb, mlp | 0.9721 | 0.9775 | [0.9725, 0.9818] | [+0.0018, +0.0085] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 0.9726 | 0.9782 | [0.9732, 0.9825] | [+0.0025, +0.0093] beat the best single model |
| k4 | WSCP of knn, svm, xgb, mlp | 0.9704 | 0.9750 | [0.9698, 0.9795] | [-0.0012, +0.0062] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9659 | 0.9708 | [0.9650, 0.9758] | [-0.0055, +0.0022] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7739 | 0.7739 | 0.7702 | 0.7702 | yes | A | 7.3 |
| nearest neighbours | neighbours | 0.9289 | 0.9289 | 0.9405 | 0.9405 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8794 | 0.8794 | 0.8798 | 0.8798 | yes | C | 157.5 |
| XGBoost | boosted trees | 0.9595 | 0.9595 | 0.9647 | 0.9647 | yes | D | 33.5 |
| neural network (MLP) | neural network | 0.9681 | 0.9681 | 0.9725 | 0.9725 | yes | E | 21.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9723 | WSCDS of knn+xgb+mlp: 0.9782 | [+0.0025, +0.0094] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.3916 | WSCP | -0.0028 |
| AE | lr, mlp | 0.3670 | WSCP | -0.0050 |
| CD | svm, xgb | 0.3560 | WSCP | -0.0048 |
| AD | lr, xgb | 0.3322 | WSCP | -0.0082 |
| BE | knn, mlp | 0.2380 | WSCDS | -0.0003 |
| BD | knn, xgb | 0.1963 | ASC | +0.0032 |
| BC | knn, svm | 0.1931 | WSCP | -0.0040 |
| AB | lr, knn | 0.1718 | WSCP | -0.0230 |
| DE | xgb, mlp | 0.0498 | WSCP | +0.0050 |
| AC | lr, svm | 0.0319 | WSCP | -0.0420 |

## Notes

- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

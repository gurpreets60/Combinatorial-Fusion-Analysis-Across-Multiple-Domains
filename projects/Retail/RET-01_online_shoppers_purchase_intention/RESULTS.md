# RET-01: Online shoppers' purchase intention

Run 2026-12-13 06:47 (0.32 min). 12,330 rows. Measure: F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Sakar C.O., Polat S.O., Katircioglu M., Kastro Y. (2019). Real-time prediction of online shoppers' purchasing intention using multilayer perceptron and LSTM recurrent neural networks. Neural Computing and Applications 31, 6893-6908

## What was done, in order

1. **Split.** One random split (seed 0): 9,864 training items and 2,466 test items (17 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of F1: 0.2680; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.6766, test **0.6700**.
- CFA's choice (chosen on training): **ASC of CD** (SVM (RBF kernel), XGBoost): training 0.6840, test **0.6784**.
- No skill on the test part (the training class shares): 0.2683.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0074, +0.0255]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6707 (SVM (RBF kernel)), best combination 0.6838 (WSCDS of ACD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb, test 0.6784; difference [-0.0074, +0.0255]: no gain shown.

On the test part, 55 of 156 combinations score better than the best single model, and 63 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 12 of 26 | 7 of 26 |
| Diversity strength | 12 of 26 | 6 of 26 |
| Performance | 11 of 26 | 7 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Sakar et al. 2019: accuracy and F1 of their MLP and LSTM; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6700 |
| Ours: CFA's choice, chosen on training (test part) | 0.6784 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.6766 | 0.6700 | [0.6313, 0.7047] | - |
| cfa | ASC of svm, xgb | 0.6840 | 0.6784 | [0.6392, 0.7140] | [-0.0074, +0.0255] no gain shown |
| type:ASC | ASC of svm, xgb | 0.6840 | 0.6784 | [0.6392, 0.7140] | [-0.0074, +0.0255] no gain shown |
| type:ARC | ARC of svm, xgb | 0.6810 | 0.6773 | [0.6382, 0.7129] | [-0.0107, +0.0272] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.6839 | 0.6775 | [0.6381, 0.7152] | [-0.0094, +0.0262] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.6824 | 0.6803 | [0.6402, 0.7163] | [-0.0068, +0.0294] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.6839 | 0.6807 | [0.6429, 0.7146] | [-0.0037, +0.0272] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.6806 | 0.6773 | [0.6390, 0.7122] | [-0.0115, +0.0274] no gain shown |
| k2 | ASC of svm, xgb | 0.6840 | 0.6784 | [0.6392, 0.7140] | [-0.0074, +0.0255] no gain shown |
| k3 | WSCDS of lr, svm, xgb | 0.6834 | 0.6838 | [0.6444, 0.7180] | [-0.0036, +0.0324] no gain shown |
| k4 | ASC of lr, svm, xgb, mlp | 0.6771 | 0.6759 | [0.6378, 0.7107] | [-0.0161, +0.0292] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.6742 | 0.6674 | [0.6289, 0.7023] | [-0.0246, +0.0206] no gain shown |

## Every model

Training = out-of-fold F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6250 | 0.6250 | 0.6340 | 0.6340 | yes | A | 1.6 |
| nearest neighbours | neighbours | 0.5707 | 0.5707 | 0.5863 | 0.5863 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.6612 | 0.6612 | 0.6707 | 0.6707 | yes | C | 6.4 |
| XGBoost | boosted trees | 0.6766 | 0.6766 | 0.6700 | 0.6700 | yes | D | 2.4 |
| neural network (MLP) | neural network | 0.6627 | 0.6627 | 0.6570 | 0.6570 | yes | E | 6.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8982 | WSCP of svm+xgb: 0.8962 | [-0.0081, +0.0036] no gain shown |
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9316 | WSCDS of xgb+mlp: 0.9350 | [-0.0007, +0.0081] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1657 | ASC | +0.0077 |
| CE | svm, mlp | 0.1506 | WRCDS | +0.0067 |
| BC | knn, svm | 0.1331 | WSCDS | -0.0239 |
| AC | lr, svm | 0.1217 | WSCDS | -0.0007 |
| BD | knn, xgb | 0.0854 | WSCP | -0.0057 |
| AD | lr, xgb | 0.0801 | WSCDS | -0.0017 |
| AE | lr, mlp | 0.0797 | ASC | +0.0159 |
| BE | knn, mlp | 0.0755 | WSCP | +0.0129 |
| AB | lr, knn | 0.0383 | WSCP | -0.0130 |
| DE | xgb, mlp | 0.0359 | WSCDS | +0.0092 |

## Notes

- Operating system, browser, region and traffic type are codes: treated as categories.
- 12,330 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

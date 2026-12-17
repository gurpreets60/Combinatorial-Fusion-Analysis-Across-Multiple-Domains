# CYB-08: Phishing URLs (PhiUSIIL)

Run 2026-12-13 06:58 (2.18 min). 235,795 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Prasad A., Chandra S. (2024). PhiUSIIL: a diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning. Computers & Security 136, 103545

## What was done, in order

1. **Split.** One random split (seed 0): 188,636 training items and 47,159 test items (51 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5719; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 1.0000, test **1.0000**.
- CFA's choice (chosen on training): **ASC of AD** (logistic regression, XGBoost): training 1.0000, test **1.0000**.
- No skill on the test part (the training class shares): 0.5719.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0001]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.0000 (XGBoost), best combination 1.0000 (ASC of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+xgb, test 1.0000; difference [+0.0000, +0.0001]: no gain shown.

On the test part, 21 of 156 combinations score better than the best single model, and 35 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 3 of 26 |
| Diversity strength | 4 of 26 | 3 of 26 |
| Performance | 4 of 26 | 3 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Prasad & Chandra 2024: accuracy of their incremental learners; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 1.0000 |
| Ours: CFA's choice, chosen on training (test part) | 1.0000 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 1.0000 | 1.0000 | [0.9999, 1.0000] | - |
| cfa | ASC of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:ASC | ASC of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:ARC | ARC of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:WSCP | WSCP of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| type:WRCP | WRCP of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| k2 | ASC of lr, xgb | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| k3 | ASC of lr, xgb, mlp | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| k4 | ASC of lr, knn, xgb, mlp | 1.0000 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0001] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 1.0000 | 0.9999 | [0.9999, 1.0000] | [-0.0001, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9999 | 0.9999 | 0.9999 | 0.9999 | yes | A | 1.6 |
| nearest neighbours | neighbours | 0.9988 | 0.9988 | 0.9989 | 0.9989 | yes | B | 7.3 |
| SVM (RBF kernel) | kernel | 0.9993 | 0.9993 | 0.9992 | 0.9992 | yes | C | 40.6 |
| XGBoost | boosted trees | 1.0000 | 1.0000 | 1.0000 | 1.0000 | yes | D | 6.2 |
| neural network (MLP) | neural network | 0.9999 | 0.9999 | 0.9999 | 0.9999 | yes | E | 33.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 1.0000 | ASC of lr+xgb: 1.0000 | [+0.0000, +0.0001] no gain shown |
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 1.0000 | ASC of lr+xgb: 1.0000 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.0243 | ASC | -0.0000 |
| CE | svm, mlp | 0.0240 | ASC | +0.0000 |
| BD | knn, xgb | 0.0231 | WSCP | -0.0000 |
| BE | knn, mlp | 0.0223 | ASC | +0.0000 |
| AC | lr, svm | 0.0218 | ASC | -0.0001 |
| AB | lr, knn | 0.0196 | ASC | -0.0001 |
| BC | knn, svm | 0.0131 | ARC | +0.0002 |
| AD | lr, xgb | 0.0071 | ASC | +0.0000 |
| DE | xgb, mlp | 0.0046 | ASC | +0.0000 |
| AE | lr, mlp | 0.0042 | ASC | +0.0000 |

## Notes

- The raw address, domain, page title and file name are left out; the features computed from them are kept (the top-level domain as a category, the 30 commonest).
- 235,795 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

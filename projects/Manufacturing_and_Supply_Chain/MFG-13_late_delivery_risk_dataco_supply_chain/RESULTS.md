# MFG-13: Late-delivery risk (DataCo supply chain)

Run 2026-12-13 07:18 (2.98 min). 180,519 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of machine learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485 (the data: Constante F., Silva F., Pereira A. (2019), DataCo smart supply chain for big data analysis, Mendeley Data)

## What was done, in order

1. **Split.** One random split (seed 0): 144,415 training items and 36,104 test items (32 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5483; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.7149, test **0.7179**.
- CFA's choice (chosen on training): **WSCP of AD** (logistic regression, XGBoost): training 0.7180, test **0.7204**.
- No skill on the test part (the training class shares): 0.5483.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0016, +0.0033]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7179 (XGBoost), best combination 0.7204 (ASC of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+xgb, test 0.7204; difference [+0.0016, +0.0033]: beat the best single model.

On the test part, 33 of 156 combinations score better than the best single model, and 39 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 4 of 26 |
| Diversity strength | 6 of 26 | 5 of 26 |
| Performance | 7 of 26 | 5 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Dwivedi et al. 2025, Table 6: random forest accuracy (their inputs include delivery status, which is the answer, and columns this data set does not have: distance, weather, carrier, order priority) | 0.90443 |
| Reproduced here: our random forest, one random 80/20 split of items, with the after-delivery columns kept | accuracy 1.0000 (sd 0.0000) |
| Reproduced here: our random forest, one random 80/20 split of items, order-time inputs only (as in the CFA run) | accuracy 0.7568 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.7179 |
| Ours: CFA's choice, chosen on training (test part) | 0.7204 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7149 | 0.7179 | [0.7134, 0.7225] | - |
| cfa | WSCP of lr, xgb | 0.7180 | 0.7204 | [0.7158, 0.7250] | [+0.0016, +0.0033] beat the best single model |
| type:ASC | ASC of lr, xgb | 0.7180 | 0.7204 | [0.7158, 0.7250] | [+0.0016, +0.0033] beat the best single model |
| type:ARC | ARC of svm, xgb | 0.7168 | 0.7193 | [0.7147, 0.7240] | [+0.0003, +0.0024] beat the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.7179 | 0.7203 | [0.7156, 0.7250] | [+0.0015, +0.0033] beat the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.7168 | 0.7193 | [0.7146, 0.7240] | [+0.0004, +0.0024] beat the best single model |
| type:WSCP | WSCP of lr, xgb | 0.7180 | 0.7204 | [0.7158, 0.7250] | [+0.0016, +0.0033] beat the best single model |
| type:WRCP | WRCP of svm, xgb | 0.7168 | 0.7193 | [0.7147, 0.7240] | [+0.0004, +0.0024] beat the best single model |
| k2 | WSCP of lr, xgb | 0.7180 | 0.7204 | [0.7158, 0.7250] | [+0.0016, +0.0033] beat the best single model |
| k3 | WSCP of lr, svm, xgb | 0.7177 | 0.7201 | [0.7155, 0.7248] | [+0.0012, +0.0031] beat the best single model |
| k4 | WSCP of lr, knn, svm, xgb | 0.7177 | 0.7202 | [0.7155, 0.7249] | [+0.0013, +0.0032] beat the best single model |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.7151 | 0.7178 | [0.7132, 0.7224] | [-0.0012, +0.0010] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7043 | 0.7043 | 0.7102 | 0.7102 | yes | A | 11.4 |
| nearest neighbours | neighbours | 0.6764 | 0.6764 | 0.6837 | 0.6837 | yes | B | 4.7 |
| SVM (RBF kernel) | kernel | 0.7128 | 0.7128 | 0.7171 | 0.7171 | yes | C | 54.1 |
| XGBoost | boosted trees | 0.7149 | 0.7149 | 0.7179 | 0.7179 | yes | D | 8.3 |
| neural network (MLP) | neural network | 0.6590 | 0.6590 | 0.6589 | 0.6589 | yes | E | 52.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7220 | ASC of lr+svm+xgb: 0.7232 | [-0.0015, +0.0038] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.1972 | WRCDS | -0.0103 |
| AE | lr, mlp | 0.1955 | WRCDS | -0.0078 |
| DE | xgb, mlp | 0.1804 | WRCDS | -0.0137 |
| BE | knn, mlp | 0.1798 | WRCDS | +0.0087 |
| AB | lr, knn | 0.1148 | WSCP | +0.0004 |
| AD | lr, xgb | 0.0967 | WSCP | +0.0025 |
| BC | knn, svm | 0.0844 | WSCP | -0.0037 |
| CD | svm, xgb | 0.0666 | ASC | +0.0025 |
| BD | knn, xgb | 0.0567 | WSCP | -0.0002 |
| AC | lr, svm | 0.0435 | WSCP | -0.0013 |

## Notes

- Not comparable with the paper: see the published line. The first reproduction shows what the after-delivery columns give away.
- Shipping mode fixes the scheduled days (first class 1, second class 2, standard 4, same day 0) and most of the answer: 95% of first-class orders are late, 38% of standard ones.
- 180,519 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

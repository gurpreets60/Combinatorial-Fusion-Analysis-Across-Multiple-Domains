# SWE-01: Defective software modules (NASA JM1)

Run 2026-12-13 07:50 (0.02 min). 7,782 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 6,225 training items and 1,557 test items (21 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.6812, test **0.7121**.
- CFA's choice (chosen on training): **WSCP of ABCDE** (logistic regression, nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.7001, test **0.7341**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0033, +0.0403]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7185 (XGBoost), best combination 0.7354 (ARC of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+knn+svm+xgb+mlp, test 0.7341; difference [+0.0033, +0.0403]: beat the best single model.

On the test part, 121 of 156 combinations score better than the best single model, and 124 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 22 of 26 | 18 of 26 |
| Diversity strength | 21 of 26 | 21 of 26 |
| Performance | 22 of 26 | 17 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.7121 |
| Ours: CFA's choice, chosen on training (test part) | 0.7341 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.6812 | 0.7121 | [0.6782, 0.7444] | - |
| cfa | WSCP of lr, knn, svm, xgb, mlp | 0.7001 | 0.7341 | [0.6999, 0.7644] | [+0.0033, +0.0403] beat the best single model |
| type:ASC | ASC of lr, knn, svm, xgb, mlp | 0.7001 | 0.7341 | [0.6998, 0.7644] | [+0.0032, +0.0402] beat the best single model |
| type:ARC | ARC of lr, knn, xgb, mlp | 0.6972 | 0.7311 | [0.6979, 0.7613] | [+0.0057, +0.0317] beat the best single model |
| type:WSCDS | WSCDS of lr, knn, svm, xgb, mlp | 0.6997 | 0.7338 | [0.6991, 0.7641] | [+0.0014, +0.0406] beat the best single model |
| type:WRCDS | WRCDS of lr, knn, xgb, mlp | 0.6969 | 0.7297 | [0.6967, 0.7601] | [+0.0057, +0.0292] beat the best single model |
| type:WSCP | WSCP of lr, knn, svm, xgb, mlp | 0.7001 | 0.7341 | [0.6999, 0.7644] | [+0.0033, +0.0403] beat the best single model |
| type:WRCP | WRCP of lr, knn, xgb, mlp | 0.6972 | 0.7311 | [0.6979, 0.7613] | [+0.0058, +0.0318] beat the best single model |
| k2 | WSCP of xgb, mlp | 0.6938 | 0.7345 | [0.7007, 0.7648] | [+0.0047, +0.0417] beat the best single model |
| k3 | WSCP of knn, xgb, mlp | 0.6971 | 0.7349 | [0.7005, 0.7647] | [+0.0023, +0.0437] beat the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.6997 | 0.7341 | [0.7003, 0.7641] | [+0.0038, +0.0402] beat the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7001 | 0.7341 | [0.6999, 0.7644] | [+0.0033, +0.0403] beat the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6749 | 0.6749 | 0.6890 | 0.6890 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.6690 | 0.6690 | 0.7037 | 0.7037 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6039 | 0.6039 | 0.6091 | 0.6091 | yes | C | 3.7 |
| XGBoost | boosted trees | 0.6755 | 0.6755 | 0.7185 | 0.7185 | yes | D | 1.7 |
| neural network (MLP) | neural network | 0.6812 | 0.6812 | 0.7121 | 0.7121 | yes | E | 5.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | lr (ASC): 0.2726 | WSCP of lr+xgb: 0.2946 | [-0.0261, +0.0668] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1490 | WSCDS | -0.0029 |
| BC | knn, svm | 0.1308 | WSCDS | -0.0003 |
| AC | lr, svm | 0.1072 | WSCP | +0.0015 |
| CE | svm, mlp | 0.1042 | WSCP | +0.0004 |
| AB | lr, knn | 0.0651 | WSCP | +0.0139 |
| AD | lr, xgb | 0.0624 | ASC | +0.0098 |
| DE | xgb, mlp | 0.0475 | WSCP | +0.0160 |
| BD | knn, xgb | 0.0409 | WSCDS | +0.0082 |
| BE | knn, mlp | 0.0407 | WSCP | +0.0128 |
| AE | lr, mlp | 0.0313 | ASC | -0.0075 |

## Notes

- 7,782 modules, 1672 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

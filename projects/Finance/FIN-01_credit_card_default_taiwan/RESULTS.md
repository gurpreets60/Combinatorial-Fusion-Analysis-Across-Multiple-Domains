# FIN-01: Credit-card default (Taiwan)

Run 2026-12-13 04:40 (0.86 min). 30,000 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Yeh I-C., Lien C-h. (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. Expert Systems with Applications 36(2), 2473-2480

## What was done, in order

1. **Split.** One random split (seed 0): 24,000 training items and 6,000 test items (23 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 19 of 45; 10 candidates; kept (the best performers of the candidates): A = nearest neighbours, B = SVM (RBF kernel), C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7731, test **0.7776**.
- CFA's choice (chosen on training): **WSCP of BCEF** (SVM (RBF kernel), random forest, XGBoost, neural network (MLP)): training 0.7812, test **0.7830**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0008, +0.0096]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7776 (neural network (MLP)), best combination 0.7830 (WSCP of BCEF).

On the test part, 144 of 342 combinations score better than the best single model, and 196 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 57 | 24 of 57 |
| Diversity strength | 25 of 57 | 20 of 57 |
| Performance | 27 of 57 | 22 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Yeh & Lien 2009 (abstract): of six methods (kNN, logistic regression, discriminant analysis, naive Bayes, neural network, classification tree), only the neural network estimates the real probability of default accurately (sorting smoothing method) | not a number |
| Pyzhov & Pyzhov 2017 (MPRA 79326), replication on a 5,000-row sample, 10-fold CV: AUC kNN / logistic / neural network / random forest | 0.725 / 0.739 / 0.735 / 0.762 |
| ... accuracy, same models | 0.811 / 0.819 / 0.820 / 0.819 |
| Reproduced here: sorting smoothing method (test part), neural network alone: R2, intercept A, slope B | 0.9597, -0.0078, 0.9746 |
| Reproduced here: sorting smoothing method (test part), best single model: R2, intercept A, slope B | 0.9597, -0.0078, 0.9746 |
| Reproduced here: sorting smoothing method (test part), CFA's choice: R2, intercept A, slope B | 0.9588, -0.0006, 0.9877 |
| Ours: best single, chosen on training (test part) | 0.7776 |
| Ours: CFA's choice, chosen on training (test part) | 0.7830 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7731 | 0.7776 | [0.7632, 0.7912] | - |
| cfa | WSCP of svm, rf, xgb, mlp | 0.7812 | 0.7830 | [0.7688, 0.7964] | [+0.0008, +0.0096] beat the best single model |
| type:ASC | ASC of svm, rf, xgb, mlp | 0.7812 | 0.7829 | [0.7688, 0.7964] | [+0.0007, +0.0096] beat the best single model |
| type:ARC | ARC of svm, rf, xgb, mlp | 0.7806 | 0.7822 | [0.7679, 0.7959] | [+0.0002, +0.0088] beat the best single model |
| type:WSCDS | WSCDS of svm, rf, xgb, mlp | 0.7811 | 0.7828 | [0.7685, 0.7964] | [+0.0004, +0.0097] beat the best single model |
| type:WRCDS | WRCDS of svm, rf, xgb, mlp | 0.7805 | 0.7821 | [0.7678, 0.7957] | [+0.0004, +0.0085] beat the best single model |
| type:WSCP | WSCP of svm, rf, xgb, mlp | 0.7812 | 0.7830 | [0.7688, 0.7964] | [+0.0008, +0.0096] beat the best single model |
| type:WRCP | WRCP of svm, rf, xgb, mlp | 0.7806 | 0.7822 | [0.7679, 0.7959] | [+0.0001, +0.0089] beat the best single model |
| k2 | WSCP of svm, xgb | 0.7786 | 0.7803 | [0.7659, 0.7938] | [-0.0027, +0.0075] no gain shown |
| k3 | WSCP of svm, rf, xgb | 0.7801 | 0.7813 | [0.7671, 0.7950] | [-0.0025, +0.0092] no gain shown |
| k4 | WSCP of svm, rf, xgb, mlp | 0.7812 | 0.7830 | [0.7688, 0.7964] | [+0.0008, +0.0096] beat the best single model |
| k5 | WSCDS of svm, rf, et, xgb, mlp | 0.7807 | 0.7816 | [0.7670, 0.7948] | [-0.0016, +0.0096] no gain shown |
| k6 | WSCP of knn, svm, rf, et, xgb, mlp | 0.7776 | 0.7797 | [0.7651, 0.7931] | [-0.0035, +0.0081] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7280 | 0.7280 | 0.7179 | 0.7179 | yes |  | 5.5 |
| linear discriminant | linear | 0.7218 | 0.7218 | 0.7135 | 0.7135 | yes |  | 0.1 |
| naive Bayes | probabilistic | 0.7307 | 0.7307 | 0.7082 | 0.7082 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.7341 | 0.7341 | 0.7382 | 0.7382 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.7730 | 0.7730 | 0.7737 | 0.7737 | yes | B | 7.1 |
| decision tree | single tree | 0.6663 | 0.6663 | 0.6609 | 0.6609 | yes |  | 1.9 |
| random forest | bagged trees | 0.7669 | 0.7669 | 0.7665 | 0.7665 | yes | C | 11.9 |
| extra trees | bagged trees | 0.7536 | 0.7536 | 0.7483 | 0.7483 | yes | D | 7.3 |
| XGBoost | boosted trees | 0.7709 | 0.7709 | 0.7731 | 0.7731 | yes | E | 2.9 |
| neural network (MLP) | neural network | 0.7731 | 0.7731 | 0.7776 | 0.7776 | yes | F | 7.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, lda, svm, rf, xgb, mlp | mlp (ASC): 0.8212 | ARC of lr+xgb+mlp: 0.8215 | [-0.0025, +0.0032] no gain shown |
| Brier score | lr, svm, rf, et, xgb, mlp | mlp (ASC): 0.1353 | WSCP of svm+rf+xgb+mlp: 0.1342 | [+0.0002, +0.0022] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | rf, xgb | 0.0310 | WSCDS | +0.0040 |
| AB | knn, svm | 0.0303 | WRCDS | -0.0051 |
| BE | svm, xgb | 0.0262 | WSCP | +0.0066 |
| AF | knn, mlp | 0.0249 | WRCDS | -0.0060 |
| AE | knn, xgb | 0.0238 | ARC | -0.0043 |
| DE | et, xgb | 0.0232 | WSCDS | +0.0006 |
| AC | knn, rf | 0.0230 | WRCDS | -0.0010 |
| EF | xgb, mlp | 0.0220 | ARC | +0.0038 |
| BD | svm, et | 0.0198 | WSCDS | +0.0003 |
| BC | svm, rf | 0.0186 | WSCDS | +0.0051 |
| AD | knn, et | 0.0183 | WRCDS | +0.0031 |
| DF | et, mlp | 0.0153 | WSCP | -0.0027 |
| CF | rf, mlp | 0.0144 | WSCP | +0.0030 |
| CD | rf, et | 0.0115 | WSCDS | -0.0039 |
| BF | svm, mlp | 0.0105 | WSCP | +0.0003 |

## Notes

- The paper's tables (error rates and lift-chart area ratios of the six methods) are behind a paywall and no open copy could be checked, so no number of theirs is quoted here; the replication above is open.
- Sex, education and marriage are codes and are one-hot encoded; the repayment-status columns are kept as numbers (months of delay).
- 30,000 rows: one split, no extra splits (the rule is at most 5,000 rows).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# AGR-01: Dry-bean variety from images

Run 2026-12-13 04:49 (0.84 min). 13,611 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Koklu M., Ozkan I.A. (2020). Multiclass classification of dry beans using computer vision and machine learning techniques. Computers and Electronics in Agriculture 174, 105507 (10-fold cross-validation)

## What was done, in order

1. **Split.** One random split (seed 0): 10,888 training items and 2,723 test items (16 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2606; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 15 of 45; 10 candidates; kept (the best performers of the candidates): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = random forest, E = XGBoost, F = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9307, test **0.9335**.
- CFA's choice (chosen on training): **WRCDS of CF** (SVM (RBF kernel), neural network (MLP)): training 0.9307, test **0.9335**.
- No skill on the test part (the training class shares): 0.2604.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9335 (neural network (MLP)), best combination 0.9350 (ASC of AF).

On the test part, 13 of 342 combinations score better than the best single model, and 114 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 57 | 0 of 57 |
| Diversity strength | 4 of 57 | 1 of 57 |
| Performance | 4 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Koklu & Ozkan 2020, SVM (best of four), accuracy | 0.9313 |
| ... decision tree | 0.9252 |
| ... multilayer perceptron | 0.9173 |
| ... k nearest neighbours | 0.8792 |
| Reproduced here: our SVM (RBF kernel), 10-fold cross-validation (their set-up) | accuracy 0.9270 (sd 0.0070), macro F1 0.9389 (sd 0.0061) |
| Ours: best single, chosen on training (test part) | 0.9335 |
| Ours: CFA's choice, chosen on training (test part) | 0.9335 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9307 | 0.9335 | [0.9243, 0.9431] | - |
| cfa | WRCDS of svm, mlp | 0.9307 | 0.9335 | [0.9243, 0.9431] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of knn, mlp | 0.9307 | 0.9317 | [0.9221, 0.9412] | [-0.0070, +0.0026] no gain shown |
| type:ARC | ARC of svm, mlp | 0.9307 | 0.9324 | [0.9225, 0.9420] | [-0.0044, +0.0022] no gain shown |
| type:WSCDS | WSCDS of knn, mlp | 0.9307 | 0.9317 | [0.9221, 0.9412] | [-0.0070, +0.0026] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.9307 | 0.9335 | [0.9243, 0.9431] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, mlp | 0.9307 | 0.9317 | [0.9221, 0.9412] | [-0.0070, +0.0026] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.9299 | 0.9306 | [0.9210, 0.9401] | [-0.0070, +0.0007] no gain shown |
| k2 | WRCDS of svm, mlp | 0.9307 | 0.9335 | [0.9243, 0.9431] | [+0.0000, +0.0000] no gain shown |
| k3 | WRCDS of svm, xgb, mlp | 0.9302 | 0.9310 | [0.9218, 0.9409] | [-0.0066, +0.0011] no gain shown |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.9304 | 0.9317 | [0.9218, 0.9405] | [-0.0077, +0.0037] no gain shown |
| k5 | WSCDS of lr, knn, rf, xgb, mlp | 0.9299 | 0.9310 | [0.9214, 0.9394] | [-0.0084, +0.0029] no gain shown |
| k6 | ASC of lr, knn, svm, rf, xgb, mlp | 0.9291 | 0.9306 | [0.9210, 0.9390] | [-0.0081, +0.0018] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9225 | 0.9225 | 0.9288 | 0.9288 | yes | A | 1.6 |
| linear discriminant | linear | 0.8970 | 0.8970 | 0.8939 | 0.8939 | yes |  | 0.1 |
| naive Bayes | probabilistic | 0.8975 | 0.8975 | 0.8964 | 0.8964 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.9218 | 0.9218 | 0.9277 | 0.9277 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9274 | 0.9274 | 0.9302 | 0.9302 | yes | C | 7.2 |
| decision tree | single tree | 0.8988 | 0.8988 | 0.9144 | 0.9144 | yes |  | 0.9 |
| random forest | bagged trees | 0.9197 | 0.9197 | 0.9236 | 0.9236 | yes | D | 7.9 |
| extra trees | bagged trees | 0.9175 | 0.9175 | 0.9240 | 0.9240 | yes |  | 4.0 |
| XGBoost | boosted trees | 0.9246 | 0.9246 | 0.9277 | 0.9277 | yes | E | 11.5 |
| neural network (MLP) | neural network | 0.9307 | 0.9307 | 0.9335 | 0.9335 | yes | F | 14.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, rf, xgb, mlp | mlp (ASC): 0.9453 | WRCDS of svm+mlp: 0.9453 | [+0.0000, +0.0000] no gain shown |
| MCC | lr, knn, svm, rf, xgb, mlp | mlp (ASC): 0.9197 | WRCDS of svm+mlp: 0.9197 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, xgb | 0.3093 | ASC | +0.0022 |
| CF | svm, mlp | 0.2927 | WRCDS | +0.0000 |
| BC | knn, svm | 0.2892 | WSCDS | -0.0007 |
| CD | svm, rf | 0.2839 | ASC | +0.0004 |
| AC | lr, svm | 0.2764 | WSCDS | -0.0015 |
| BE | knn, xgb | 0.1098 | ASC | +0.0055 |
| AE | lr, xgb | 0.1040 | WSCDS | +0.0029 |
| DE | rf, xgb | 0.1013 | WSCDS | +0.0007 |
| EF | xgb, mlp | 0.0625 | WRCDS | -0.0007 |
| BF | knn, mlp | 0.0496 | ASC | -0.0018 |
| AF | lr, mlp | 0.0443 | WSCDS | +0.0015 |
| DF | rf, mlp | 0.0413 | WSCDS | -0.0033 |
| AB | lr, knn | 0.0215 | ASC | +0.0022 |
| BD | knn, rf | 0.0171 | WSCDS | +0.0015 |
| AD | lr, rf | 0.0133 | ASC | +0.0007 |

## Notes

- The paper's four accuracies are quoted from its results summary (the publisher's page and later papers repeat them); the paper is behind a paywall.
- Multiclass CFA: score combinations average the class-probability matrices and take the top class; rank combinations average each model's ranking of the classes within the grain (Borda) and take the top class.
- 13,611 rows: one split, no extra splits (the rule is at most 5,000 rows).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

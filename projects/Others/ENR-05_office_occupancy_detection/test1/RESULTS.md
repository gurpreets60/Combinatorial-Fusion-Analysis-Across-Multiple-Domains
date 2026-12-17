# ENR-05: Office occupancy detection (test set 1)

Run 2026-12-13 07:19 (0.29 min). 10,808 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Candanedo L.M., Feldheim V. (2016). Accurate occupancy detection of an office room from light, temperature, humidity and CO2 measurements using statistical learning models. Energy and Buildings 112, 28-39

## What was done, in order

1. **Split.** The official training set and test set 1: 8,143 training items and 2,665 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7877; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9948, test **0.9388**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.9948, test **0.9332**.
- No skill on the test part (the training class shares): 0.6353.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0101, -0.0015]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9790 (logistic regression), best combination 0.9794 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9332; difference [-0.0101, -0.0015]: worse than the best single model.

On the test part, 76 of 156 combinations score better than the best single model, and 2 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 26 | 15 of 26 |
| Diversity strength | 9 of 26 | 15 of 26 |
| Performance | 11 of 26 | 15 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Candanedo & Feldheim 2016, test set 1, all inputs with time of day and weekday, from the comments in the authors' published code: LDA | 0.979 |
| Candanedo & Feldheim 2016, test set 1, all inputs with time of day and weekday, from the comments in the authors' published code: random forest | 0.9553 |
| Reproduced here: our lda, the official split | accuracy 0.9790 (sd 0.0000) |
| Reproduced here: our rf, the official split | accuracy 0.9580 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.9388 |
| Ours: CFA's choice, chosen on training (test part) | 0.9332 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9948 | 0.9388 | [0.9302, 0.9475] | - |
| cfa | ASC of xgb, mlp | 0.9948 | 0.9332 | [0.9238, 0.9422] | [-0.0101, -0.0015] worse than the best single model |
| type:ASC | ASC of xgb, mlp | 0.9948 | 0.9332 | [0.9238, 0.9422] | [-0.0101, -0.0015] worse than the best single model |
| type:ARC | ARC of xgb, mlp | 0.9947 | 0.9257 | [0.9156, 0.9351] | [-0.0184, -0.0083] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9948 | 0.9411 | [0.9321, 0.9497] | [-0.0011, +0.0056] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.9948 | 0.9257 | [0.9156, 0.9351] | [-0.0184, -0.0083] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.9948 | 0.9332 | [0.9238, 0.9422] | [-0.0101, -0.0015] worse than the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.9947 | 0.9257 | [0.9156, 0.9351] | [-0.0184, -0.0083] worse than the best single model |
| k2 | ASC of xgb, mlp | 0.9948 | 0.9332 | [0.9238, 0.9422] | [-0.0101, -0.0015] worse than the best single model |
| k3 | ASC of knn, xgb, mlp | 0.9948 | 0.9268 | [0.9171, 0.9362] | [-0.0173, -0.0071] worse than the best single model |
| k4 | ASC of knn, svm, xgb, mlp | 0.9947 | 0.9257 | [0.9159, 0.9355] | [-0.0184, -0.0083] worse than the best single model |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9944 | 0.9280 | [0.9182, 0.9373] | [-0.0158, -0.0060] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9888 | 0.9888 | 0.9790 | 0.9790 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.9940 | 0.9940 | 0.9471 | 0.9467 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.9898 | 0.9898 | 0.8983 | 0.8983 | yes | C | 0.3 |
| XGBoost | boosted trees | 0.9948 | 0.9948 | 0.9388 | 0.9388 | yes | D | 1.4 |
| neural network (MLP) | neural network | 0.9932 | 0.9932 | 0.9246 | 0.9242 | yes | E | 14.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8674 | WSCDS of knn+xgb+mlp: 0.8681 | [-0.0098, +0.0115] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1431 | ASC | -0.0060 |
| BC | knn, svm | 0.1366 | ASC | -0.0210 |
| CE | svm, mlp | 0.1330 | ASC | -0.0026 |
| AC | lr, svm | 0.1185 | ASC | +0.0000 |
| AD | lr, xgb | 0.0625 | ASC | -0.0180 |
| AB | lr, knn | 0.0478 | ASC | -0.0338 |
| AE | lr, mlp | 0.0412 | ASC | -0.0473 |
| DE | xgb, mlp | 0.0245 | ASC | -0.0056 |
| BD | knn, xgb | 0.0218 | WSCDS | -0.0199 |
| BE | knn, mlp | 0.0094 | ARC | -0.0255 |

## Notes

- Source of the published numbers: 'Model Development.R' in github.com/LuisM78/Occupancy-detection-data.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

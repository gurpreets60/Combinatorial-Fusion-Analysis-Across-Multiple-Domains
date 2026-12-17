# ENR-05: Office occupancy detection (test set 2)

Run 2026-12-13 07:19 (0.28 min). 17,895 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Candanedo L.M., Feldheim V. (2016). Accurate occupancy detection of an office room from light, temperature, humidity and CO2 measurements using statistical learning models. Energy and Buildings 112, 28-39

## What was done, in order

1. **Split.** The official training set and test set 2: 8,143 training items and 9,752 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7877; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9948, test **0.9645**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.9948, test **0.9633**.
- No skill on the test part (the training class shares): 0.7899.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0032, +0.0007]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9941 (logistic regression), best combination 0.9944 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9633; difference [-0.0032, +0.0007]: no gain shown.

On the test part, 84 of 156 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 14 of 26 | 14 of 26 |
| Diversity strength | 14 of 26 | 14 of 26 |
| Performance | 14 of 26 | 14 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Candanedo & Feldheim 2016, test set 2, all inputs with time of day and weekday, from the comments in the authors' published code: LDA | 0.9933 |
| Candanedo & Feldheim 2016, test set 2, all inputs with time of day and weekday, from the comments in the authors' published code: random forest | 0.9806 |
| Reproduced here: our lda, the official split | accuracy 0.9932 (sd 0.0000) |
| Reproduced here: our rf, the official split | accuracy 0.9784 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.9645 |
| Ours: CFA's choice, chosen on training (test part) | 0.9633 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9948 | 0.9645 | [0.9608, 0.9680] | - |
| cfa | ASC of xgb, mlp | 0.9948 | 0.9633 | [0.9595, 0.9671] | [-0.0032, +0.0007] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9948 | 0.9633 | [0.9595, 0.9671] | [-0.0032, +0.0007] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9947 | 0.9595 | [0.9556, 0.9634] | [-0.0073, -0.0028] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9948 | 0.9633 | [0.9594, 0.9669] | [-0.0023, -0.0002] worse than the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9948 | 0.9597 | [0.9558, 0.9637] | [-0.0071, -0.0026] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.9948 | 0.9633 | [0.9595, 0.9671] | [-0.0032, +0.0007] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.9947 | 0.9595 | [0.9556, 0.9634] | [-0.0073, -0.0028] worse than the best single model |
| k2 | ASC of xgb, mlp | 0.9948 | 0.9633 | [0.9595, 0.9671] | [-0.0032, +0.0007] no gain shown |
| k3 | ASC of knn, xgb, mlp | 0.9948 | 0.9660 | [0.9625, 0.9694] | [-0.0002, +0.0032] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9947 | 0.9654 | [0.9621, 0.9691] | [-0.0007, +0.0028] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9944 | 0.9640 | [0.9603, 0.9676] | [-0.0023, +0.0013] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9888 | 0.9888 | 0.9941 | 0.9941 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.9940 | 0.9940 | 0.9677 | 0.9677 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9898 | 0.9898 | 0.9483 | 0.9483 | yes | C | 0.4 |
| XGBoost | boosted trees | 0.9948 | 0.9948 | 0.9645 | 0.9645 | yes | D | 1.0 |
| neural network (MLP) | neural network | 0.9932 | 0.9932 | 0.9549 | 0.9549 | yes | E | 13.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8910 | WSCDS of knn+xgb+mlp: 0.9008 | [+0.0055, +0.0149] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1431 | ASC | +0.0025 |
| BC | knn, svm | 0.1366 | ASC | -0.0066 |
| CE | svm, mlp | 0.1330 | ASC | -0.0006 |
| AC | lr, svm | 0.1185 | ASC | +0.0002 |
| AD | lr, xgb | 0.0625 | ASC | -0.0132 |
| AB | lr, knn | 0.0478 | ASC | -0.0252 |
| AE | lr, mlp | 0.0412 | ASC | -0.0426 |
| DE | xgb, mlp | 0.0245 | ASC | -0.0012 |
| BD | knn, xgb | 0.0218 | WSCDS | -0.0007 |
| BE | knn, mlp | 0.0094 | ARC | -0.0082 |

## Notes

- Source of the published numbers: 'Model Development.R' in github.com/LuisM78/Occupancy-detection-data.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

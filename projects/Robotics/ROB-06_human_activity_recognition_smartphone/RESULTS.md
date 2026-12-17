# ROB-06: Human activity recognition (smartphone)

Run 2026-12-13 06:41 (4.1 min). 10,299 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Anguita D., Ghio A., Oneto L., Parra X., Reyes-Ortiz J.L. (2013). A public domain dataset for human activity recognition using smartphones. ESANN 2013, 437-442

## What was done, in order

1. **Split.** The data set's official split by person (21 people for training, 9 for testing): 7,352 training items and 2,947 test items (561 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1914; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.9385, test **0.9589**.
- CFA's choice (chosen on training): **ASC of ACD** (logistic regression, SVM (RBF kernel), XGBoost): training 0.9449, test **0.9654**.
- No skill on the test part (the training class shares): 0.1822.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0017, +0.0112]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9589 (logistic regression), best combination 0.9654 (ASC of ACD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm+xgb, test 0.9654; difference [+0.0017, +0.0112]: beat the best single model.

On the test part, 48 of 156 combinations score better than the best single model, and 77 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 2 of 26 |
| Diversity strength | 6 of 26 | 10 of 26 |
| Performance | 12 of 26 | 5 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Anguita et al. 2013: multiclass SVM, official test people, accuracy | 0.96 |
| Reproduced here: our SVM (RBF kernel) on the official split | accuracy 0.9522 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.9589 |
| Ours: CFA's choice, chosen on training (test part) | 0.9654 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9385 | 0.9589 | [0.9515, 0.9654] | - |
| cfa | ASC of lr, svm, xgb | 0.9449 | 0.9654 | [0.9586, 0.9715] | [+0.0017, +0.0112] beat the best single model |
| type:ASC | ASC of lr, svm, xgb | 0.9449 | 0.9654 | [0.9586, 0.9715] | [+0.0017, +0.0112] beat the best single model |
| type:ARC | ARC of lr, svm, xgb | 0.9438 | 0.9617 | [0.9545, 0.9681] | [-0.0017, +0.0075] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.9444 | 0.9606 | [0.9532, 0.9674] | [-0.0037, +0.0071] no gain shown |
| type:WRCDS | WRCDS of lr, svm, xgb | 0.9434 | 0.9620 | [0.9545, 0.9684] | [-0.0014, +0.0078] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.9449 | 0.9654 | [0.9586, 0.9715] | [+0.0017, +0.0112] beat the best single model |
| type:WRCP | WRCP of lr, svm, xgb | 0.9438 | 0.9613 | [0.9542, 0.9678] | [-0.0020, +0.0071] no gain shown |
| k2 | ASC of lr, xgb | 0.9444 | 0.9606 | [0.9532, 0.9674] | [-0.0037, +0.0071] no gain shown |
| k3 | ASC of lr, svm, xgb | 0.9449 | 0.9654 | [0.9586, 0.9715] | [+0.0017, +0.0112] beat the best single model |
| k4 | WSCP of lr, knn, svm, xgb | 0.9449 | 0.9617 | [0.9545, 0.9678] | [-0.0024, +0.0075] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9403 | 0.9623 | [0.9555, 0.9684] | [-0.0014, +0.0085] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9385 | 0.9385 | 0.9589 | 0.9589 | yes | A | 70.2 |
| nearest neighbours | neighbours | 0.8799 | 0.8799 | 0.8911 | 0.8911 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9343 | 0.9343 | 0.9522 | 0.9522 | yes | C | 10.5 |
| XGBoost | boosted trees | 0.9285 | 0.9285 | 0.9420 | 0.9420 | yes | D | 154.1 |
| neural network (MLP) | neural network | 0.9293 | 0.9293 | 0.9522 | 0.9522 | yes | E | 8.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.9588 | WSCP of lr+svm+xgb: 0.9648 | [+0.0010, +0.0111] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.2823 | ASC | +0.0010 |
| CE | svm, mlp | 0.2717 | WSCDS | +0.0014 |
| AB | lr, knn | 0.2682 | ASC | -0.0027 |
| AC | lr, svm | 0.2676 | WRCDS | +0.0010 |
| CD | svm, xgb | 0.2656 | WSCP | +0.0007 |
| BD | knn, xgb | 0.2652 | ASC | +0.0034 |
| BC | knn, svm | 0.2333 | WSCP | -0.0075 |
| DE | xgb, mlp | 0.0247 | ASC | +0.0058 |
| AE | lr, mlp | 0.0203 | WRCDS | +0.0003 |
| AD | lr, xgb | 0.0073 | ASC | +0.0017 |

## Notes

- The test people never appear in training, and the 5 folds inside the training part keep each person in one fold.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

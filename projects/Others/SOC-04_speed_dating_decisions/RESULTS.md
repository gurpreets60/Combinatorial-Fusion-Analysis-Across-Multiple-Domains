# SOC-04: Speed-dating matches

Run 2026-12-13 07:45 (0.41 min). 8,378 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Fisman R., Iyengar S.S., Kamenica E., Simonson I. (2006). Gender differences in mate selection: evidence from a speed dating experiment. The Quarterly Journal of Economics 121(2), 673-697

## What was done, in order

1. **Split.** One random split (seed 0): 6,684 training items and 1,694 test items (89 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8501, test **0.8347**.
- CFA's choice (chosen on training): **WRCDS of CD** (SVM (RBF kernel), XGBoost): training 0.8541, test **0.8370**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0024, +0.0071]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8347 (XGBoost), best combination 0.8383 (WRCDS of CDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+xgb, test 0.8370; difference [-0.0024, +0.0071]: no gain shown.

On the test part, 14 of 156 combinations score better than the best single model, and 23 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 26 | 3 of 26 |
| Diversity strength | 1 of 26 | 3 of 26 |
| Performance | 2 of 26 | 3 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Fisman et al. 2006 estimate what drives each decision (regressions); no prediction score to compare | not comparable |
| Ours: best single, chosen on training (test part) | 0.8347 |
| Ours: CFA's choice, chosen on training (test part) | 0.8370 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8501 | 0.8347 | [0.8070, 0.8622] | - |
| cfa | WRCDS of svm, xgb | 0.8541 | 0.8370 | [0.8100, 0.8647] | [-0.0024, +0.0071] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb, mlp | 0.8517 | 0.8295 | [0.8039, 0.8574] | [-0.0155, +0.0050] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.8538 | 0.8380 | [0.8111, 0.8654] | [-0.0042, +0.0110] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.8520 | 0.8372 | [0.8089, 0.8641] | [-0.0052, +0.0098] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.8541 | 0.8370 | [0.8100, 0.8647] | [-0.0024, +0.0071] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb, mlp | 0.8520 | 0.8299 | [0.8038, 0.8579] | [-0.0151, +0.0054] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.8538 | 0.8380 | [0.8111, 0.8654] | [-0.0043, +0.0110] no gain shown |
| k2 | WRCDS of svm, xgb | 0.8541 | 0.8370 | [0.8100, 0.8647] | [-0.0024, +0.0071] no gain shown |
| k3 | ARC of svm, xgb, mlp | 0.8538 | 0.8380 | [0.8111, 0.8654] | [-0.0042, +0.0110] no gain shown |
| k4 | ARC of lr, svm, xgb, mlp | 0.8529 | 0.8347 | [0.8075, 0.8611] | [-0.0078, +0.0078] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.8527 | 0.8310 | [0.8051, 0.8582] | [-0.0122, +0.0055] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8251 | 0.8251 | 0.8111 | 0.8111 | yes | A | 9.1 |
| nearest neighbours | neighbours | 0.7764 | 0.7764 | 0.7441 | 0.7441 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8374 | 0.8374 | 0.8218 | 0.8218 | yes | C | 5.7 |
| XGBoost | boosted trees | 0.8501 | 0.8501 | 0.8347 | 0.8346 | yes | D | 3.3 |
| neural network (MLP) | neural network | 0.8409 | 0.8409 | 0.8293 | 0.8293 | yes | E | 4.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | svm (ASC): 0.8536 | ASC of lr+knn+svm+xgb: 0.8589 | [-0.0018, +0.0124] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.3026 | WRCDS | +0.0023 |
| AC | lr, svm | 0.2583 | ARC | +0.0032 |
| CE | svm, mlp | 0.2559 | ARC | +0.0038 |
| BC | knn, svm | 0.2368 | WSCDS | -0.0085 |
| BD | knn, xgb | 0.1039 | ARC | -0.0200 |
| BE | knn, mlp | 0.0741 | WSCP | -0.0087 |
| DE | xgb, mlp | 0.0708 | ARC | +0.0035 |
| AB | lr, knn | 0.0705 | WSCP | -0.0047 |
| AD | lr, xgb | 0.0552 | ARC | -0.0041 |
| AE | lr, mlp | 0.0219 | WSCDS | -0.0065 |

## Notes

- The data: the original file as posted with Gelman & Hill's book examples (stat.columbia.edu).
- The ratings are written on the same scorecard as the yes/no decision, so this predicts a match from what both people thought during the date, not before it.
- 8,378 rows and 1,380 matches: above both small-data limits, so one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

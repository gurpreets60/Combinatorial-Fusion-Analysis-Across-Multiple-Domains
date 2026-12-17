# BIO-09: Forest cover type

Run 2026-12-16 13:51 (2.76 min). 581,012 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Blackard J.A., Dean D.J. (1999). Comparative accuracies of artificial neural networks and discriminant analysis in predicting forest cover types from cartographic variables. Computers and Electronics in Agriculture 24, 131-151

## What was done, in order

1. **Split.** The official split: the first 15,120 cells (2,160 of each species) choose, the last 565,892 test: 15,120 training items and 565,892 test items (54 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1429; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8583, test **0.7389**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.8578, test **0.7483**.
- No skill on the test part (the training class shares): 0.3705.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0087, +0.0103]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7389 (XGBoost), best combination 0.7497 (ARC of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.7483; difference [+0.0087, +0.0103]: beat the best single model.

On the test part, 9 of 156 combinations score better than the best single model, and 28 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 26 | 1 of 26 |
| Diversity strength | 2 of 26 | 1 of 26 |
| Performance | 3 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Blackard & Dean 1999, neural network, accuracy on the 565,892 test cells | 0.7058 |
| Blackard & Dean 1999, linear discriminant analysis, the same cells | 0.5838 |
| Reproduced here: our mlp, the official split (their set-up): accuracy, macro F1 | accuracy 0.7302 (sd 0.0000), macro F1 0.6215 (sd 0.0000) |
| Reproduced here: our lda, the official split (their set-up): accuracy, macro F1 | accuracy 0.5781 (sd 0.0000), macro F1 0.4328 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.7389 |
| Ours: CFA's choice, chosen on training (test part) | 0.7483 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8583 | 0.7389 | [0.7377, 0.7400] | - |
| cfa | ASC of xgb, mlp | 0.8578 | 0.7483 | [0.7472, 0.7495] | [+0.0087, +0.0103] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.8578 | 0.7483 | [0.7472, 0.7495] | [+0.0087, +0.0103] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.8505 | 0.7497 | [0.7485, 0.7508] | [+0.0101, +0.0115] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.8575 | 0.7482 | [0.7471, 0.7493] | [+0.0086, +0.0101] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.8577 | 0.7437 | [0.7425, 0.7448] | [+0.0046, +0.0051] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.8577 | 0.7485 | [0.7474, 0.7497] | [+0.0089, +0.0105] beat the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 0.8427 | 0.7330 | [0.7319, 0.7342] | [-0.0066, -0.0050] worse than the best single model |
| k2 | ASC of xgb, mlp | 0.8578 | 0.7483 | [0.7472, 0.7495] | [+0.0087, +0.0103] beat the best single model |
| k3 | WSCP of knn, xgb, mlp | 0.8533 | 0.7414 | [0.7402, 0.7426] | [+0.0017, +0.0034] beat the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.8483 | 0.7296 | [0.7284, 0.7307] | [-0.0101, -0.0085] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8401 | 0.7190 | [0.7179, 0.7202] | [-0.0207, -0.0190] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7049 | 0.7049 | 0.5937 | 0.5937 | yes | A | 10.3 |
| nearest neighbours | neighbours | 0.7758 | 0.7758 | 0.6168 | 0.6168 | yes | B | 1.7 |
| SVM (RBF kernel) | kernel | 0.7229 | 0.7229 | 0.6160 | 0.6160 | yes | C | 48.7 |
| XGBoost | boosted trees | 0.8583 | 0.8583 | 0.7389 | 0.7389 | yes | D | 13.7 |
| neural network (MLP) | neural network | 0.8327 | 0.8327 | 0.7302 | 0.7302 | yes | E | 8.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.6358 | WRCDS of xgb+mlp: 0.6431 | [+0.0067, +0.0080] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2589 | WSCP | -0.0106 |
| CD | svm, xgb | 0.2519 | WSCP | -0.0150 |
| AE | lr, mlp | 0.2434 | WSCP | -0.0150 |
| AD | lr, xgb | 0.2363 | WSCP | -0.0274 |
| BE | knn, mlp | 0.1487 | WSCDS | -0.0066 |
| BD | knn, xgb | 0.1437 | WSCDS | -0.0087 |
| BC | knn, svm | 0.1244 | WSCP | +0.0153 |
| AB | lr, knn | 0.1092 | WSCP | +0.0226 |
| AC | lr, svm | 0.0197 | WSCP | -0.0023 |
| DE | xgb, mlp | 0.0113 | ASC | +0.0094 |

## Notes

- The training part is balanced by design (2,160 cells of each species) while the test part is not (lodgepole pine 48.8%, spruce/fir 36.5%, cottonwood/willow 0.5%), which is the published protocol; a classifier that always answered lodgepole pine would score 0.488 there.
- The paper's neural network had one hidden layer of 120 units trained on the same 11,340 cells with 3,780 held out for stopping; ours uses the whole 15,120 with its own internal validation split, as in every project, so it sees 3,780 cells more.
- The wilderness area and soil type arrive as 44 indicator columns and are kept that way.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

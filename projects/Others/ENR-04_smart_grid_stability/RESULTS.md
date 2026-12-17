# ENR-04: Smart-grid stability

Run 2026-12-13 07:18 (0.43 min). 10,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Arzamasov V., Bohm K., Jochem P. (2018). Towards concise models of grid stability. IEEE International Conference on Communications, Control, and Computing Technologies for Smart Grids (SmartGridComm 2018)

## What was done, in order

1. **Split.** One random split (seed 0): 8,000 training items and 2,000 test items (12 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6380; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9634, test **0.9685**.
- CFA's choice (chosen on training): **WSCDS of CD** (XGBoost, neural network (MLP)): training 0.9655, test **0.9710**.
- No skill on the test part (the training class shares): 0.6380.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0020, +0.0075]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9685 (neural network (MLP)), best combination 0.9725 (WSCDS of BCD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of svm+xgb+mlp, test 0.9705; difference [-0.0025, +0.0065]: no gain shown.

On the test part, 10 of 66 combinations score better than the best single model, and 13 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 11 | 1 of 11 |
| Diversity strength | 2 of 11 | 1 of 11 |
| Performance | 2 of 11 | 1 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Arzamasov et al. 2018 fit decision trees for insight; no open copy of their accuracies could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9685 |
| Ours: CFA's choice, chosen on training (test part) | 0.9710 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9634 | 0.9685 | [0.9615, 0.9755] | - |
| cfa | WSCDS of xgb, mlp | 0.9655 | 0.9710 | [0.9635, 0.9780] | [-0.0020, +0.0075] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9649 | 0.9695 | [0.9615, 0.9765] | [-0.0035, +0.0060] no gain shown |
| type:ARC | ARC of svm, mlp | 0.9624 | 0.9685 | [0.9610, 0.9760] | [-0.0055, +0.0060] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9655 | 0.9710 | [0.9635, 0.9780] | [-0.0020, +0.0075] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.9630 | 0.9695 | [0.9615, 0.9770] | [-0.0045, +0.0065] no gain shown |
| type:WSCP | WSCP of svm, xgb, mlp | 0.9650 | 0.9710 | [0.9635, 0.9775] | [-0.0025, +0.0075] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.9624 | 0.9685 | [0.9610, 0.9760] | [-0.0055, +0.0060] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9655 | 0.9710 | [0.9635, 0.9780] | [-0.0020, +0.0075] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.9655 | 0.9725 | [0.9650, 0.9790] | [-0.0010, +0.0090] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.9631 | 0.9670 | [0.9585, 0.9745] | [-0.0070, +0.0040] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8167 | 0.8167 | 0.8150 | 0.8150 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8788 | 0.8788 | 0.8755 | 0.8755 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.9531 | 0.9531 | 0.9575 | 0.9575 | yes | B | 2.7 |
| XGBoost | boosted trees | 0.9453 | 0.9453 | 0.9575 | 0.9575 | yes | C | 1.9 |
| neural network (MLP) | neural network | 0.9634 | 0.9634 | 0.9685 | 0.9685 | yes | D | 20.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | knn, svm, xgb, mlp | mlp (ASC): 0.9961 | WSCDS of svm+mlp: 0.9963 | [+0.0000, +0.0005] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | svm, mlp | 0.3603 | ASC | -0.0015 |
| BC | svm, xgb | 0.3280 | ARC | +0.0070 |
| AD | knn, mlp | 0.2389 | WSCP | +0.0000 |
| AB | knn, svm | 0.2257 | ARC | -0.0280 |
| AC | knn, xgb | 0.1876 | WSCP | -0.0065 |
| CD | xgb, mlp | 0.0712 | WSCDS | +0.0025 |

## Notes

- The producer's power p1 is minus the sum of the consumers' (p2 + p3 + p4), so one input is redundant.
- 10,000 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# RET-03: Hotel booking cancellation

Run 2026-12-13 06:50 (2.04 min). 119,390 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Antonio N., de Almeida A., Nunes L. (2019). Hotel booking demand datasets. Data in Brief 22, 41-49; and Antonio N., de Almeida A., Nunes L. (2017). Predicting hotel booking cancellations to decrease uncertainty and increase revenue. Tourism & Management Studies 13(2), 25-39

## What was done, in order

1. **Split.** One random split (seed 0): 95,512 training items and 23,878 test items (28 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = neural network (MLP). The best single model (XGBoost) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9506, test **0.9526**.
- CFA's choice (chosen on training): **WSCP of AB** (logistic regression, neural network (MLP)): training 0.9401, test **0.9426**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0113, -0.0088]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9526 (XGBoost), best combination 0.9426 (WSCP of AB).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of knn+xgb+mlp, test 0.9577; difference [+0.0042, +0.0059]: beat the best single model.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## Beside the paper's numbers

| | Value |
|---|---|
| Antonio et al. 2017 (abstract): accuracy above 90%, but on four other resort hotels' own records, not this file | not comparable |
| Ours: best single, chosen on training (test part) | 0.9526 |
| Ours: CFA's choice, chosen on training (test part) | 0.9426 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9506 | 0.9526 | [0.9502, 0.9549] | - |
| cfa | WSCP of lr, mlp | 0.9401 | 0.9426 | [0.9400, 0.9453] | [-0.0113, -0.0088] worse than the best single model |
| type:ASC | ASC of lr, mlp | 0.9397 | 0.9422 | [0.9395, 0.9449] | [-0.0117, -0.0092] worse than the best single model |
| type:ARC | ARC of lr, mlp | 0.9373 | 0.9391 | [0.9363, 0.9418] | [-0.0149, -0.0122] worse than the best single model |
| type:WSCDS | WSCDS of lr, mlp | 0.9397 | 0.9422 | [0.9395, 0.9449] | [-0.0117, -0.0092] worse than the best single model |
| type:WRCDS | WRCDS of lr, mlp | 0.9373 | 0.9391 | [0.9363, 0.9418] | [-0.0149, -0.0122] worse than the best single model |
| type:WSCP | WSCP of lr, mlp | 0.9401 | 0.9426 | [0.9400, 0.9453] | [-0.0113, -0.0088] worse than the best single model |
| type:WRCP | WRCP of lr, mlp | 0.9367 | 0.9385 | [0.9357, 0.9412] | [-0.0155, -0.0128] worse than the best single model |
| k2 | WSCP of lr, mlp | 0.9401 | 0.9426 | [0.9400, 0.9453] | [-0.0113, -0.0088] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9035 | 0.9035 | 0.9057 | 0.9057 | yes | A | 12.6 |
| nearest neighbours | neighbours | 0.9322 | 0.9322 | 0.9356 | 0.9356 | yes |  | 2.2 |
| SVM (RBF kernel) | kernel | 0.9204 | 0.9204 | 0.9239 | 0.9239 | yes |  | 56.4 |
| XGBoost | boosted trees | 0.9506 | 0.9506 | 0.9526 | 0.9526 | yes |  | 7.8 |
| neural network (MLP) | neural network | 0.9468 | 0.9468 | 0.9495 | 0.9495 | yes | B | 27.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, mlp | xgb (ASC): 0.8792 | WSCP of lr+mlp: 0.8713 | [-0.0108, -0.0046] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, mlp | 0.0830 | WSCP | -0.0068 |

## Notes

- The file is the TidyTuesday copy of the Data in Brief data (both hotels in one table).
- Agent and company are ids: categories (the 30 commonest kept).
- Booking changes count changes up to arrival or cancellation, so they are only partly known at booking; kept, as in most uses of this file.
- 119,390 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

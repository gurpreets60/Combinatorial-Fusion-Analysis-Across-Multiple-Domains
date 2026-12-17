# PHY-05: Neutrino events (MiniBooNE)

Run 2026-12-13 07:32 (1.83 min). 129,596 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Roe B.P., Yang H.J., Zhu J., Liu Y., Stancu I., McGregor G. (2005). Boosted decision trees as an alternative to artificial neural networks for particle identification. Nuclear Instruments and Methods in Physics Research A 543(2-3), 577-584 (arXiv:physics/0408124)

## What was done, in order

1. **Split.** One random split (seed 0): 103,676 training items and 25,920 test items (50 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = XGBoost, D = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9866, test **0.9865**.
- CFA's choice (chosen on training): **ARC of CD** (XGBoost, neural network (MLP)): training 0.9875, test **0.9872**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0004, +0.0009]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9865 (neural network (MLP)), best combination 0.9872 (ARC of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of xgb+mlp, test 0.9872; difference [+0.0004, +0.0009]: beat the best single model.

On the test part, 6 of 66 combinations score better than the best single model, and 8 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 11 | 1 of 11 |
| Diversity strength | 1 of 11 | 1 of 11 |
| Performance | 1 of 11 | 1 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Roe et al. 2005 compare background kept at fixed signal efficiency, in figures; no single number to compare | not comparable |
| Ours: best single, chosen on training (test part) | 0.9865 |
| Ours: CFA's choice, chosen on training (test part) | 0.9872 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9866 | 0.9865 | [0.9854, 0.9877] | - |
| cfa | ARC of xgb, mlp | 0.9875 | 0.9872 | [0.9860, 0.9883] | [+0.0004, +0.0009] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9873 | 0.9871 | [0.9859, 0.9881] | [+0.0002, +0.0008] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.9875 | 0.9872 | [0.9860, 0.9883] | [+0.0004, +0.0009] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9874 | 0.9871 | [0.9860, 0.9882] | [+0.0003, +0.0008] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9874 | 0.9872 | [0.9860, 0.9882] | [+0.0003, +0.0009] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.9873 | 0.9871 | [0.9859, 0.9881] | [+0.0002, +0.0008] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.9875 | 0.9872 | [0.9860, 0.9883] | [+0.0004, +0.0009] beat the best single model |
| k2 | ARC of xgb, mlp | 0.9875 | 0.9872 | [0.9860, 0.9883] | [+0.0004, +0.0009] beat the best single model |
| k3 | WRCDS of knn, xgb, mlp | 0.9865 | 0.9863 | [0.9851, 0.9874] | [-0.0007, +0.0001] no gain shown |
| k4 | WSCP of lr, knn, xgb, mlp | 0.9850 | 0.9848 | [0.9835, 0.9861] | [-0.0023, -0.0012] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9624 | 0.9624 | 0.9622 | 0.9622 | yes | A | 7.0 |
| nearest neighbours | neighbours | 0.9763 | 0.9763 | 0.9765 | 0.9765 | yes | B | 2.6 |
| SVM (RBF kernel) | kernel | 0.9811 | 0.9811 | 0.9809 | 0.9809 | yes |  | 45.2 |
| XGBoost | boosted trees | 0.9858 | 0.9858 | 0.9854 | 0.9854 | yes | C | 8.4 |
| neural network (MLP) | neural network | 0.9866 | 0.9866 | 0.9865 | 0.9865 | yes | D | 25.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, xgb, mlp | mlp (ASC): 0.9619 | WRCP of xgb+mlp: 0.9630 | [-0.0001, +0.0024] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, mlp | 0.0679 | WSCP | -0.0041 |
| AC | lr, xgb | 0.0621 | WRCDS | -0.0045 |
| BD | knn, mlp | 0.0525 | WSCP | -0.0012 |
| BC | knn, xgb | 0.0488 | WRCDS | -0.0012 |
| AB | lr, knn | 0.0406 | WSCP | +0.0005 |
| CD | xgb, mlp | 0.0063 | ARC | +0.0006 |

## Notes

- 129,596 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# FIN-05/4year: Polish company bankruptcy, 4th-year data (status after 2 years)

Run 2026-12-13 05:20 (0.27 min). 9,792 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. Expert Systems with Applications 58, 93-101

## What was done, in order

1. **Split.** One random split (seed 0): 7,833 training items and 1,959 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9306, test **0.9349**.
- CFA's choice (chosen on training): **WSCDS of AD** (logistic regression, XGBoost): training 0.9096, test **0.9030**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0641, -0.0044]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9349 (XGBoost), best combination 0.9032 (WSCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb, test 0.9030; difference [-0.0641, -0.0044]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9349 |
| Ours: CFA's choice, chosen on training (test part) | 0.9030 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9306 | 0.9349 | [0.9082, 0.9588] | - |
| cfa | WSCDS of lr, xgb | 0.9096 | 0.9030 | [0.8619, 0.9410] | [-0.0641, -0.0044] worse than the best single model |
| type:ASC | ASC of lr, svm, xgb | 0.9055 | 0.8967 | [0.8582, 0.9340] | [-0.0707, -0.0086] worse than the best single model |
| type:ARC | ARC of lr, xgb | 0.8794 | 0.8680 | [0.8337, 0.9014] | [-0.1002, -0.0394] worse than the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.9096 | 0.9030 | [0.8619, 0.9410] | [-0.0641, -0.0044] worse than the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.8831 | 0.8832 | [0.8510, 0.9119] | [-0.0749, -0.0310] worse than the best single model |
| type:WSCP | WSCP of lr, svm, xgb | 0.9091 | 0.9002 | [0.8617, 0.9361] | [-0.0670, -0.0061] worse than the best single model |
| type:WRCP | WRCP of lr, xgb | 0.8704 | 0.8556 | [0.8184, 0.8914] | [-0.1161, -0.0480] worse than the best single model |
| k2 | WSCDS of lr, xgb | 0.9096 | 0.9030 | [0.8619, 0.9410] | [-0.0641, -0.0044] worse than the best single model |
| k3 | WSCP of lr, svm, xgb | 0.9091 | 0.9002 | [0.8617, 0.9361] | [-0.0670, -0.0061] worse than the best single model |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.8992 | 0.8942 | [0.8552, 0.9324] | [-0.0722, -0.0117] worse than the best single model |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.8855 | 0.8809 | [0.8374, 0.9220] | [-0.0871, -0.0211] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7650 | 0.7650 | 0.7307 | 0.7307 | yes | A | 1.1 |
| nearest neighbours | neighbours | 0.6700 | 0.6700 | 0.6891 | 0.6891 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7050 | 0.7050 | 0.6945 | 0.6945 | yes | C | 3.3 |
| XGBoost | boosted trees | 0.9306 | 0.9306 | 0.9349 | 0.9349 | yes | D | 4.0 |
| neural network (MLP) | neural network | 0.7533 | 0.7533 | 0.7751 | 0.7750 | yes | E | 6.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.6991 | WSCP of lr+xgb: 0.6931 | [-0.0265, +0.0163] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2175 | WSCP | -0.0520 |
| BC | knn, svm | 0.1765 | WRCP | +0.0189 |
| AC | lr, svm | 0.1717 | WSCP | +0.0333 |
| CE | svm, mlp | 0.1695 | WRCDS | +0.0002 |
| BD | knn, xgb | 0.0930 | WSCDS | -0.0454 |
| DE | xgb, mlp | 0.0851 | WSCDS | -0.0317 |
| AD | lr, xgb | 0.0760 | WSCDS | -0.0319 |
| AB | lr, knn | 0.0362 | WRCDS | +0.0030 |
| AE | lr, mlp | 0.0246 | ARC | -0.0109 |
| BE | knn, mlp | 0.0186 | WRCDS | -0.0135 |

## Notes

- The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so there is no published number to reproduce here.
- About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; they are clipped to the training 0.5-99.5th percentiles before standardising.
- The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year file has 515 bankrupt firms, so it has one split only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

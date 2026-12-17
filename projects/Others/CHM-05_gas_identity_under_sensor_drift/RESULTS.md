# CHM-05: Gas identity under sensor drift

Run 2026-12-13 07:26 (2.54 min). 13,910 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Vergara A., Vembu S., Ayhan T., Ryan M.A., Homer M.L., Huerta R. (2012). Chemical gas sensor drift compensation using classifier ensembles. Sensors and Actuators B: Chemical 166-167, 320-329

## What was done, in order

1. **Split.** By time: batches 1-9 for training, batch 10 for testing: 10,310 training items and 3,600 test items (128 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2337; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9941, test **0.6542**.
- CFA's choice (chosen on training): **ASC of ADE** (logistic regression, XGBoost, neural network (MLP)): training 0.9952, test **0.6986**.
- No skill on the test part (the training class shares): 0.1667.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0364, +0.0531]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7319 (logistic regression), best combination 0.7386 (WRCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+xgb+mlp, test 0.6986; difference [+0.0364, +0.0531]: beat the best single model.

On the test part, 139 of 156 combinations score better than the best single model, and 64 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 23 of 26 | 23 of 26 |
| Diversity strength | 24 of 26 | 24 of 26 |
| Performance | 23 of 26 | 22 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Vergara et al. 2012: weighted SVM ensembles trained batch by batch; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6542 |
| Ours: CFA's choice, chosen on training (test part) | 0.6986 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9941 | 0.6542 | [0.6380, 0.6700] | - |
| cfa | ASC of lr, xgb, mlp | 0.9952 | 0.6986 | [0.6839, 0.7142] | [+0.0364, +0.0531] beat the best single model |
| type:ASC | ASC of lr, xgb, mlp | 0.9952 | 0.6986 | [0.6839, 0.7142] | [+0.0364, +0.0531] beat the best single model |
| type:ARC | ARC of lr, xgb, mlp | 0.9950 | 0.7114 | [0.6964, 0.7261] | [+0.0486, +0.0661] beat the best single model |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.9952 | 0.6989 | [0.6844, 0.7145] | [+0.0367, +0.0533] beat the best single model |
| type:WRCDS | WRCDS of lr, xgb, mlp | 0.9951 | 0.7058 | [0.6908, 0.7211] | [+0.0431, +0.0603] beat the best single model |
| type:WSCP | WSCP of lr, xgb, mlp | 0.9952 | 0.6986 | [0.6839, 0.7142] | [+0.0364, +0.0531] beat the best single model |
| type:WRCP | WRCP of lr, xgb, mlp | 0.9950 | 0.7042 | [0.6892, 0.7192] | [+0.0417, +0.0589] beat the best single model |
| k2 | ASC of xgb, mlp | 0.9950 | 0.6706 | [0.6553, 0.6875] | [+0.0081, +0.0250] beat the best single model |
| k3 | ASC of lr, xgb, mlp | 0.9952 | 0.6986 | [0.6839, 0.7142] | [+0.0364, +0.0531] beat the best single model |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.9951 | 0.6897 | [0.6755, 0.7056] | [+0.0258, +0.0450] beat the best single model |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9946 | 0.6883 | [0.6733, 0.7039] | [+0.0244, +0.0433] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9931 | 0.9931 | 0.7319 | 0.7319 | yes | A | 83.9 |
| nearest neighbours | neighbours | 0.9886 | 0.9886 | 0.6111 | 0.6111 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9882 | 0.9882 | 0.6139 | 0.6139 | yes | C | 17.0 |
| XGBoost | boosted trees | 0.9935 | 0.9935 | 0.6139 | 0.6139 | yes | D | 38.0 |
| neural network (MLP) | neural network | 0.9941 | 0.9941 | 0.6542 | 0.6542 | yes | E | 11.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.6562 | ASC of lr+xgb+mlp: 0.6957 | [+0.0314, +0.0482] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.3210 | ASC | +0.0156 |
| CE | svm, mlp | 0.3192 | WRCDS | +0.0089 |
| BC | knn, svm | 0.3176 | ASC | +0.0319 |
| AC | lr, svm | 0.3049 | WRCDS | +0.0067 |
| AD | lr, xgb | 0.0552 | ASC | -0.0231 |
| BD | knn, xgb | 0.0525 | WSCP | +0.0256 |
| AE | lr, mlp | 0.0489 | ASC | -0.0344 |
| BE | knn, mlp | 0.0476 | WRCDS | +0.0217 |
| AB | lr, knn | 0.0299 | WRCDS | -0.0264 |
| DE | xgb, mlp | 0.0076 | ASC | +0.0164 |

## Notes

- The concentration (the second number on each line, when present) is not used.
- Time-ordered split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# FIN-15: Istanbul Stock Exchange daily returns

Run 2026-12-13 05:40 (0.0 min). 535 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Akbilgic O., Bozdogan H., Balaban M.E. (2014). A novel hybrid RBF neural networks model as a forecaster. Statistics and Computing 24(3), 365-375

## What was done, in order

1. **Split.** Time order kept, the first 80% of the days for training and the last 20% for testing: 428 training items and 107 test items (9 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.0169; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (rank form): training 0.0163, test **0.0130**.
- CFA's choice (chosen on training): **ARC of AE** (ridge regression, neural network (MLP)): training 0.0163, test **0.0125**.
- No skill on the test part (the training mean): 0.0131.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0001, +0.0007]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.0124 (ridge regression), best combination 0.0125 (ARC of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of ridge+mlp, test 0.0125; difference [+0.0001, +0.0007]: beat the best single model.

On the test part, 153 of 156 combinations score better than the best single model, and 37 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 25 of 26 | 26 of 26 |
| Diversity strength | 25 of 26 | 26 of 26 |
| Performance | 25 of 26 | 26 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Akbilgic et al. 2014: a hybrid RBF network (regression trees and ridge regression inside) forecasts the ISE-100 and its daily direction; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.0130 |
| Ours: CFA's choice, chosen on training (test part) | 0.0125 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of mlp | 0.0163 | 0.0130 | [0.0110, 0.0148] | - |
| cfa | ARC of ridge, mlp | 0.0163 | 0.0125 | [0.0106, 0.0144] | [+0.0001, +0.0007] beat the best single model |
| type:ASC | ASC of ridge, mlp | 0.0163 | 0.0127 | [0.0107, 0.0145] | [+0.0001, +0.0004] beat the best single model |
| type:ARC | ARC of ridge, mlp | 0.0163 | 0.0125 | [0.0106, 0.0144] | [+0.0001, +0.0007] beat the best single model |
| type:WSCDS | WSCDS of ridge, svr, mlp | 0.0164 | 0.0126 | [0.0106, 0.0144] | [+0.0001, +0.0006] beat the best single model |
| type:WRCDS | WRCDS of ridge, mlp | 0.0163 | 0.0127 | [0.0107, 0.0145] | [+0.0001, +0.0004] beat the best single model |
| type:WSCP | WSCP of ridge, mlp | 0.0163 | 0.0127 | [0.0107, 0.0145] | [+0.0001, +0.0004] beat the best single model |
| type:WRCP | WRCP of ridge, mlp | 0.0163 | 0.0125 | [0.0106, 0.0144] | [+0.0001, +0.0007] beat the best single model |
| k2 | ARC of ridge, mlp | 0.0163 | 0.0125 | [0.0106, 0.0144] | [+0.0001, +0.0007] beat the best single model |
| k3 | ARC of ridge, xgb, mlp | 0.0163 | 0.0126 | [0.0107, 0.0143] | [-0.0000, +0.0008] no gain shown |
| k4 | WSCDS of ridge, svr, xgb, mlp | 0.0164 | 0.0126 | [0.0107, 0.0143] | [+0.0001, +0.0006] beat the best single model |
| k5 | WSCDS of ridge, knn, svr, xgb, mlp | 0.0164 | 0.0127 | [0.0108, 0.0144] | [-0.0000, +0.0006] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.0165 | 0.0164 | 0.0125 | 0.0124 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.0166 | 0.0167 | 0.0130 | 0.0130 | yes | B | 0.2 |
| SVR (RBF kernel) | kernel | 0.0166 | 0.0166 | 0.0128 | 0.0128 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.0167 | 0.0167 | 0.0129 | 0.0129 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.0164 | 0.0163 | 0.0130 | 0.0130 | yes | E | 1.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | ridge (ARC): 0.0095 | WRCP of ridge+mlp: 0.0096 | [-0.0003, +0.0001] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.1955 | ARC | -0.0001 |
| AB | ridge, knn | 0.1907 | WSCDS | -0.0002 |
| AE | ridge, mlp | 0.1601 | ARC | -0.0002 |
| AC | ridge, svr | 0.1562 | WSCDS | -0.0001 |
| DE | xgb, mlp | 0.0458 | WRCDS | +0.0001 |
| BC | knn, svr | 0.0439 | WSCP | -0.0000 |
| CD | svr, xgb | 0.0410 | WSCP | -0.0000 |
| BE | knn, mlp | 0.0342 | WRCDS | +0.0000 |
| BD | knn, xgb | 0.0313 | WSCP | -0.0000 |
| CE | svr, mlp | 0.0274 | WSCP | -0.0001 |

## Notes

- The paper is behind Springer's paywall; its inputs and forecasting set-up could not be checked, so the task here is defined plainly: tomorrow's ISE-100 return from today's returns.
- Inside the training part the five folds are random, as in every project; only the test part is kept in time order.
- Daily returns are close to unpredictable; the chance level (the training mean) is the bar to watch. On the test part, predicting the training mean gives RMSE 0.0131. The best single model chosen on training (the neural network, 0.0130) is no better than that; ridge regression alone and CFA's choice (0.0125 each) are about 4% below it. So the verdict 'beat' is a win over a model without skill, not evidence that the returns can be forecast.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

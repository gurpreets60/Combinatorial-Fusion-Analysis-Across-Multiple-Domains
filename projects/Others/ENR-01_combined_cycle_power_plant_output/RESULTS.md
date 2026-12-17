# ENR-01: Combined-cycle power-plant output

Run 2026-12-13 04:52 (0.72 min). 9,568 rows. Measure: RMSE (lower is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Tüfekci P. (2014). Prediction of full load electrical power output of a base load operated combined cycle power plant using machine learning methods. International Journal of Electrical Power & Energy Systems 60, 126-140 (5x2 CV)

## What was done, in order

1. **Split.** One random split (seed 0): 7,654 training items and 1,914 test items (4 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 17.0565; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 17 of 45; 10 candidates; kept (the best performers of the candidates): A = SVR (RBF kernel), B = nearest neighbours, C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 3.2491, test **2.9608**.
- CFA's choice (chosen on training): **WSCP of DE** (extra trees, XGBoost): training 3.2721, test **3.0030**.
- No skill on the test part (the training mean): 17.1051.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0819, -0.0016]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 2.9608 (XGBoost), best combination 2.9965 (WSCP of CE).

On the test part, 0 of 342 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Tüfekci 2014, bagged REP trees (best of 15 methods), RMSE (MW), as quoted by later papers | 3.79 |
| Tüfekci 2014, bagged REP trees, MAE (MW): best single validation part, as quoted by later papers; mean of the validation parts 3.22 | 2.82 |
| Reproduced here: our random forest, 5x2 cross-validation (their set-up): MAE, RMSE | 2.5379, 3.5351 |
| Ours: best single, chosen on training (test part) | 2.9608 |
| Ours: CFA's choice, chosen on training (test part) | 3.0030 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 3.2491 | 2.9608 | [2.7765, 3.1758] | - |
| cfa | WSCP of et, xgb | 3.2721 | 3.0030 | [2.8154, 3.2292] | [-0.0819, -0.0016] worse than the best single model |
| type:ASC | ASC of et, xgb | 3.2755 | 3.0075 | [2.8198, 3.2344] | [-0.0876, -0.0048] worse than the best single model |
| type:ARC | ARC of et, xgb | 3.9008 | 3.6825 | [3.5059, 3.8774] | [-0.8219, -0.6226] worse than the best single model |
| type:WSCDS | WSCDS of et, xgb | 3.2795 | 3.0125 | [2.8251, 3.2392] | [-0.0939, -0.0082] worse than the best single model |
| type:WRCDS | WRCDS of et, xgb | 3.8980 | 3.6793 | [3.5039, 3.8728] | [-0.8175, -0.6191] worse than the best single model |
| type:WSCP | WSCP of et, xgb | 3.2721 | 3.0030 | [2.8154, 3.2292] | [-0.0819, -0.0016] worse than the best single model |
| type:WRCP | WRCP of et, xgb | 3.9036 | 3.6856 | [3.5086, 3.8809] | [-0.8256, -0.6256] worse than the best single model |
| k2 | WSCP of et, xgb | 3.2721 | 3.0030 | [2.8154, 3.2292] | [-0.0819, -0.0016] worse than the best single model |
| k3 | WSCP of rf, et, xgb | 3.3096 | 3.0357 | [2.8538, 3.2579] | [-0.1233, -0.0277] worse than the best single model |
| k4 | WSCP of knn, rf, et, xgb | 3.3631 | 3.0969 | [2.9151, 3.3257] | [-0.1898, -0.0822] worse than the best single model |
| k5 | WSCP of knn, rf, et, xgb, mlp | 3.4099 | 3.1570 | [2.9808, 3.3822] | [-0.2531, -0.1378] worse than the best single model |
| k6 | WSCP of svr, knn, rf, et, xgb, mlp | 3.4716 | 3.2228 | [3.0472, 3.4437] | [-0.3247, -0.1974] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 4.5795 | 4.9277 | 4.4299 | 4.7917 | yes |  | 0.0 |
| lasso | linear | 4.5795 | 4.9278 | 4.4299 | 4.7917 | yes |  | 0.1 |
| splines (additive) | additive | 4.2280 | 4.7782 | 4.0465 | 4.6567 | yes |  | 0.1 |
| SVR (RBF kernel) | kernel | 4.0549 | 4.6251 | 3.8839 | 4.5324 | yes | A | 4.9 |
| nearest neighbours | neighbours | 3.8704 | 4.4622 | 3.6253 | 4.3121 | yes | B | 0.3 |
| decision tree | single tree | 4.1457 | 4.6827 | 3.9572 | 4.5136 | yes |  | 0.1 |
| random forest | bagged trees | 3.4760 | 4.0863 | 3.1963 | 3.8474 | yes | C | 4.4 |
| extra trees | bagged trees | 3.4660 | 4.0610 | 3.2357 | 3.8583 | yes | D | 2.9 |
| XGBoost | boosted trees | 3.2491 | 3.8966 | 2.9608 | 3.6737 | yes | E | 1.1 |
| neural network (MLP) | neural network | 3.9127 | 4.5027 | 3.7573 | 4.3873 | yes | F | 28.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | knn, tree, rf, et, xgb, mlp | xgb (ASC): 2.1665 | WSCP of et+xgb: 2.1945 | [-0.0576, +0.0020] no gain shown |
| R2 | svr, knn, rf, et, xgb, mlp | xgb (ASC): 0.9700 | WSCP of et+xgb: 0.9691 | [-0.0018, -0.0001] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | svr, et | 0.0329 | WSCP | -0.1333 |
| AE | svr, xgb | 0.0314 | WSCP | -0.2644 |
| AC | svr, rf | 0.0301 | WSCP | -0.1657 |
| BD | knn, et | 0.0229 | WSCP | -0.0702 |
| BE | knn, xgb | 0.0214 | WSCP | -0.1788 |
| BC | knn, rf | 0.0199 | WSCP | -0.0831 |
| DF | et, mlp | 0.0177 | WSCP | -0.0960 |
| AF | svr, mlp | 0.0170 | WSCP | -0.0142 |
| EF | xgb, mlp | 0.0165 | WSCP | -0.2223 |
| CF | rf, mlp | 0.0158 | WSCP | -0.1243 |
| AB | svr, knn | 0.0115 | WSCP | -0.0100 |
| BF | knn, mlp | 0.0106 | WSCDS | +0.0392 |
| CD | rf, et | 0.0036 | WSCDS | +0.0150 |
| DE | et, xgb | 0.0026 | WSCP | -0.0423 |
| CE | rf, xgb | 0.0025 | WSCP | -0.0357 |

## Notes

- The paper is behind a paywall; its numbers are quoted from later papers (arXiv:1808.03216 gives MAE 2.82 for the best validation part and 3.22 on average; a 2025 study gives RMSE 3.79).
- 9,568 rows: one split, no extra splits (the rule is at most 5,000 rows).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

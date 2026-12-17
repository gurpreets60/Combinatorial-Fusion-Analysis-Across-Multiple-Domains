# MS-15: Customer value, step 2: spend if buying (log of 1 + pounds)

Run 2026-12-13 08:22 (0.08 min). 2,245 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Chen D., Sain S.L., Guo K. (2012). Data mining for the online retail industry: a case study of RFM model-based customer segmentation using data mining. Journal of Database Marketing & Customer Strategy Management 19(3), 197-208

## What was done, in order

1. **Split.** The project's split: the buyers among the test customers: 1,796 training items and 449 test items (18 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 1.1333; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.8481, test **0.9276**.
- CFA's choice (chosen on training): **WSCP of ACDE** (ridge regression, SVR (RBF kernel), XGBoost, neural network (MLP)): training 0.8437, test **0.9132**.
- No skill on the test part (the training mean): 1.1561.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0002, +0.0286]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9212 (XGBoost), best combination 0.9020 (WSCDS of BCD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+svr+xgb+mlp, test 0.9132; difference [-0.0002, +0.0286]: no gain shown.

On the test part, 101 of 156 combinations score better than the best single model, and 68 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 25 of 26 | 12 of 26 |
| Diversity strength | 23 of 26 | 6 of 26 |
| Performance | 25 of 26 | 10 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.8481 | 0.9276 | [0.7359, 1.1390] | - |
| cfa | WSCP of ridge, svr, xgb, mlp | 0.8437 | 0.9132 | [0.7297, 1.1148] | [-0.0002, +0.0286] no gain shown |
| type:ASC | ASC of ridge, svr, xgb, mlp | 0.8438 | 0.9129 | [0.7297, 1.1143] | [-0.0002, +0.0292] no gain shown |
| type:ARC | ARC of ridge, svr, xgb, mlp | 0.9062 | 0.9250 | [0.7671, 1.0938] | [-0.0514, +0.0579] no gain shown |
| type:WSCDS | WSCDS of ridge, svr, mlp | 0.8454 | 0.9265 | [0.7292, 1.1345] | [-0.0094, +0.0101] no gain shown |
| type:WRCDS | WRCDS of ridge, svr, xgb, mlp | 0.9060 | 0.9272 | [0.7673, 1.0991] | [-0.0532, +0.0555] no gain shown |
| type:WSCP | WSCP of ridge, svr, xgb, mlp | 0.8437 | 0.9132 | [0.7297, 1.1148] | [-0.0002, +0.0286] no gain shown |
| type:WRCP | WRCP of ridge, svr, xgb, mlp | 0.9062 | 0.9249 | [0.7673, 1.0935] | [-0.0512, +0.0579] no gain shown |
| k2 | WSCP of svr, mlp | 0.8480 | 0.9197 | [0.7332, 1.1215] | [-0.0060, +0.0207] no gain shown |
| k3 | WSCP of ridge, svr, mlp | 0.8447 | 0.9237 | [0.7304, 1.1321] | [-0.0063, +0.0124] no gain shown |
| k4 | WSCP of ridge, svr, xgb, mlp | 0.8437 | 0.9132 | [0.7297, 1.1148] | [-0.0002, +0.0286] no gain shown |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.8467 | 0.9097 | [0.7335, 1.1014] | [-0.0056, +0.0450] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.8671 | 0.9295 | 0.9549 | 0.9505 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8819 | 0.9542 | 0.9280 | 0.9642 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 0.8690 | 0.9163 | 0.9228 | 0.9367 | yes | C | 0.4 |
| XGBoost | boosted trees | 0.8933 | 0.9497 | 0.9212 | 0.9518 | yes | D | 2.4 |
| neural network (MLP) | neural network | 0.8481 | 0.9140 | 0.9276 | 0.9342 | yes | E | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | mlp (ASC): 0.6022 | WSCP of ridge+svr+xgb+mlp: 0.5910 | [+0.0008, +0.0222] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.3113 | WSCP | +0.0048 |
| BD | knn, xgb | 0.2238 | WSCP | +0.0142 |
| CD | svr, xgb | 0.2066 | WSCP | +0.0144 |
| DE | xgb, mlp | 0.1961 | WSCP | +0.0107 |
| AC | ridge, svr | 0.1242 | WSCDS | -0.0061 |
| AE | ridge, mlp | 0.1174 | WSCP | -0.0074 |
| AB | ridge, knn | 0.0979 | WSCDS | -0.0026 |
| CE | svr, mlp | 0.0395 | WSCP | +0.0031 |
| BC | knn, svr | 0.0344 | WSCDS | +0.0107 |
| BE | knn, mlp | 0.0324 | WSCP | +0.0103 |

## Notes

- Step 2 of MS-15 (the project's RESULTS.md is one folder up). Its inputs include step 1's score from CFA's choice: out of fold on the training part, from models refit on the whole training part on the test part.
- The answer is log(1 + the quarter's net spend in pounds); returns in the quarter are subtracted and a negative total is set to 0.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

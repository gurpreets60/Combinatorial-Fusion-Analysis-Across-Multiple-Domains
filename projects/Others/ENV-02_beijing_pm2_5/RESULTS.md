# ENV-02: Beijing PM2.5 from weather

Run 2026-12-13 07:23 (1.82 min). 41,757 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Liang X., Zou T., Guo B., Li S., Zhang H., Zhang S., Huang H., Chen S.X. (2015). Assessing Beijing's PM2.5 pollution: severity, weather impact, APEC and winter heating. Proceedings of the Royal Society A 471, 20150257

## What was done, in order

1. **Split.** Time-ordered: 2010-2013 for training, 2014 for testing: 33,096 training items and 8,661 test items (10 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 91.6575; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 52.5872, test **68.7219**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 50.9328, test **68.3525**.
- No skill on the test part (the training mean): 93.5327.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1577, +0.8864]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 68.7219 (XGBoost), best combination 66.9339 (WSCP of BCD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 68.3525; difference [-0.1577, +0.8864]: no gain shown.

On the test part, 40 of 156 combinations score better than the best single model, and 44 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 0 of 26 |
| Diversity strength | 10 of 26 | 0 of 26 |
| Performance | 17 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Liang et al. 2015 adjust PM2.5 for weather in a statistical analysis; no prediction error to compare | not comparable |
| Ours: best single, chosen on training (test part) | 68.7219 |
| Ours: CFA's choice, chosen on training (test part) | 68.3525 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 52.5872 | 68.7219 | [67.0617, 70.4956] | - |
| cfa | WSCDS of xgb, mlp | 50.9328 | 68.3525 | [66.6245, 70.1694] | [-0.1577, +0.8864] no gain shown |
| type:ASC | ASC of xgb, mlp | 50.9411 | 68.2509 | [66.5242, 70.0279] | [+0.0075, +0.9230] beat the best single model |
| type:ARC | ARC of knn, xgb, mlp | 59.8521 | 70.1927 | [68.5035, 71.9938] | [-2.7212, -0.2115] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 50.9328 | 68.3525 | [66.6245, 70.1694] | [-0.1577, +0.8864] no gain shown |
| type:WRCDS | WRCDS of knn, xgb, mlp | 59.8931 | 70.2008 | [68.5254, 72.0037] | [-2.7320, -0.2152] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 50.9415 | 68.2497 | [66.5230, 70.0262] | [+0.0093, +0.9233] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 59.9007 | 69.5882 | [67.9125, 71.3488] | [-2.0658, +0.3191] no gain shown |
| k2 | WSCDS of xgb, mlp | 50.9328 | 68.3525 | [66.6245, 70.1694] | [-0.1577, +0.8864] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 51.4993 | 67.6042 | [66.0282, 69.3364] | [+0.4040, +1.8766] beat the best single model |
| k4 | WSCP of knn, svr, xgb, mlp | 53.2229 | 66.9710 | [65.4453, 68.6039] | [+1.0830, +2.4791] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 55.5780 | 67.3222 | [65.7595, 68.9814] | [+0.5916, +2.2319] beat the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 77.9006 | 76.9648 | 81.3869 | 80.6020 | yes | A | 0.6 |
| nearest neighbours | neighbours | 60.1403 | 64.9408 | 73.9139 | 77.0717 | yes | B | 0.4 |
| SVR (RBF kernel) | kernel | 62.2909 | 66.0535 | 68.8242 | 69.9959 | yes | C | 60.8 |
| XGBoost | boosted trees | 52.5872 | 61.0839 | 68.7219 | 69.8142 | yes | D | 3.1 |
| neural network (MLP) | neural network | 52.7529 | 61.0684 | 70.7099 | 71.5590 | yes | E | 42.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | mlp (ASC): 47.9826 | WSCDS of xgb+mlp: 46.2678 | [+1.4120, +2.0002] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ridge, mlp | 0.4706 | WSCP | -1.0660 |
| AB | ridge, knn | 0.4287 | WSCP | -0.3564 |
| AD | ridge, xgb | 0.4113 | WSCP | -1.4053 |
| AC | ridge, svr | 0.3245 | WSCP | -2.5701 |
| CE | svr, mlp | 0.1492 | WSCP | +0.6706 |
| BC | knn, svr | 0.1051 | WSCP | +0.5661 |
| CD | svr, xgb | 0.0876 | WSCP | +1.2574 |
| DE | xgb, mlp | 0.0630 | WSCDS | +0.3694 |
| BE | knn, mlp | 0.0513 | WSCDS | +1.1778 |
| BD | knn, xgb | 0.0236 | WSCP | +0.7648 |

## Notes

- Without earlier PM2.5 readings this is the weather's share of the pollution, not a forecast.
- Time-ordered split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

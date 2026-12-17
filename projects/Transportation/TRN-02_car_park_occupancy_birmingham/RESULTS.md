# TRN-02: Car-park occupancy (Birmingham)

Run 2026-12-13 06:52 (0.9 min). 33,505 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Stolfi D.H., Alba E., Yao X. (2017). Predicting car park occupancy rates in smart cities. Smart Cities (Smart-CT 2017), Lecture Notes in Computer Science 10268, 107-117

## What was done, in order

1. **Split.** Time order kept: readings up to 05 December for training, the last 20% for testing: 26,804 training items and 6,701 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.2666; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = XGBoost, D = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.0204, test **0.0196**.
- CFA's choice (chosen on training): **WSCP of CD** (XGBoost, neural network (MLP)): training 0.0197, test **0.0187**.
- No skill on the test part (the training mean): 0.2738.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0006, +0.0012]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.0196 (neural network (MLP)), best combination 0.0187 (WSCP of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.0187; difference [+0.0006, +0.0012]: beat the best single model.

On the test part, 3 of 66 combinations score better than the best single model, and 4 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 11 | 0 of 11 |
| Diversity strength | 1 of 11 | 0 of 11 |
| Performance | 1 of 11 | 0 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Stolfi et al. 2017: occupancy forecasts per car park; no open copy of the numbers could be checked | not checked |
| Reproduced here: persistence (the next rate = the rate now) on the test part: RMSE | 0.0525 |
| Ours: best single, chosen on training (test part) | 0.0196 |
| Ours: CFA's choice, chosen on training (test part) | 0.0187 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.0204 | 0.0196 | [0.0189, 0.0204] | - |
| cfa | WSCP of xgb, mlp | 0.0197 | 0.0187 | [0.0181, 0.0195] | [+0.0006, +0.0012] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.0197 | 0.0187 | [0.0181, 0.0195] | [+0.0006, +0.0012] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.0259 | 0.0264 | [0.0258, 0.0271] | [-0.0074, -0.0061] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.0197 | 0.0188 | [0.0181, 0.0195] | [+0.0006, +0.0011] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.0259 | 0.0265 | [0.0259, 0.0272] | [-0.0075, -0.0062] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.0197 | 0.0187 | [0.0181, 0.0195] | [+0.0006, +0.0012] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.0259 | 0.0264 | [0.0258, 0.0271] | [-0.0074, -0.0061] worse than the best single model |
| k2 | WSCP of xgb, mlp | 0.0197 | 0.0187 | [0.0181, 0.0195] | [+0.0006, +0.0012] beat the best single model |
| k3 | WSCP of ridge, xgb, mlp | 0.0205 | 0.0197 | [0.0190, 0.0204] | [-0.0004, +0.0004] no gain shown |
| k4 | WSCP of ridge, knn, xgb, mlp | 0.0211 | 0.0212 | [0.0205, 0.0219] | [-0.0020, -0.0010] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.0305 | 0.0345 | 0.0308 | 0.0352 | yes | A | 1.0 |
| nearest neighbours | neighbours | 0.0367 | 0.0402 | 0.0461 | 0.0481 | yes | B | 0.4 |
| SVR (RBF kernel) | kernel | 0.0225 | 0.0279 | 0.0230 | 0.0291 | yes |  | 27.9 |
| XGBoost | boosted trees | 0.0204 | 0.0265 | 0.0197 | 0.0274 | yes | C | 3.3 |
| neural network (MLP) | neural network | 0.0204 | 0.0263 | 0.0196 | 0.0265 | yes | D | 19.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, xgb, mlp | xgb (ASC): 0.0138 | WSCP of xgb+mlp: 0.0129 | [+0.0008, +0.0010] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, mlp | 0.0602 | WSCP | -0.0016 |
| AB | ridge, knn | 0.0517 | WSCDS | +0.0004 |
| AC | ridge, xgb | 0.0458 | WSCP | -0.0017 |
| CD | xgb, mlp | 0.0347 | WSCP | +0.0009 |
| BD | knn, mlp | 0.0304 | WSCP | -0.0053 |
| BC | knn, xgb | 0.0076 | WSCP | -0.0048 |

## Notes

- Built here: one row per reading that has a next reading within 45 minutes on the same day.
- Some car parks report more cars than places (rates above 1); kept as recorded.
- Time-ordered split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

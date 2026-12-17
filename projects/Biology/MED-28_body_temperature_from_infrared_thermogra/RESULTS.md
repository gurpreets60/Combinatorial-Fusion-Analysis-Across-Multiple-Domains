# MED-28: Body temperature from infrared thermography

Run 2026-12-13 06:22 (0.72 min). 1,020 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wang Q., Zhou Y., Ghassemi P., McBride D., Casamento J.P., Pfefer T.J. (2022). Infrared thermography for measuring elevated body temperature: clinical accuracy, calibration, and evaluation. Sensors 22(1), 215

## What was done, in order

1. **Split.** One random split (seed 0): 816 training items and 204 test items (33 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.4957; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.2459, test **0.2874**.
- CFA's choice (chosen on training): **WSCP of ABDE** (ridge regression, nearest neighbours, XGBoost, neural network (MLP)): training 0.2404, test **0.2657**.
- No skill on the test part (the training mean): 0.5612.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0021, +0.0440]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.2580 (neural network (MLP)), best combination 0.2623 (ASC of DE).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0071** (sd 0.0126); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.97, p = 0.357: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+knn+xgb+mlp, test 0.2657; difference [+0.0021, +0.0440]: beat the best single model.

On the test part, 78 of 156 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 26 | 0 of 26 |
| Diversity strength | 26 of 26 | 0 of 26 |
| Performance | 26 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.2874 (xgb (ASC)) | mean 0.2543, range 0.2293 to 0.3017 |
| CFA's choice, test | 0.2657 (WSCP of ridge+knn+xgb+mlp) | mean 0.2472, range 0.2243 to 0.2916 |
| CFA minus best single | +0.0217, 95% CI [+0.0021, +0.0440] | mean +0.0071, sd 0.0126, range -0.0030 to +0.0376 |
| Verdict | beat the best single model | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.97, p = 0.357: no gain shown |

Between splits the best single model's test RMSE moved over 0.0724 and the difference over 0.0407 (one split's 95% interval is 0.0225 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.2874 | yes | WSCP of ridge+knn+xgb+mlp | 0.2657 | +0.0217 [+0.0021, +0.0440] | beat the best single model | 5 of 10 | 50% |
| 1 | mlp (ASC): 0.2749 | yes | WSCP of ridge+knn+xgb+mlp | 0.2372 | +0.0376 [+0.0134, +0.0611] | beat the best single model | 6 of 10 | 50% |
| 2 | mlp (ASC): 0.2397 | yes | WSCP of ridge+xgb+mlp | 0.2400 | -0.0003 [-0.0092, +0.0087] | no gain shown | 3 of 10 | 20% |
| 3 | mlp (ASC): 0.2541 | yes | WSCP of ridge+knn+xgb+mlp | 0.2509 | +0.0032 [-0.0048, +0.0117] | no gain shown | 6 of 10 | 22% |
| 4 | mlp (ASC): 0.2479 | yes | WSCP of ridge+knn+mlp | 0.2509 | -0.0030 [-0.0118, +0.0051] | no gain shown | 5 of 10 | 0% |
| 5 | mlp (ASC): 0.2361 | yes | WSCP of xgb+mlp | 0.2377 | -0.0016 [-0.0079, +0.0050] | no gain shown | 5 of 10 | 0% |
| 6 | mlp (ASC): 0.3017 | yes | WSCDS of xgb+mlp | 0.2916 | +0.0102 [+0.0020, +0.0187] | beat the best single model | 4 of 10 | 50% |
| 7 | mlp (ASC): 0.2382 | yes | WSCP of ridge+xgb+mlp | 0.2406 | -0.0024 [-0.0122, +0.0064] | no gain shown | 5 of 10 | 3% |
| 8 | mlp (ASC): 0.2293 | yes | WSCP of ridge+knn+xgb+mlp | 0.2243 | +0.0050 [-0.0026, +0.0122] | no gain shown | 4 of 10 | 29% |
| 9 | mlp (ASC): 0.2480 | no | WSCP of ridge+knn+xgb | 0.2385 | +0.0095 [-0.0024, +0.0226] | no gain shown | 2 of 10 | 50% |
| 10 | mlp (ASC): 0.2405 | yes | WSCP of ridge+knn+xgb+mlp | 0.2422 | -0.0017 [-0.0103, +0.0078] | no gain shown | 5 of 10 | 5% |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang et al. 2022, Table 5 (this camera, IRT-1): oral temperature from the whole-face maximum, ordinary least squares, root-mean-square difference on 40% of the people (°C) | 0.33 |
| ... their best, segmented linear regression | 0.29 |
| Reproduced here: our line on the whole-face maximum (T_Max1), 100 random 60/40 splits (their set-up): RMSE | RMSE 0.2736 (sd 0.0122) |
| Ours: best single, chosen on training (test part) | 0.2874 |
| Ours: CFA's choice, chosen on training (test part) | 0.2657 |
| Ours over 11 splits: best single, mean | 0.2543 |
| Ours over 11 splits: CFA's choice, mean | 0.2472 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.2459 | 0.2874 | [0.2411, 0.3473] | - |
| cfa | WSCP of ridge, knn, xgb, mlp | 0.2404 | 0.2657 | [0.2273, 0.3086] | [+0.0021, +0.0440] beat the best single model |
| type:ASC | ASC of ridge, knn, xgb, mlp | 0.2405 | 0.2657 | [0.2274, 0.3086] | [+0.0018, +0.0442] beat the best single model |
| type:ARC | ARC of ridge, knn, svr, xgb | 0.3520 | 0.4171 | [0.3115, 0.5246] | [-0.1969, -0.0579] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.2412 | 0.2648 | [0.2243, 0.3118] | [+0.0098, +0.0387] beat the best single model |
| type:WRCDS | WRCDS of ridge, knn, svr, xgb, mlp | 0.3529 | 0.4139 | [0.3086, 0.5218] | [-0.1939, -0.0533] worse than the best single model |
| type:WSCP | WSCP of ridge, knn, xgb, mlp | 0.2404 | 0.2657 | [0.2273, 0.3086] | [+0.0021, +0.0440] beat the best single model |
| type:WRCP | WRCP of ridge, knn, svr, xgb | 0.3520 | 0.4170 | [0.3115, 0.5245] | [-0.1968, -0.0577] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.2412 | 0.2648 | [0.2243, 0.3118] | [+0.0098, +0.0387] beat the best single model |
| k3 | WSCP of ridge, knn, xgb | 0.2409 | 0.2736 | [0.2332, 0.3200] | [-0.0047, +0.0332] no gain shown |
| k4 | WSCP of ridge, knn, xgb, mlp | 0.2404 | 0.2657 | [0.2273, 0.3086] | [+0.0021, +0.0440] beat the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.2415 | 0.2679 | [0.2275, 0.3133] | [-0.0007, +0.0415] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.2603 | 0.3570 | 0.2838 | 0.4229 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.2585 | 0.3689 | 0.2972 | 0.4349 | yes | B | 0.2 |
| SVR (RBF kernel) | kernel | 0.2607 | 0.3650 | 0.2885 | 0.4214 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.2459 | 0.3635 | 0.2874 | 0.4355 | yes | D | 2.4 |
| neural network (MLP) | neural network | 0.2529 | 0.3653 | 0.2580 | 0.4138 | yes | E | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.2089 | WSCDS of knn+xgb+mlp: 0.1981 | [+0.0002, +0.0221] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.1172 | WSCP | +0.0086 |
| AB | ridge, knn | 0.1149 | WSCP | +0.0074 |
| AE | ridge, mlp | 0.0905 | WSCP | -0.0053 |
| AC | ridge, svr | 0.0902 | WSCP | +0.0075 |
| CD | svr, xgb | 0.0399 | WSCDS | +0.0075 |
| DE | xgb, mlp | 0.0384 | WSCDS | -0.0067 |
| BD | knn, xgb | 0.0346 | WSCDS | +0.0054 |
| BE | knn, mlp | 0.0292 | WSCP | -0.0103 |
| BC | knn, svr | 0.0269 | WSCDS | +0.0021 |
| CE | svr, mlp | 0.0099 | WSCP | -0.0101 |

## Notes

- The paper averages several rounds of images per person and does not say in the text we read which oral thermometer mode it used as the reference; monitor mode is used here.
- 1,020 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

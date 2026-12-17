# MS-23: Supply chain: late-delivery risk, then shipping days (DataCo), step 2 of 2: real shipping days

Run 2026-12-13 08:19 (0.19 min). 180,519 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of machine learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer), whole groups on one side; the same items are test items in every step: 144,415 training items and 36,104 test items (33 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 1.3962; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = SVR (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (ridge regression) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **ridge regression** (score form): training 0.9801, test **0.9789**.
- CFA's choice (chosen on training): **WSCDS of AC** (ridge regression, XGBoost): training 0.9778, test **0.9783**.
- No skill on the test part (the training median): 1.3999.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0000, +0.0012]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9789 (ridge regression), best combination 0.9783 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of ridge+xgb, test 0.9780; difference [+0.0004, +0.0014]: beat the best single model.

On the test part, 3 of 66 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 11 | 0 of 11 |
| Diversity strength | 1 of 11 | 0 of 11 |
| Performance | 1 of 11 | 0 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Dwivedi et al. 2025: shipment duration, random forest 'accuracy' (a regression scored as accuracy, with distance, weather and carrier as inputs, which this data set does not have): not comparable | 0.81351 |
| Ours: best single, chosen on training (test part) | 0.9789 |
| Ours: CFA's choice, chosen on training (test part) | 0.9783 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of ridge | 0.9801 | 0.9789 | [0.9710, 0.9870] | - |
| cfa | WSCDS of ridge, xgb | 0.9778 | 0.9783 | [0.9703, 0.9867] | [-0.0000, +0.0012] no gain shown |
| type:ASC | ASC of ridge, xgb | 0.9781 | 0.9787 | [0.9707, 0.9871] | [-0.0004, +0.0009] no gain shown |
| type:ARC | ARC of ridge, svr, xgb, mlp | 1.1371 | 1.1322 | [1.1247, 1.1406] | [-0.1584, -0.1484] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb | 0.9778 | 0.9783 | [0.9703, 0.9867] | [-0.0000, +0.0012] no gain shown |
| type:WRCDS | WRCDS of ridge, svr, xgb, mlp | 1.1440 | 1.1395 | [1.1322, 1.1478] | [-0.1658, -0.1557] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb | 0.9781 | 0.9787 | [0.9706, 0.9871] | [-0.0004, +0.0009] no gain shown |
| type:WRCP | WRCP of ridge, svr, xgb, mlp | 1.1359 | 1.1311 | [1.1236, 1.1396] | [-0.1573, -0.1474] worse than the best single model |
| k2 | WSCDS of ridge, xgb | 0.9778 | 0.9783 | [0.9703, 0.9867] | [-0.0000, +0.0012] no gain shown |
| k3 | WSCDS of ridge, svr, xgb | 0.9804 | 0.9802 | [0.9722, 0.9885] | [-0.0019, -0.0007] worse than the best single model |
| k4 | WSCP of ridge, svr, xgb, mlp | 0.9865 | 0.9885 | [0.9806, 0.9968] | [-0.0108, -0.0084] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.9801 | 1.2444 | 0.9789 | 1.2284 | yes | A | 7.8 |
| nearest neighbours | neighbours | 1.0903 | 1.2340 | 1.0851 | 1.2366 | yes |  | 5.4 |
| SVR (RBF kernel) | kernel | 1.0014 | 1.2310 | 0.9993 | 1.2246 | yes | B | 95.2 |
| XGBoost | boosted trees | 0.9914 | 1.2216 | 0.9924 | 1.2286 | yes | C | 11.1 |
| neural network (MLP) | neural network | 1.1490 | 1.2274 | 1.1559 | 1.2256 | yes | D | 61.8 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, mlp | 0.3559 | WSCP | -0.0263 |
| BD | svr, mlp | 0.3164 | WSCP | -0.0210 |
| CD | xgb, mlp | 0.2112 | WSCP | -0.0341 |
| AC | ridge, xgb | 0.1475 | WSCDS | +0.0006 |
| BC | svr, xgb | 0.1075 | WSCP | +0.0041 |
| AB | ridge, svr | 0.0486 | WSCDS | -0.0034 |

## In the chain

Step 2 of 2. Scores passed on from earlier steps: 1_late score (CFA).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCDS of ridge+xgb | 0.9783 |
| best single passed on, best single here | ridge regression (ASC) | 0.9779 |

Difference (+ = the CFA chain better), 95% interval [-0.0010, +0.0001]: **no gain shown**.

## Notes

- Step 2 of a 2-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_late score (CFA). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Late means the real shipping days exceed the scheduled days (an input), so the two steps ask nearly the same question in two forms: a yes/no and a number of days.
- Left out because they are recorded after delivery and give the answer away: real shipping days (the step 2 answer), delivery status, shipping date, order status. Left out as names and codes: customer names, street, e-mail, password, zip codes, IDs.
- 180,519 rows: one split. The SVM and SVR are replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

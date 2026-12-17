# EDU-01: Final mathematics grade (without grades)

Run 2026-12-13 07:18 (0.32 min). 395 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cortez P., Silva A. (2008). Using data mining to predict secondary school student performance. Proceedings of the 5th Future Business Technology Conference (FUBUTEC 2008), 5-12

## What was done, in order

1. **Split.** One random split (seed 0): 316 training items and 79 test items (30 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 4.3881; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = neural network (MLP). The best single model (XGBoost) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 3.7929, test **4.6283**.
- CFA's choice (chosen on training): **ARC of AB** (ridge regression, neural network (MLP)): training 4.0839, test **4.9444**.
- No skill on the test part (the training mean): 5.2609.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.6442, +0.0441]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 4.6283 (XGBoost), best combination 4.8135 (WSCP of AB).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0471** (sd 0.1191); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.68, p = 0.513: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svr+xgb, test 4.7098; difference [-0.2799, +0.1504]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 4.6283 (xgb (ASC)) | mean 3.7852, range 3.0262 to 4.6283 |
| CFA's choice, test | 4.9444 (ARC of ridge+mlp) | mean 3.8323, range 2.9559 to 4.9444 |
| CFA minus best single | -0.3161, 95% CI [-0.6442, +0.0441] | mean -0.0471, sd 0.1191, range -0.3161 to +0.0781 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.68, p = 0.513: no gain shown |

Between splits the best single model's test RMSE moved over 1.6021 and the difference over 0.3941 (one split's 95% interval is 0.4180 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 4.6283 | no | ARC of ridge+mlp | 4.9444 | -0.3161 [-0.6442, +0.0441] | no gain shown | 1 of 10 | 0% |
| 1 | xgb (ASC): 3.1359 | yes | WSCDS of ridge+xgb | 3.1546 | -0.0186 [-0.2049, +0.1799] | no gain shown | 3 of 10 | 5% |
| 2 | xgb (ASC): 3.5823 | yes | WSCP of svr+xgb | 3.5963 | -0.0141 [-0.2131, +0.2079] | no gain shown | 3 of 10 | 0% |
| 3 | xgb (ASC): 4.0624 | yes | WSCDS of ridge+xgb | 4.0598 | +0.0026 [-0.2147, +0.2261] | no gain shown | 2 of 10 | 4% |
| 4 | xgb (ASC): 3.6566 | yes | WSCDS of ridge+xgb | 3.7011 | -0.0445 [-0.2238, +0.1466] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 4.4104 | yes | WSCP of ridge+xgb | 4.3344 | +0.0759 [-0.1493, +0.3055] | no gain shown | 8 of 10 | 74% |
| 6 | xgb (ASC): 3.6431 | yes | WSCDS of svr+xgb | 3.8225 | -0.1794 [-0.3780, +0.0322] | no gain shown | 4 of 10 | 0% |
| 7 | xgb (ASC): 3.9987 | yes | WSCP of ridge+xgb | 3.9207 | +0.0781 [-0.0789, +0.2415] | no gain shown | 5 of 10 | 45% |
| 8 | xgb (ASC): 4.1007 | yes | WSCP of xgb+mlp | 4.1854 | -0.0846 [-0.2603, +0.0899] | no gain shown | 4 of 10 | 1% |
| 9 | xgb (ASC): 3.0262 | yes | WSCP of ridge+xgb | 2.9559 | +0.0704 [-0.1180, +0.2483] | no gain shown | 9 of 10 | 15% |
| 10 | xgb (ASC): 3.3925 | yes | WSCDS of ridge+xgb | 3.4807 | -0.0882 [-0.2903, +0.1005] | no gain shown | 8 of 10 | 2% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cortez & Silva 2008: RMSE of random forests and others for set-ups A-C; the paper's server did not answer, so the numbers were not checked | not checked |
| Ours: best single, chosen on training (test part) | 4.6283 |
| Ours: CFA's choice, chosen on training (test part) | 4.9444 |
| Ours over 11 splits: best single, mean | 3.7852 |
| Ours over 11 splits: CFA's choice, mean | 3.8323 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 3.7929 | 4.6283 | [3.8893, 5.4499] | - |
| cfa | ARC of ridge, mlp | 4.0839 | 4.9444 | [4.1491, 5.7256] | [-0.6442, +0.0441] no gain shown |
| type:ASC | ASC of ridge, mlp | 4.1019 | 4.8139 | [4.0344, 5.6286] | [-0.5001, +0.1266] no gain shown |
| type:ARC | ARC of ridge, mlp | 4.0839 | 4.9444 | [4.1491, 5.7256] | [-0.6442, +0.0441] no gain shown |
| type:WSCDS | WSCDS of ridge, mlp | 4.1019 | 4.8139 | [4.0344, 5.6286] | [-0.5001, +0.1266] no gain shown |
| type:WRCDS | WRCDS of ridge, mlp | 4.0839 | 4.9444 | [4.1491, 5.7256] | [-0.6442, +0.0441] no gain shown |
| type:WSCP | WSCP of ridge, mlp | 4.1017 | 4.8135 | [4.0340, 5.6278] | [-0.4993, +0.1268] no gain shown |
| type:WRCP | WRCP of ridge, mlp | 4.0842 | 4.9447 | [4.1497, 5.7258] | [-0.6447, +0.0434] no gain shown |
| k2 | ARC of ridge, mlp | 4.0839 | 4.9444 | [4.1491, 5.7256] | [-0.6442, +0.0441] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 4.1087 | 4.0814 | 4.7855 | 4.9146 | yes | A | 0.1 |
| nearest neighbours | neighbours | 4.1337 | 4.1612 | 5.0338 | 5.0759 | yes |  | 0.0 |
| SVR (RBF kernel) | kernel | 3.9659 | 4.0107 | 4.9111 | 4.9313 | yes |  | 0.0 |
| XGBoost | boosted trees | 3.7929 | 3.9465 | 4.6283 | 4.8084 | yes |  | 0.8 |
| neural network (MLP) | neural network | 4.1735 | 4.1449 | 4.8922 | 4.9931 | yes | B | 0.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, mlp | xgb (ASC): 3.6104 | ARC of ridge+mlp: 3.8518 | [-0.6019, +0.1062] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, mlp | 0.1775 | ARC | -0.0298 |

## Notes

- 38 students have G3 = 0 (they dropped out or missed the exam); kept, as in the paper.
- 395 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

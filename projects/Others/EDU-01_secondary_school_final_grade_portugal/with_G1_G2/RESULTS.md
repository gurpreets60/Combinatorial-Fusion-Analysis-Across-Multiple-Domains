# EDU-01: Final mathematics grade (with G1 G2)

Run 2026-12-13 07:17 (0.35 min). 395 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cortez P., Silva A. (2008). Using data mining to predict secondary school student performance. Proceedings of the 5th Future Business Technology Conference (FUBUTEC 2008), 5-12

## What was done, in order

1. **Split.** One random split (seed 0): 316 training items and 79 test items (32 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 4.3881; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 1.6183, test **1.8484**.
- CFA's choice (chosen on training): **WSCP of AD** (ridge regression, XGBoost): training 1.6310, test **1.9353**.
- No skill on the test part (the training mean): 5.2609.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.2583, +0.0731]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.8484 (XGBoost), best combination 1.9353 (WSCP of AD).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0121** (sd 0.1464); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.14, p = 0.890: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+xgb, test 1.9353; difference [-0.2583, +0.0731]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 5 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 1.8484 (xgb (ASC)) | mean 1.7173, range 1.3206 to 2.1285 |
| CFA's choice, test | 1.9353 (WSCP of ridge+xgb) | mean 1.7052, range 1.4321 to 2.0491 |
| CFA minus best single | -0.0869, 95% CI [-0.2583, +0.0731] | mean +0.0121, sd 0.1464, range -0.3579 to +0.2027 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 9, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.14, p = 0.890: no gain shown |

Between splits the best single model's test RMSE moved over 0.8080 and the difference over 0.5606 (one split's 95% interval is 0.4077 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 1.8484 | yes | WSCP of ridge+xgb | 1.9353 | -0.0869 [-0.2583, +0.0731] | no gain shown | 4 of 10 | 0% |
| 1 | xgb (ASC): 1.4152 | yes | WSCDS of ridge+xgb | 1.4321 | -0.0169 [-0.1754, +0.1272] | no gain shown | 5 of 10 | 0% |
| 2 | xgb (ASC): 1.5243 | yes | WSCP of ridge+xgb | 1.5069 | +0.0174 [-0.1991, +0.2213] | no gain shown | 9 of 10 | 4% |
| 3 | xgb (ASC): 1.6598 | yes | WSCDS of ridge+xgb | 1.6368 | +0.0230 [-0.2304, +0.2727] | no gain shown | 4 of 10 | 1% |
| 4 | xgb (ASC): 1.6533 | yes | WSCP of ridge+xgb | 1.5107 | +0.1426 [-0.0317, +0.3148] | no gain shown | 2 of 10 | 29% |
| 5 | xgb (ASC): 1.9682 | yes | WSCP of ridge+xgb | 1.9681 | +0.0000 [-0.2326, +0.2092] | no gain shown | 7 of 10 | 1% |
| 6 | xgb (ASC): 1.8765 | yes | WSCP of ridge+xgb | 1.8501 | +0.0263 [-0.1980, +0.1805] | no gain shown | 3 of 10 | 6% |
| 7 | xgb (ASC): 1.7548 | yes | WSCP of ridge+xgb | 1.5521 | +0.2027 [+0.0183, +0.4091] | beat the best single model | 2 of 10 | 58% |
| 8 | xgb (ASC): 1.3206 | no | WSCP of ridge+svr | 1.6784 | -0.3579 [-0.6079, -0.0898] | worse than the best single model | 2 of 10 | 0% |
| 9 | xgb (ASC): 1.7411 | yes | WSCP of xgb+mlp | 1.6373 | +0.1038 [-0.1460, +0.2984] | no gain shown | 3 of 10 | 55% |
| 10 | xgb (ASC): 2.1285 | yes | WSCP of xgb+mlp | 2.0491 | +0.0794 [-0.1426, +0.2651] | no gain shown | 1 of 10 | 50% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cortez & Silva 2008: RMSE of random forests and others for set-ups A-C; the paper's server did not answer, so the numbers were not checked | not checked |
| Ours: best single, chosen on training (test part) | 1.8484 |
| Ours: CFA's choice, chosen on training (test part) | 1.9353 |
| Ours over 11 splits: best single, mean | 1.7173 |
| Ours over 11 splits: CFA's choice, mean | 1.7052 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 1.6183 | 1.8484 | [1.2671, 2.4496] | - |
| cfa | WSCP of ridge, xgb | 1.6310 | 1.9353 | [1.3329, 2.5327] | [-0.2583, +0.0731] no gain shown |
| type:ASC | ASC of ridge, xgb | 1.6446 | 1.9564 | [1.3443, 2.5554] | [-0.2988, +0.0737] no gain shown |
| type:ARC | ARC of ridge, xgb | 1.9664 | 2.2264 | [1.7464, 2.6617] | [-0.7514, -0.0788] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb | 1.6369 | 1.9446 | [1.3428, 2.5441] | [-0.2761, +0.0735] no gain shown |
| type:WRCDS | WRCDS of svr, xgb | 1.9572 | 2.3186 | [1.8087, 2.7622] | [-0.8347, -0.1376] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb | 1.6310 | 1.9353 | [1.3329, 2.5327] | [-0.2583, +0.0731] no gain shown |
| type:WRCP | WRCP of ridge, xgb | 1.9775 | 2.2385 | [1.7552, 2.6777] | [-0.7650, -0.0833] worse than the best single model |
| k2 | WSCP of ridge, xgb | 1.6310 | 1.9353 | [1.3329, 2.5327] | [-0.2583, +0.0731] no gain shown |
| k3 | WSCP of ridge, xgb, mlp | 1.6860 | 2.0291 | [1.4303, 2.6197] | [-0.4326, +0.0328] no gain shown |
| k4 | WSCP of ridge, svr, xgb, mlp | 1.7284 | 2.1177 | [1.4722, 2.7082] | [-0.5666, -0.0018] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 1.7684 | 2.1523 | [1.4852, 2.7499] | [-0.6130, -0.0217] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 1.9379 | 2.1432 | 2.3207 | 2.4191 | yes | A | 0.0 |
| nearest neighbours | neighbours | 2.4732 | 2.5710 | 2.8707 | 2.9641 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 2.0011 | 2.1537 | 2.6392 | 2.6765 | yes | C | 0.0 |
| XGBoost | boosted trees | 1.6183 | 1.9187 | 1.8484 | 2.1731 | yes | D | 0.7 |
| neural network (MLP) | neural network | 2.0367 | 2.2418 | 2.4672 | 2.5543 | yes | E | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | xgb (ASC): 1.1507 | WSCP of ridge+xgb: 1.2393 | [-0.2009, +0.0247] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svr | 0.0508 | WSCP | +0.0372 |
| CD | svr, xgb | 0.0401 | WSCP | -0.2165 |
| AC | ridge, svr | 0.0393 | WSCP | -0.0570 |
| CE | svr, mlp | 0.0306 | WSCP | +0.0055 |
| BD | knn, xgb | 0.0295 | WSCP | -0.1550 |
| BE | knn, mlp | 0.0281 | WSCP | -0.0145 |
| AD | ridge, xgb | 0.0275 | WSCP | -0.0869 |
| AB | ridge, knn | 0.0241 | WSCP | -0.0524 |
| DE | xgb, mlp | 0.0216 | WSCP | -0.1077 |
| AE | ridge, mlp | 0.0167 | WSCDS | -0.0231 |

## Notes

- 38 students have G3 = 0 (they dropped out or missed the exam); kept, as in the paper.
- 395 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

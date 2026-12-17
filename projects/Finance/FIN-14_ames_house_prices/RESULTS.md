# FIN-14: Ames house prices

Run 2026-12-13 05:37 (1.35 min). 2,925 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: De Cock D. (2011). Ames, Iowa: alternative to the Boston housing data as an end of semester regression project. Journal of Statistics Education 19(3)

## What was done, in order

1. **Split.** One random split (seed 0): 2,340 training items and 585 test items (79 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 0.4093; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = SVR (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (ridge regression) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **ridge regression** (score form): training 0.1190, test **0.0982**.
- CFA's choice (chosen on training): **WSCP of ACD** (ridge regression, XGBoost, neural network (MLP)): training 0.1147, test **0.0937**.
- No skill on the test part (the training mean): 0.3923.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0015, +0.0074]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.0982 (ridge regression), best combination 0.0930 (WSCDS of ABCD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0035** (sd 0.0013); corrected resampled t-test (Nadeau & Bengio 2003): t = 4.73, p = 0.001: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+xgb+mlp, test 0.0937; difference [+0.0015, +0.0074]: beat the best single model.

On the test part, 33 of 66 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 0 of 11 |
| Diversity strength | 11 of 11 | 0 of 11 |
| Performance | 11 of 11 | 0 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.0982 (ridge (ASC)) | mean 0.1133, range 0.0982 to 0.1338 |
| CFA's choice, test | 0.0937 (WSCP of ridge+xgb+mlp) | mean 0.1098, range 0.0937 to 0.1320 |
| CFA minus best single | +0.0045, 95% CI [+0.0015, +0.0074] | mean +0.0035, sd 0.0013, range +0.0012 to +0.0056 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 7, no gain shown: 4, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 4.73, p = 0.001: beat the best single model |

Between splits the best single model's test RMSE moved over 0.0356 and the difference over 0.0044 (one split's 95% interval is 0.0070 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | ridge (ASC): 0.0982 | yes | WSCP of ridge+xgb+mlp | 0.0937 | +0.0045 [+0.0015, +0.0074] | beat the best single model | 3 of 10 | 50% |
| 1 | ridge (ASC): 0.1332 | yes | WSCDS of ridge+svr+mlp | 0.1320 | +0.0012 [-0.0019, +0.0044] | no gain shown | 3 of 10 | 9% |
| 2 | ridge (ASC): 0.0990 | yes | ASC of ridge+xgb+mlp | 0.0944 | +0.0045 [+0.0011, +0.0083] | beat the best single model | 4 of 10 | 26% |
| 3 | ridge (ASC): 0.1065 | yes | WSCP of ridge+xgb+mlp | 0.1032 | +0.0033 [+0.0001, +0.0074] | beat the best single model | 7 of 10 | 22% |
| 4 | ridge (ASC): 0.1054 | yes | WSCDS of ridge+xgb+mlp | 0.1036 | +0.0019 [-0.0018, +0.0058] | no gain shown | 6 of 10 | 13% |
| 5 | ridge (ASC): 0.1035 | yes | WSCDS of ridge+xgb+mlp | 0.1004 | +0.0031 [-0.0002, +0.0066] | no gain shown | 5 of 10 | 12% |
| 6 | ridge (ASC): 0.1208 | yes | WSCDS of ridge+xgb+mlp | 0.1153 | +0.0056 [+0.0024, +0.0088] | beat the best single model | 5 of 10 | 28% |
| 7 | ridge (ASC): 0.1338 | yes | WSCP of ridge+xgb+mlp | 0.1290 | +0.0048 [+0.0005, +0.0094] | beat the best single model | 5 of 10 | 19% |
| 8 | ridge (ASC): 0.1091 | yes | WSCDS of ridge+xgb+mlp | 0.1053 | +0.0039 [+0.0007, +0.0072] | beat the best single model | 4 of 10 | 26% |
| 9 | ridge (ASC): 0.1069 | yes | WSCDS of ridge+xgb+mlp | 0.1036 | +0.0032 [+0.0012, +0.0056] | beat the best single model | 3 of 10 | 33% |
| 10 | mlp (ASC): 0.1300 | yes | WSCP of ridge+xgb+mlp | 0.1269 | +0.0031 [-0.0014, +0.0087] | no gain shown | 5 of 10 | 20% |

## Beside the paper's numbers

| | Value |
|---|---|
| De Cock 2011: a teaching data set; the paper reports no model's error to compare with | none given |
| Ours: best single, chosen on training (test part) | 0.0982 |
| Ours: CFA's choice, chosen on training (test part) | 0.0937 |
| Ours over 11 splits: best single, mean | 0.1133 |
| Ours over 11 splits: CFA's choice, mean | 0.1098 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of ridge | 0.1190 | 0.0982 | [0.0870, 0.1103] | - |
| cfa | WSCP of ridge, xgb, mlp | 0.1147 | 0.0937 | [0.0826, 0.1064] | [+0.0015, +0.0074] beat the best single model |
| type:ASC | ASC of ridge, xgb, mlp | 0.1147 | 0.0937 | [0.0826, 0.1064] | [+0.0014, +0.0074] beat the best single model |
| type:ARC | ARC of ridge, xgb, mlp | 0.1561 | 0.1317 | [0.1189, 0.1457] | [-0.0432, -0.0245] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb, mlp | 0.1147 | 0.0937 | [0.0826, 0.1063] | [+0.0017, +0.0072] beat the best single model |
| type:WRCDS | WRCDS of ridge, xgb, mlp | 0.1561 | 0.1317 | [0.1188, 0.1458] | [-0.0432, -0.0245] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb, mlp | 0.1147 | 0.0937 | [0.0826, 0.1064] | [+0.0015, +0.0074] beat the best single model |
| type:WRCP | WRCP of ridge, xgb, mlp | 0.1561 | 0.1317 | [0.1189, 0.1457] | [-0.0432, -0.0245] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.1159 | 0.0952 | [0.0846, 0.1077] | [-0.0015, +0.0070] no gain shown |
| k3 | WSCP of ridge, xgb, mlp | 0.1147 | 0.0937 | [0.0826, 0.1064] | [+0.0015, +0.0074] beat the best single model |
| k4 | WSCDS of ridge, svr, xgb, mlp | 0.1152 | 0.0930 | [0.0821, 0.1055] | [+0.0021, +0.0084] beat the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.1190 | 0.1592 | 0.0982 | 0.1347 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.1620 | 0.1860 | 0.1332 | 0.1569 | yes |  | 0.2 |
| SVR (RBF kernel) | kernel | 0.1308 | 0.1636 | 0.1042 | 0.1342 | yes | B | 1.4 |
| XGBoost | boosted trees | 0.1238 | 0.1619 | 0.1035 | 0.1389 | yes | C | 2.6 |
| neural network (MLP) | neural network | 0.1191 | 0.1592 | 0.0983 | 0.1331 | yes | D | 3.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, svr, xgb, mlp | ridge (ASC): 0.9374 | WSCP of ridge+xgb+mlp: 0.9429 | [+0.0017, +0.0094] beat the best single model |
| MAE | ridge, svr, xgb, mlp | mlp (ASC): 0.0690 | WSCP of ridge+svr+xgb+mlp: 0.0654 | [+0.0011, +0.0061] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, mlp | 0.0569 | ASC | +0.0026 |
| AC | ridge, xgb | 0.0546 | WSCDS | +0.0032 |
| BD | svr, mlp | 0.0412 | WSCDS | +0.0024 |
| BC | svr, xgb | 0.0370 | WSCP | +0.0061 |
| AB | ridge, svr | 0.0199 | WSCDS | +0.0029 |
| CD | xgb, mlp | 0.0100 | WSCDS | +0.0031 |

## Notes

- The paper recommends removing the five houses above 4,000 square feet (three partial sales and two unusual sales); they are removed here.
- Text columns (zoning, neighbourhood, quality grades and the like) are one-hot encoded for levels seen in at least 1% of the training rows; missing values in them mean 'none' (no alley, no pool, ...) and become their own level.
- 2,925 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# MS-29: HIV treatment effect, outcome model for the other three regimens

Run 2026-12-13 08:26 (0.05 min). 1,607 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Hammer S.M., Katzenstein D.A., Hughes M.D., Gundacker H., Schooley R.T., Haubrich R.H., Henry W.K., Lederman M.M., Phair J.P., Niu M., Hirsch M.S., Merigan T.C. (1996). A trial comparing nucleoside monotherapy with combination therapy in HIV-infected adults with CD4 cell counts from 200 to 500 per cubic millimeter. New England Journal of Medicine 335(15), 1081-1090

## What was done, in order

1. **Split.** The project's split (seed 0, stratified by arm): this arm's patients in its test part: 1,285 training items and 322 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 147.2998; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (ridge regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **ridge regression** (rank form): training 115.5041, test **120.4435**.
- CFA's choice (chosen on training): **WRCP of AE** (ridge regression, neural network (MLP)): training 115.1197, test **120.7508**.
- No skill on the test part (the training mean): 145.9811.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-1.2835, +0.7916]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 118.2149 (ridge regression), best combination 118.7956 (WSCDS of AE).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.2174** (sd 1.3677); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.27, p = 0.791: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCP of ridge+mlp, test 120.7508; difference [-1.2835, +0.7916]: no gain shown.

On the test part, 18 of 156 combinations score better than the best single model, and 30 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 5 of 26 | 0 of 26 |
| Diversity strength | 6 of 26 | 0 of 26 |
| Performance | 7 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 120.4435 (ridge (ARC)) | mean 119.1050, range 110.4255 to 125.3289 |
| CFA's choice, test | 120.7508 (WRCP of ridge+mlp) | mean 119.3223, range 110.8573 to 125.4485 |
| CFA minus best single | -0.3073, 95% CI [-1.2835, +0.7916] | mean -0.2174, sd 1.3677, range -1.9248 to +3.1876 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.27, p = 0.791: no gain shown |

Between splits the best single model's test RMSE moved over 14.9034 and the difference over 5.1124 (one split's 95% interval is 3.2435 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | ridge (ARC): 120.4435 | yes | WRCP of ridge+mlp | 120.7508 | -0.3073 [-1.2835, +0.7916] | no gain shown | 5 of 10 | 12% |
| 1 | ridge (ARC): 125.3289 | yes | WRCDS of ridge+mlp | 125.4485 | -0.1196 [-1.2354, +1.0266] | no gain shown | 7 of 10 | 2% |
| 2 | ridge (ARC): 118.3438 | no | WSCP of svr+mlp | 119.3939 | -1.0501 [-3.5510, +1.4697] | no gain shown | 2 of 10 | 0% |
| 3 | ridge (ARC): 119.9646 | yes | ARC of ridge+mlp | 119.4602 | +0.5044 [-0.6377, +1.5901] | no gain shown | 5 of 10 | 2% |
| 4 | ridge (ASC): 118.8447 | yes | WSCP of ridge+mlp | 118.8146 | +0.0300 [-0.9274, +0.9638] | no gain shown | 7 of 10 | 82% |
| 5 | ridge (ARC): 119.2163 | no | WRCDS of svr+mlp | 121.1411 | -1.9248 [-4.1388, +0.4791] | no gain shown | 2 of 10 | 0% |
| 6 | ridge (ARC): 119.7388 | yes | WRCDS of ridge+svr+mlp | 120.3704 | -0.6316 [-1.9855, +0.6932] | no gain shown | 5 of 10 | 4% |
| 7 | ridge (ARC): 110.4255 | yes | WRCDS of ridge+mlp | 110.8573 | -0.4317 [-1.5948, +0.7762] | no gain shown | 5 of 10 | 4% |
| 8 | ridge (ARC): 119.9129 | no | WSCDS of xgb+mlp | 121.7244 | -1.8115 [-4.6452, +0.8317] | no gain shown | 2 of 10 | 0% |
| 9 | ridge (ARC): 117.7441 | yes | WRCDS of ridge+svr | 117.5808 | +0.1634 [-1.4013, +1.6809] | no gain shown | 3 of 10 | 9% |
| 10 | ridge (ASC): 120.1912 | yes | WRCDS of ridge+mlp | 117.0036 | +3.1876 [+1.2100, +5.1850] | beat the best single model | 6 of 10 | 71% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of ridge | 115.5041 | 120.4435 | [103.8637, 141.6152] | - |
| cfa | WRCP of ridge, mlp | 115.1197 | 120.7508 | [104.1878, 142.1576] | [-1.2835, +0.7916] no gain shown |
| type:ASC | ASC of ridge, mlp | 115.6953 | 118.9235 | [102.4373, 139.2652] | [-1.7407, +5.1672] no gain shown |
| type:ARC | ARC of ridge, mlp | 115.1200 | 120.7528 | [104.1903, 142.1611] | [-1.2890, +0.7932] no gain shown |
| type:WSCDS | WSCDS of ridge, mlp | 115.7580 | 118.7956 | [102.2440, 139.1239] | [-1.6380, +5.4027] no gain shown |
| type:WRCDS | WRCDS of ridge, mlp | 115.1382 | 120.8269 | [104.2831, 142.2909] | [-1.4861, +0.8459] no gain shown |
| type:WSCP | WSCP of ridge, mlp | 115.6938 | 118.9273 | [102.4439, 139.2694] | [-1.7437, +5.1603] no gain shown |
| type:WRCP | WRCP of ridge, mlp | 115.1197 | 120.7508 | [104.1878, 142.1576] | [-1.2835, +0.7916] no gain shown |
| k2 | WRCP of ridge, mlp | 115.1197 | 120.7508 | [104.1878, 142.1576] | [-1.2835, +0.7916] no gain shown |
| k3 | WRCDS of ridge, xgb, mlp | 115.3503 | 121.3284 | [104.8529, 142.6559] | [-2.2118, +0.5207] no gain shown |
| k4 | WRCDS of ridge, svr, xgb, mlp | 115.8735 | 121.4759 | [104.8747, 142.6643] | [-2.8468, +0.5830] no gain shown |
| k5 | ARC of ridge, knn, svr, xgb, mlp | 117.0396 | 121.6662 | [105.9483, 141.8775] | [-3.6154, +1.0339] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 116.6268 | 115.5041 | 118.2149 | 120.4435 | yes | A | 0.0 |
| nearest neighbours | neighbours | 127.1944 | 127.7217 | 127.9349 | 126.8538 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 119.9232 | 119.6091 | 123.8560 | 123.7269 | yes | C | 0.2 |
| XGBoost | boosted trees | 123.5381 | 122.8039 | 128.2282 | 128.2433 | yes | D | 1.5 |
| neural network (MLP) | neural network | 115.7958 | 115.6682 | 120.2739 | 121.5259 | yes | E | 0.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | ridge (ARC): 87.3576 | WRCP of ridge+mlp: 87.3159 | [-0.9287, +1.0234] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.0968 | WRCDS | -1.4233 |
| DE | xgb, mlp | 0.0792 | WRCDS | -0.6867 |
| CD | svr, xgb | 0.0791 | WRCDS | -0.0727 |
| BD | knn, xgb | 0.0768 | WSCDS | +2.1758 |
| AC | ridge, svr | 0.0301 | ARC | -0.9240 |
| AB | ridge, knn | 0.0253 | WSCDS | +0.0112 |
| AE | ridge, mlp | 0.0223 | WRCP | -0.3073 |
| CE | svr, mlp | 0.0203 | WRCDS | -0.2281 |
| BE | knn, mlp | 0.0135 | WSCP | -0.7049 |
| BC | knn, svr | 0.0128 | WSCDS | -0.7233 |

## Notes

- Step 1 of MS-29 for the patients given the other three regimens (the project's RESULTS.md is one folder up).
- The outcome is the CD4 count at 20 weeks; the arm's own test patients judge this model.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

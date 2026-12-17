# MS-29: HIV treatment effect, outcome model for zidovudine alone

Run 2026-12-13 08:26 (0.03 min). 532 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Hammer S.M., Katzenstein D.A., Hughes M.D., Gundacker H., Schooley R.T., Haubrich R.H., Henry W.K., Lederman M.M., Phair J.P., Niu M., Hirsch M.S., Merigan T.C. (1996). A trial comparing nucleoside monotherapy with combination therapy in HIV-infected adults with CD4 cell counts from 200 to 500 per cubic millimeter. New England Journal of Medicine 335(15), 1081-1090

## What was done, in order

1. **Split.** The project's split (seed 0, stratified by arm): this arm's patients in its test part: 426 training items and 106 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 130.5285; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (ridge regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **ridge regression** (rank form): training 101.8819, test **93.3037**.
- CFA's choice (chosen on training): **WSCP of AC** (ridge regression, SVR (RBF kernel)): training 100.1419, test **91.2490**.
- No skill on the test part (the training mean): 132.0771.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-1.3818, +5.7320]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 92.5106 (ridge regression), best combination 91.2475 (ASC of AC).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+1.2991** (sd 2.7630); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.81, p = 0.439: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of ridge+svr, test 91.2490; difference [-1.3818, +5.7320]: no gain shown.

On the test part, 13 of 156 combinations score better than the best single model, and 34 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 1 of 26 |
| Diversity strength | 2 of 26 | 1 of 26 |
| Performance | 4 of 26 | 1 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 93.3037 (ridge (ARC)) | mean 96.6007, range 85.1865 to 110.2340 |
| CFA's choice, test | 91.2490 (WSCP of ridge+svr) | mean 95.3016, range 82.9053 to 104.6131 |
| CFA minus best single | +2.0547, 95% CI [-1.3818, +5.7320] | mean +1.2991, sd 2.7630, range -4.1369 to +6.2882 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.81, p = 0.439: no gain shown |

Between splits the best single model's test RMSE moved over 25.0475 and the difference over 10.4251 (one split's 95% interval is 7.5431 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | ridge (ARC): 93.3037 | yes | WSCP of ridge+svr | 91.2490 | +2.0547 [-1.3818, +5.7320] | no gain shown | 5 of 10 | 8% |
| 1 | ridge (ASC): 97.2296 | yes | WSCP of ridge+svr | 96.8960 | +0.3336 [-3.4411, +4.3131] | no gain shown | 5 of 10 | 65% |
| 2 | ridge (ASC): 104.6289 | yes | WSCP of ridge+svr+xgb | 104.6131 | +0.0158 [-2.9819, +3.5072] | no gain shown | 2 of 10 | 42% |
| 3 | ridge (ARC): 94.9868 | yes | WSCP of ridge+svr | 90.6007 | +4.3861 [+0.4496, +8.3102] | beat the best single model | 4 of 10 | 78% |
| 4 | ridge (ASC): 85.9107 | yes | WSCP of ridge+svr+xgb | 83.9932 | +1.9176 [-2.3694, +5.5558] | no gain shown | 5 of 10 | 33% |
| 5 | ridge (ARC): 99.9159 | yes | ASC of ridge+svr+xgb+mlp | 97.6511 | +2.2648 [-2.7412, +7.5704] | no gain shown | 7 of 10 | 22% |
| 6 | ridge (ASC): 98.0967 | yes | WSCP of ridge+svr+xgb | 98.5016 | -0.4049 [-4.1309, +3.4389] | no gain shown | 8 of 10 | 5% |
| 7 | ridge (ASC): 99.1174 | yes | WSCDS of ridge+mlp | 99.8279 | -0.7105 [-3.7848, +2.7063] | no gain shown | 5 of 10 | 44% |
| 8 | ridge (ARC): 85.1865 | yes | WRCDS of ridge+svr | 82.9053 | +2.2812 [-0.2225, +4.7158] | no gain shown | 5 of 10 | 99% |
| 9 | svr (ASC): 110.2340 | yes | WSCP of ridge+svr | 103.9458 | +6.2882 [+2.5503, +10.4688] | beat the best single model | 5 of 10 | 95% |
| 10 | ridge (ASC): 93.9976 | yes | WSCP of ridge+svr+mlp | 98.1345 | -4.1369 [-8.2264, +0.3750] | no gain shown | 5 of 10 | 1% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of ridge | 101.8819 | 93.3037 | [77.9280, 107.3833] | - |
| cfa | WSCP of ridge, svr | 100.1419 | 91.2490 | [76.7420, 105.0031] | [-1.3818, +5.7320] no gain shown |
| type:ASC | ASC of ridge, svr | 100.1420 | 91.2475 | [76.7459, 105.0023] | [-1.3810, +5.7332] no gain shown |
| type:ARC | ARC of ridge, svr | 100.2561 | 92.8774 | [78.2560, 107.2643] | [-2.3370, +3.1360] no gain shown |
| type:WSCDS | WSCDS of ridge, svr | 100.2099 | 91.5347 | [77.2482, 105.2277] | [-1.9512, +5.6811] no gain shown |
| type:WRCDS | WRCDS of ridge, svr | 100.3191 | 92.6574 | [77.9068, 106.9321] | [-1.5131, +2.8179] no gain shown |
| type:WSCP | WSCP of ridge, svr | 100.1419 | 91.2490 | [76.7420, 105.0031] | [-1.3818, +5.7320] no gain shown |
| type:WRCP | WRCP of ridge, svr | 100.2560 | 92.8754 | [78.2549, 107.2613] | [-2.3319, +3.1343] no gain shown |
| k2 | WSCP of ridge, svr | 100.1419 | 91.2490 | [76.7420, 105.0031] | [-1.3818, +5.7320] no gain shown |
| k3 | WSCP of ridge, svr, xgb | 100.1500 | 92.6294 | [77.6647, 107.3225] | [-3.2143, +4.5064] no gain shown |
| k4 | WSCP of ridge, svr, xgb, mlp | 100.3794 | 92.8444 | [78.0427, 107.6675] | [-3.1215, +4.0725] no gain shown |
| k5 | WSCDS of ridge, knn, svr, xgb, mlp | 101.3188 | 95.2079 | [79.8311, 109.8591] | [-5.9254, +2.3304] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 102.2422 | 101.8819 | 92.5106 | 93.3037 | yes | A | 0.0 |
| nearest neighbours | neighbours | 111.8031 | 111.8550 | 110.5160 | 111.0964 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 101.9724 | 101.8992 | 94.1874 | 96.0928 | yes | C | 0.0 |
| XGBoost | boosted trees | 107.2415 | 108.2551 | 103.5953 | 102.8621 | yes | D | 0.8 |
| neural network (MLP) | neural network | 104.3253 | 104.2556 | 96.3216 | 97.1853 | yes | E | 0.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb, mlp | ridge (ASC): 70.9929 | WSCP of ridge+svr+xgb: 69.1950 | [-1.8878, +5.2670] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svr, xgb | 0.1845 | WSCP | +1.0600 |
| DE | xgb, mlp | 0.1352 | WSCP | -0.2287 |
| AD | ridge, xgb | 0.1259 | WSCP | -1.5529 |
| BD | knn, xgb | 0.1221 | WSCDS | +1.9770 |
| BC | knn, svr | 0.0739 | WSCDS | -3.2473 |
| BE | knn, mlp | 0.0685 | ARC | -4.2249 |
| CE | svr, mlp | 0.0660 | WSCDS | +2.7772 |
| AC | ridge, svr | 0.0607 | WSCP | +2.0547 |
| AE | ridge, mlp | 0.0439 | WRCDS | -1.2055 |
| AB | ridge, knn | 0.0295 | WRCDS | -5.5212 |

## Notes

- Step 1 of MS-29 for the patients given zidovudine alone (the project's RESULTS.md is one folder up).
- The outcome is the CD4 count at 20 weeks; the arm's own test patients judge this model.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

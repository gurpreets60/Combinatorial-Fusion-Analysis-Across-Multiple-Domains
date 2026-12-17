# CHM-01: Concrete compressive strength

Run 2026-12-13 04:49 (3.67 min). 1,030 rows. Measure: RMSE (lower is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Yeh I-C. (1998). Modeling of strength of high-performance concrete using artificial neural networks. Cement and Concrete Research 28(12), 1797-1808

## What was done, in order

1. **Split.** One random split (seed 0): 824 training items and 206 test items (8 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 16.8007; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 10 of 45; 10 candidates; kept (the best performers of the candidates): A = splines (additive), B = SVR (RBF kernel), C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 4.7182, test **3.8889**.
- CFA's choice (chosen on training): **WSCP of ADE** (splines (additive), extra trees, XGBoost): training 4.6775, test **3.9459**.
- No skill on the test part (the training mean): 16.2906.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.3350, +0.1985]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 3.8889 (XGBoost), best combination 3.9452 (WSCP of DE).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.7415** (sd 0.7338); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.73, p = 0.114: **no gain shown**.

On the test part, 0 of 342 combinations score better than the best single model, and 30 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 3.8889 (xgb (ASC)) | mean 4.0967, range 3.4358 to 4.8469 |
| CFA's choice, test | 3.9459 (WSCP of spline+et+xgb) | mean 4.8381, range 3.9459 to 6.0787 |
| CFA minus best single | -0.0570, 95% CI [-0.3350, +0.1985] | mean -0.7415, sd 0.7338, range -1.7168 to +0.3068 |
| Verdict | no gain shown | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 4, worse: 7 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.73, p = 0.114: no gain shown |

Between splits the best single model's test RMSE moved over 1.4111 and the difference over 2.0236 (one split's 95% interval is 0.9216 wide on average). The best single model was among the selected models in 4 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 3.8889 | yes | WSCP of spline+et+xgb | 3.9459 | -0.0570 [-0.3350, +0.1985] | no gain shown | 10 of 45 | 0% |
| 1 | xgb (ASC): 4.5996 | yes | WSCP of xgb+mlp | 4.7523 | -0.1527 [-0.5477, +0.2386] | no gain shown | 17 of 45 | 0% |
| 2 | xgb (ASC): 4.4604 | no | WSCDS of spline+svr+tree | 6.0787 | -1.6183 [-2.2681, -1.0088] | worse than the best single model | 5 of 45 | 0% |
| 3 | xgb (ASC): 3.7074 | no | WSCDS of spline+svr+tree | 5.4242 | -1.7168 [-2.2040, -1.2807] | worse than the best single model | 6 of 45 | 0% |
| 4 | xgb (ASC): 3.8917 | no | WSCP of spline+svr+tree | 5.3459 | -1.4541 [-2.1117, -0.9165] | worse than the best single model | 5 of 45 | 0% |
| 5 | xgb (ASC): 4.4443 | no | WSCP of spline+rf | 4.9982 | -0.5539 [-1.0701, -0.1100] | worse than the best single model | 5 of 45 | 0% |
| 6 | xgb (ASC): 3.7702 | no | WSCP of spline+tree+mlp | 4.7433 | -0.9731 [-1.4709, -0.5090] | worse than the best single model | 8 of 45 | 0% |
| 7 | xgb (ASC): 3.4358 | no | WSCDS of spline+svr+tree | 4.8842 | -1.4484 [-2.0537, -0.8675] | worse than the best single model | 5 of 45 | 0% |
| 8 | xgb (ASC): 4.0753 | yes | WSCP of spline+xgb | 4.0377 | +0.0376 [-0.2860, +0.3442] | no gain shown | 7 of 45 | 0% |
| 9 | xgb (ASC): 4.8469 | yes | WSCP of xgb+mlp | 4.5401 | +0.3068 [-0.1899, +0.7194] | no gain shown | 12 of 45 | 36% |
| 10 | xgb (ASC): 3.9429 | no | WSCP of spline+rf+et+mlp | 4.4691 | -0.5262 [-0.9534, -0.1615] | worse than the best single model | 8 of 45 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Yeh 1998: a neural network fits strength better than a regression model (R2 is the paper's measure) | not checked |
| Reproduced here: our neural network, 4-fold cross-validation | RMSE 5.3370 (sd 0.3891), R2 0.8968 (sd 0.0171), MAE 3.8137 (sd 0.1760) |
| Ours: best single, chosen on training (test part) | 3.8889 |
| Ours: CFA's choice, chosen on training (test part) | 3.9459 |
| Ours over 11 splits: best single, mean | 4.0967 |
| Ours over 11 splits: CFA's choice, mean | 4.8381 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 4.7182 | 3.8889 | [3.1924, 4.6025] | - |
| cfa | WSCP of spline, et, xgb | 4.6775 | 3.9459 | [3.2948, 4.5975] | [-0.3350, +0.1985] no gain shown |
| type:ASC | ASC of spline, et, xgb | 4.7094 | 3.9906 | [3.3504, 4.6310] | [-0.4141, +0.1854] no gain shown |
| type:ARC | ARC of spline, et, xgb | 5.5016 | 4.6265 | [3.9594, 5.3620] | [-1.2867, -0.2180] worse than the best single model |
| type:WSCDS | WSCDS of et, xgb, mlp | 4.7278 | 4.0580 | [3.2882, 4.7787] | [-0.4232, +0.0955] no gain shown |
| type:WRCDS | WRCDS of spline, xgb | 5.4543 | 4.6437 | [3.9894, 5.3624] | [-1.2767, -0.2583] worse than the best single model |
| type:WSCP | WSCP of spline, et, xgb | 4.6775 | 3.9459 | [3.2948, 4.5975] | [-0.3350, +0.1985] no gain shown |
| type:WRCP | WRCP of spline, et, xgb | 5.5336 | 4.6586 | [4.0026, 5.3752] | [-1.3421, -0.2366] worse than the best single model |
| k2 | WSCP of spline, xgb | 4.7275 | 4.0741 | [3.4850, 4.6532] | [-0.5825, +0.1890] no gain shown |
| k3 | WSCP of spline, et, xgb | 4.6775 | 3.9459 | [3.2948, 4.5975] | [-0.3350, +0.1985] no gain shown |
| k4 | WSCP of spline, et, xgb, mlp | 4.6996 | 4.0414 | [3.3331, 4.6924] | [-0.4558, +0.1664] no gain shown |
| k5 | WSCP of spline, rf, et, xgb, mlp | 4.7186 | 4.0624 | [3.3717, 4.7402] | [-0.4662, +0.1212] no gain shown |
| k6 | WSCP of spline, svr, rf, et, xgb, mlp | 4.8098 | 4.1781 | [3.4721, 4.8761] | [-0.6231, +0.0426] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 10.6595 | 10.4586 | 9.7743 | 9.7398 | yes |  | 0.0 |
| lasso | linear | 10.6618 | 10.4607 | 9.7777 | 9.7419 | yes |  | 0.2 |
| splines (additive) | additive | 6.0492 | 6.5949 | 5.5515 | 5.7861 | yes | A | 0.1 |
| SVR (RBF kernel) | kernel | 6.9023 | 7.4271 | 6.4101 | 6.7563 | yes | B | 0.2 |
| nearest neighbours | neighbours | 8.9006 | 9.1589 | 7.8605 | 7.8936 | yes |  | 0.1 |
| decision tree | single tree | 7.7560 | 8.1902 | 6.9349 | 7.4526 | yes |  | 0.0 |
| random forest | bagged trees | 5.3347 | 6.0723 | 4.5317 | 5.1863 | yes | C | 4.0 |
| extra trees | bagged trees | 5.1648 | 5.8890 | 4.4199 | 4.9871 | yes | D | 3.0 |
| XGBoost | boosted trees | 4.7182 | 5.5859 | 3.8889 | 4.7616 | yes | E | 1.1 |
| neural network (MLP) | neural network | 5.7307 | 6.4619 | 5.2236 | 5.7540 | yes | F | 4.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | spline, svr, rf, et, xgb, mlp | xgb (ASC): 0.9426 | WSCP of spline+et+xgb: 0.9399 | [-0.0121, +0.0060] no gain shown |
| MAE | spline, svr, rf, et, xgb, mlp | xgb (ASC): 2.6206 | WSCP of et+xgb: 2.5135 | [-0.0635, +0.2690] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | spline, svr | 0.1249 | WSCDS | +0.1816 |
| AC | spline, rf | 0.0820 | WSCP | -0.0394 |
| AF | spline, mlp | 0.0796 | WSCP | +0.2774 |
| AE | spline, xgb | 0.0779 | WSCP | -0.1852 |
| AD | spline, et | 0.0706 | WSCP | +0.0998 |
| BD | svr, et | 0.0561 | WSCP | -0.2460 |
| BE | svr, xgb | 0.0490 | WSCP | -0.4073 |
| BF | svr, mlp | 0.0487 | WSCP | -0.2558 |
| BC | svr, rf | 0.0456 | WSCP | -0.2416 |
| CD | rf, et | 0.0127 | WSCP | +0.0998 |
| DF | et, mlp | 0.0126 | WSCP | -0.0035 |
| DE | et, xgb | 0.0101 | WSCP | -0.0563 |
| CF | rf, mlp | 0.0101 | WSCP | +0.0463 |
| EF | xgb, mlp | 0.0091 | WSCP | -0.1660 |
| CE | rf, xgb | 0.0084 | WSCP | -0.1332 |

## Notes

- The paper is behind a paywall and no open copy of its results could be checked, so no number of theirs is quoted. The reproduction uses a neural network in 4-fold cross-validation, a common set-up for this data set.
- Regression: every fused score goes through a straight line to MPa fitted on the training part (out of fold), as the thesis did for age; the chance level is the RMSE of predicting the training mean.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

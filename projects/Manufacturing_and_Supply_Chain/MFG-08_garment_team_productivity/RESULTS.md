# MFG-08: Garment team productivity

Run 2026-12-13 06:45 (4.25 min). 1,197 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Al Imran A., Amin M.N., Islam Rifat M.R., Mehreen S. (2019). Deep neural network approach for predicting the productivity of garment employees. 6th International Conference on Control, Decision and Information Technologies (CoDIT 2019), 1402-1407

## What was done, in order

1. **Split.** One random split (seed 0): 957 training items and 240 test items (13 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 0.1326; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.0841, test **0.0825**.
- CFA's choice (chosen on training): **WSCP of CD** (SVR (RBF kernel), XGBoost): training 0.0813, test **0.0776**.
- No skill on the test part (the training median): 0.1295.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0006, +0.0093]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.0825 (XGBoost), best combination 0.0770 (WSCP of DE).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0006** (sd 0.0072); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.14, p = 0.892: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svr+xgb, test 0.0776; difference [+0.0006, +0.0093]: beat the best single model.

On the test part, 37 of 156 combinations score better than the best single model, and 56 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 0 of 26 |
| Diversity strength | 10 of 26 | 0 of 26 |
| Performance | 14 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.0825 (xgb (ASC)) | mean 0.0822, range 0.0729 to 0.0874 |
| CFA's choice, test | 0.0776 (WSCP of svr+xgb) | mean 0.0816, range 0.0704 to 0.0983 |
| CFA minus best single | +0.0049, 95% CI [+0.0006, +0.0093] | mean +0.0006, sd 0.0072, range -0.0192 to +0.0051 |
| Verdict | beat the best single model | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 2, no gain shown: 7, worse: 2 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.14, p = 0.892: no gain shown |

Between splits the best single model's test MAE moved over 0.0145 and the difference over 0.0243 (one split's 95% interval is 0.0087 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.0825 | yes | WSCP of svr+xgb | 0.0776 | +0.0049 [+0.0006, +0.0093] | beat the best single model | 5 of 10 | 24% |
| 1 | xgb (ASC): 0.0858 | yes | WSCP of xgb+mlp | 0.0911 | -0.0053 [-0.0089, -0.0018] | worse than the best single model | 3 of 10 | 0% |
| 2 | xgb (ASC): 0.0871 | yes | WSCP of svr+xgb | 0.0825 | +0.0046 [-0.0003, +0.0098] | no gain shown | 5 of 10 | 10% |
| 3 | xgb (ASC): 0.0729 | yes | WSCDS of svr+xgb | 0.0704 | +0.0025 [-0.0005, +0.0059] | no gain shown | 8 of 10 | 8% |
| 4 | xgb (ASC): 0.0827 | yes | WSCDS of svr+xgb | 0.0776 | +0.0051 [+0.0008, +0.0092] | beat the best single model | 5 of 10 | 17% |
| 5 | xgb (ASC): 0.0829 | yes | WSCDS of svr+xgb | 0.0798 | +0.0031 [-0.0013, +0.0074] | no gain shown | 7 of 10 | 4% |
| 6 | xgb (ASC): 0.0768 | yes | WSCDS of svr+xgb | 0.0758 | +0.0010 [-0.0020, +0.0040] | no gain shown | 5 of 10 | 2% |
| 7 | xgb (ASC): 0.0837 | yes | WSCP of svr+xgb | 0.0795 | +0.0042 [-0.0001, +0.0084] | no gain shown | 5 of 10 | 19% |
| 8 | xgb (ASC): 0.0791 | no | WSCP of ridge+mlp | 0.0983 | -0.0192 [-0.0271, -0.0113] | worse than the best single model | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.0836 | yes | WSCP of svr+xgb | 0.0813 | +0.0023 [-0.0020, +0.0063] | no gain shown | 3 of 10 | 9% |
| 10 | xgb (ASC): 0.0874 | yes | WSCDS of svr+xgb | 0.0841 | +0.0033 [-0.0004, +0.0074] | no gain shown | 6 of 10 | 17% |

## Beside the paper's numbers

| | Value |
|---|---|
| Al Imran et al. 2019 (abstract): deep neural network, MAE | 0.086 |
| ... their baseline | 0.15 |
| Reproduced here: our neural network, 10-fold cross-validation (their split is not given in the abstract) | MAE 0.0931 (sd 0.0115) |
| Ours: best single, chosen on training (test part) | 0.0825 |
| Ours: CFA's choice, chosen on training (test part) | 0.0776 |
| Ours over 11 splits: best single, mean | 0.0822 |
| Ours over 11 splits: CFA's choice, mean | 0.0816 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.0841 | 0.0825 | [0.0716, 0.0931] | - |
| cfa | WSCP of svr, xgb | 0.0813 | 0.0776 | [0.0674, 0.0880] | [+0.0006, +0.0093] beat the best single model |
| type:ASC | ASC of svr, xgb | 0.0815 | 0.0777 | [0.0675, 0.0882] | [+0.0004, +0.0092] beat the best single model |
| type:ARC | ARC of svr, xgb | 0.0904 | 0.0869 | [0.0769, 0.0981] | [-0.0103, +0.0006] no gain shown |
| type:WSCDS | WSCDS of svr, xgb | 0.0817 | 0.0779 | [0.0676, 0.0883] | [-0.0000, +0.0091] no gain shown |
| type:WRCDS | WRCDS of svr, xgb | 0.0902 | 0.0868 | [0.0767, 0.0980] | [-0.0100, +0.0006] no gain shown |
| type:WSCP | WSCP of svr, xgb | 0.0813 | 0.0776 | [0.0674, 0.0880] | [+0.0006, +0.0093] beat the best single model |
| type:WRCP | WRCP of svr, xgb | 0.0906 | 0.0870 | [0.0769, 0.0982] | [-0.0104, +0.0006] no gain shown |
| k2 | WSCP of svr, xgb | 0.0813 | 0.0776 | [0.0674, 0.0880] | [+0.0006, +0.0093] beat the best single model |
| k3 | WSCP of knn, svr, xgb | 0.0833 | 0.0788 | [0.0688, 0.0893] | [-0.0016, +0.0086] no gain shown |
| k4 | WSCP of knn, svr, xgb, mlp | 0.0843 | 0.0782 | [0.0677, 0.0887] | [-0.0013, +0.0101] no gain shown |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.0854 | 0.0793 | [0.0689, 0.0896] | [-0.0028, +0.0090] no gain shown |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.1070 | 0.1103 | 0.1036 | 0.1062 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.0954 | 0.1037 | 0.0892 | 0.0958 | yes | B | 0.1 |
| SVR (RBF kernel) | kernel | 0.0892 | 0.0980 | 0.0862 | 0.0942 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.0841 | 0.0889 | 0.0825 | 0.0887 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.0933 | 0.1003 | 0.0847 | 0.0903 | yes | E | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.1208 | WSCP of svr+xgb: 0.1167 | [-0.0016, +0.0099] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | ridge, svr | 0.0816 | WSCP | -0.0010 |
| AE | ridge, mlp | 0.0797 | WSCP | -0.0015 |
| AD | ridge, xgb | 0.0708 | WSCP | -0.0002 |
| AB | ridge, knn | 0.0619 | WSCP | -0.0003 |
| BE | knn, mlp | 0.0266 | WSCDS | +0.0021 |
| DE | xgb, mlp | 0.0262 | WSCP | +0.0055 |
| CE | svr, mlp | 0.0254 | WSCP | +0.0017 |
| BC | knn, svr | 0.0219 | WSCDS | +0.0018 |
| BD | knn, xgb | 0.0199 | WSCP | +0.0021 |
| CD | svr, xgb | 0.0195 | WSCP | +0.0049 |

## Notes

- The department name is cleaned ('sweing', 'finishing ' with a space).
- Work in progress is blank for every finishing team: set to 0.
- 1,197 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

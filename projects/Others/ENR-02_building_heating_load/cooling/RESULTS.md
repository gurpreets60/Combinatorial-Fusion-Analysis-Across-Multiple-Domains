# ENR-02: Building cooling load

Run 2026-12-13 07:00 (2.05 min). 768 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tsanas A., Xifara A. (2012). Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools. Energy and Buildings 49, 560-567

## What was done, in order

1. **Split.** One random split (seed 0): 614 training items and 154 test items (8 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 8.4450; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.5991, test **0.4708**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.6678, test **0.6381**.
- No skill on the test part (the training median): 8.9063.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.2275, -0.1065]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.4708 (XGBoost), best combination 0.6381 (WSCP of DE).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.1568** (sd 0.1520); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.77, p = 0.108: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.6381; difference [-0.2275, -0.1065]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.4708 (xgb (ASC)) | mean 0.4742, range 0.3713 to 0.5733 |
| CFA's choice, test | 0.6381 (WSCP of xgb+mlp) | mean 0.6311, range 0.4869 to 1.0700 |
| CFA minus best single | -0.1673, 95% CI [-0.2275, -0.1065] | mean -0.1568, sd 0.1520, range -0.5995 to -0.0506 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 1, worse: 10 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.77, p = 0.108: no gain shown |

Between splits the best single model's test MAE moved over 0.2020 and the difference over 0.5489 (one split's 95% interval is 0.1150 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.4708 | yes | WSCP of xgb+mlp | 0.6381 | -0.1673 [-0.2275, -0.1065] | worse than the best single model | 7 of 10 | 0% |
| 1 | xgb (ASC): 0.5629 | yes | WSCP of xgb+mlp | 0.7257 | -0.1628 [-0.2304, -0.1001] | worse than the best single model | 7 of 10 | 0% |
| 2 | xgb (ASC): 0.4705 | yes | WSCP of xgb+mlp | 1.0700 | -0.5995 [-0.7470, -0.4778] | worse than the best single model | 8 of 10 | 0% |
| 3 | xgb (ASC): 0.3713 | yes | WSCP of xgb+mlp | 0.4869 | -0.1156 [-0.1641, -0.0695] | worse than the best single model | 7 of 10 | 0% |
| 4 | xgb (ASC): 0.3837 | yes | WSCP of xgb+mlp | 0.5103 | -0.1266 [-0.1663, -0.0863] | worse than the best single model | 8 of 10 | 0% |
| 5 | xgb (ASC): 0.5270 | yes | WSCP of xgb+mlp | 0.5879 | -0.0610 [-0.1003, -0.0216] | worse than the best single model | 7 of 10 | 0% |
| 6 | xgb (ASC): 0.5196 | yes | WSCP of xgb+mlp | 0.6750 | -0.1554 [-0.2111, -0.1046] | worse than the best single model | 3 of 10 | 0% |
| 7 | xgb (ASC): 0.4372 | yes | WSCP of xgb+mlp | 0.5270 | -0.0897 [-0.1304, -0.0476] | worse than the best single model | 8 of 10 | 0% |
| 8 | xgb (ASC): 0.4736 | yes | WSCP of xgb+mlp | 0.5868 | -0.1131 [-0.1619, -0.0679] | worse than the best single model | 6 of 10 | 0% |
| 9 | xgb (ASC): 0.5733 | yes | WSCP of xgb+mlp | 0.6239 | -0.0506 [-0.1027, +0.0118] | no gain shown | 8 of 10 | 0% |
| 10 | xgb (ASC): 0.4266 | yes | WSCP of xgb+mlp | 0.5102 | -0.0837 [-0.1327, -0.0396] | worse than the best single model | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tsanas & Xifara 2012: random forests and iteratively reweighted least squares, 10-fold cross-validation; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.4708 |
| Ours: CFA's choice, chosen on training (test part) | 0.6381 |
| Ours over 11 splits: best single, mean | 0.4742 |
| Ours over 11 splits: CFA's choice, mean | 0.6311 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.5991 | 0.4708 | [0.3945, 0.5590] | - |
| cfa | WSCP of xgb, mlp | 0.6678 | 0.6381 | [0.5425, 0.7532] | [-0.2275, -0.1065] worse than the best single model |
| type:ASC | ASC of xgb, mlp | 0.7055 | 0.7151 | [0.6087, 0.8390] | [-0.3201, -0.1730] worse than the best single model |
| type:ARC | ARC of xgb, mlp | 1.7814 | 1.7115 | [1.5297, 1.9067] | [-1.4410, -1.0427] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.7029 | 0.7098 | [0.6042, 0.8338] | [-0.3138, -0.1688] worse than the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 1.7831 | 1.7147 | [1.5338, 1.9105] | [-1.4448, -1.0448] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.6678 | 0.6381 | [0.5425, 0.7532] | [-0.2275, -0.1065] worse than the best single model |
| type:WRCP | WRCP of xgb, mlp | 1.8097 | 1.7625 | [1.5787, 1.9625] | [-1.4972, -1.0830] worse than the best single model |
| k2 | WSCP of xgb, mlp | 0.6678 | 0.6381 | [0.5425, 0.7532] | [-0.2275, -0.1065] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 0.8213 | 0.7957 | [0.6792, 0.9199] | [-0.4167, -0.2348] worse than the best single model |
| k4 | WSCP of knn, svr, xgb, mlp | 0.9590 | 0.9263 | [0.7869, 1.0754] | [-0.5710, -0.3446] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 1.0768 | 1.0354 | [0.8727, 1.2054] | [-0.7086, -0.4260] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 2.2898 | 3.0715 | 2.2486 | 3.0952 | yes | A | 0.0 |
| nearest neighbours | neighbours | 2.0369 | 2.7209 | 1.8963 | 2.7387 | yes | B | 0.0 |
| SVR (RBF kernel) | kernel | 1.9099 | 2.6786 | 1.7945 | 2.6544 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.5991 | 1.7585 | 0.4708 | 1.5715 | yes | D | 0.7 |
| neural network (MLP) | neural network | 0.9362 | 1.9468 | 1.1221 | 2.0055 | yes | E | 4.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | xgb (ASC): 0.7173 | WSCP of xgb+mlp: 0.9390 | [-0.3076, -0.1377] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.0917 | WSCP | -0.2692 |
| AE | ridge, mlp | 0.0897 | WSCP | -0.2145 |
| BD | knn, xgb | 0.0786 | WSCP | -0.2351 |
| CD | svr, xgb | 0.0769 | WSCP | -0.2426 |
| BE | knn, mlp | 0.0753 | WSCP | -0.1774 |
| CE | svr, mlp | 0.0750 | WSCP | -0.1833 |
| AB | ridge, knn | 0.0363 | WSCP | -0.1267 |
| AC | ridge, svr | 0.0285 | WSCP | -0.1224 |
| BC | knn, svr | 0.0258 | WSCP | +0.0043 |
| DE | xgb, mlp | 0.0094 | WSCP | -0.1673 |

## Notes

- The 768 houses are 12 shapes x 4 orientations x 16 glazing set-ups. Orientation barely changes the load, so a test house usually has a near twin (the same house turned) in training, as in the paper's random folds.
- 768 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

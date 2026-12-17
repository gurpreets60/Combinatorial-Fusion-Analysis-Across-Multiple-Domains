# AGR-10: Wine quality from lab tests (red)

Run 2026-12-13 06:51 (0.63 min). 1,599 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cortez P., Cerdeira A., Almeida F., Matos T., Reis J. (2009). Modeling wine preferences by data mining from physicochemical properties. Decision Support Systems 47(4), 547-553

## What was done, in order

1. **Split.** One random split (seed 0): 1,280 training items and 319 test items (11 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 0.6586; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = SVR (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (SVR (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVR (RBF kernel)** (score form): training 0.4804, test **0.5261**.
- CFA's choice (chosen on training): **WSCDS of ABC** (ridge regression, SVR (RBF kernel), XGBoost): training 0.4694, test **0.5250**.
- No skill on the test part (the training median): 0.6552.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0113, +0.0136]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5206 (SVR (RBF kernel)), best combination 0.5182 (ARC of ABC).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **+0.0044** (sd 0.0097); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.78, p = 0.453: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of ridge+svr+xgb, test 0.5248; difference [-0.0109, +0.0138]: no gain shown.

On the test part, 34 of 66 combinations score better than the best single model, and 40 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 11 | 10 of 11 |
| Diversity strength | 2 of 11 | 10 of 11 |
| Performance | 1 of 11 | 10 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5261 (svr (ASC)) | mean 0.4756, range 0.4221 to 0.5261 |
| CFA's choice, test | 0.5250 (WSCDS of ridge+svr+xgb) | mean 0.4711, range 0.4146 to 0.5250 |
| CFA minus best single | +0.0012, 95% CI [-0.0113, +0.0136] | mean +0.0044, sd 0.0097, range -0.0043 to +0.0302 |
| Verdict | no gain shown | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.78, p = 0.453: no gain shown |

Between splits the best single model's test MAE moved over 0.1040 and the difference over 0.0346 (one split's 95% interval is 0.0242 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svr (ASC): 0.5261 | yes | WSCDS of ridge+svr+xgb | 0.5250 | +0.0012 [-0.0113, +0.0136] | no gain shown | 3 of 10 | 52% |
| 1 | svr (ASC): 0.4820 | yes | WSCDS of ridge+svr+xgb | 0.4772 | +0.0047 [-0.0059, +0.0148] | no gain shown | 3 of 10 | 45% |
| 2 | xgb (ARC): 0.5063 | no | WRCDS of ridge+svr+mlp | 0.4761 | +0.0302 [+0.0071, +0.0552] | beat the best single model | 2 of 10 | 100% |
| 3 | svr (ASC): 0.4849 | yes | WSCDS of ridge+svr+xgb | 0.4886 | -0.0038 [-0.0136, +0.0070] | no gain shown | 3 of 10 | 5% |
| 4 | svr (ASC): 0.4501 | yes | WSCP of ridge+svr+xgb | 0.4421 | +0.0080 [-0.0054, +0.0214] | no gain shown | 5 of 10 | 69% |
| 5 | svr (ASC): 0.4492 | yes | WSCDS of ridge+svr+xgb | 0.4486 | +0.0006 [-0.0116, +0.0134] | no gain shown | 6 of 10 | 6% |
| 6 | svr (ASC): 0.4854 | yes | WSCP of ridge+svr+xgb | 0.4857 | -0.0003 [-0.0117, +0.0113] | no gain shown | 6 of 10 | 2% |
| 7 | svr (ASC): 0.4871 | yes | WSCDS of svr+xgb | 0.4801 | +0.0071 [-0.0001, +0.0140] | no gain shown | 2 of 10 | 25% |
| 8 | svr (ASC): 0.4463 | yes | WSCDS of ridge+svr | 0.4506 | -0.0043 [-0.0149, +0.0065] | no gain shown | 2 of 10 | 0% |
| 9 | svr (ASC): 0.4221 | yes | WSCDS of ridge+svr+xgb | 0.4146 | +0.0076 [-0.0012, +0.0164] | no gain shown | 8 of 10 | 54% |
| 10 | svr (ASC): 0.4915 | yes | WSCDS of ridge+svr+xgb | 0.4940 | -0.0025 [-0.0142, +0.0095] | no gain shown | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cortez et al. 2009, Table 2, red, multiple regression, 20 runs of 5-fold cross-validation: MAE | 0.5 |
| ... share within 0.5 points | 0.624 |
| ... share within 1 point | 0.89 |
| Cortez et al. 2009, Table 2, red, neural network, 20 runs of 5-fold cross-validation: MAE | 0.51 |
| Cortez et al. 2009, Table 2, red, SVM, 20 runs of 5-fold cross-validation: MAE | 0.46 |
| Reproduced here: our SVR (fixed settings), 20 runs of 5-fold cross-validation, rows split at random (their set-up) | MAE 0.4569 (sd 0.0192), share within 0.5 points 0.6217 (sd 0.0210), share within 1 point 0.8962 (sd 0.0150) |
| Ours: best single, chosen on training (test part) | 0.5261 |
| Ours: CFA's choice, chosen on training (test part) | 0.5250 |
| Ours over 11 splits: best single, mean | 0.4756 |
| Ours over 11 splits: CFA's choice, mean | 0.4711 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svr | 0.4804 | 0.5261 | [0.4804, 0.5755] | - |
| cfa | WSCDS of ridge, svr, xgb | 0.4694 | 0.5250 | [0.4825, 0.5718] | [-0.0113, +0.0136] no gain shown |
| type:ASC | ASC of ridge, svr, xgb | 0.4695 | 0.5256 | [0.4831, 0.5720] | [-0.0138, +0.0155] no gain shown |
| type:ARC | ARC of ridge, svr, xgb, mlp | 0.4786 | 0.5190 | [0.4774, 0.5657] | [-0.0070, +0.0223] no gain shown |
| type:WSCDS | WSCDS of ridge, svr, xgb | 0.4694 | 0.5250 | [0.4825, 0.5718] | [-0.0113, +0.0136] no gain shown |
| type:WRCDS | WRCDS of ridge, svr, xgb, mlp | 0.4788 | 0.5195 | [0.4780, 0.5660] | [-0.0091, +0.0228] no gain shown |
| type:WSCP | WSCP of ridge, svr, xgb | 0.4695 | 0.5255 | [0.4830, 0.5720] | [-0.0136, +0.0154] no gain shown |
| type:WRCP | WRCP of ridge, svr, xgb, mlp | 0.4786 | 0.5190 | [0.4775, 0.5656] | [-0.0072, +0.0223] no gain shown |
| k2 | WSCDS of svr, xgb | 0.4729 | 0.5246 | [0.4796, 0.5725] | [-0.0079, +0.0104] no gain shown |
| k3 | WSCDS of ridge, svr, xgb | 0.4694 | 0.5250 | [0.4825, 0.5718] | [-0.0113, +0.0136] no gain shown |
| k4 | WSCDS of ridge, svr, xgb, mlp | 0.4706 | 0.5277 | [0.4843, 0.5745] | [-0.0137, +0.0098] no gain shown |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.4904 | 0.4927 | 0.5447 | 0.5334 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5007 | 0.5029 | 0.5541 | 0.5448 | yes |  | 0.2 |
| SVR (RBF kernel) | kernel | 0.4804 | 0.4897 | 0.5261 | 0.5206 | yes | B | 0.2 |
| XGBoost | boosted trees | 0.4935 | 0.4988 | 0.5439 | 0.5317 | yes | C | 1.2 |
| neural network (MLP) | neural network | 0.5123 | 0.5016 | 0.5511 | 0.5274 | yes | D | 3.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| share within 0.5 points | ridge, svr, xgb, mlp | svr (ASC): 0.5956 | WSCDS of ridge+mlp: 0.5580 | [-0.0753, -0.0031] worse than the best single model |
| share within 1 point | ridge, svr, xgb, mlp | svr (ASC): 0.8809 | WSCDS of ridge+svr+xgb: 0.8840 | [-0.0157, +0.0251] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | svr, mlp | 0.1039 | WSCDS | -0.0039 |
| AB | ridge, svr | 0.0959 | WSCDS | -0.0019 |
| BC | svr, xgb | 0.0749 | WSCDS | +0.0016 |
| AD | ridge, mlp | 0.0528 | WSCDS | -0.0122 |
| AC | ridge, xgb | 0.0491 | ASC | +0.0139 |
| CD | xgb, mlp | 0.0311 | WSCP | -0.0153 |

## Notes

- The paper tuned the SVM's kernel width and picked inputs by sensitivity analysis; our SVR uses fixed settings and all 11 inputs.
- Copies of a wine stay on one side in the CFA run; the reproduction splits at random, as the paper did.
- 1,599 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

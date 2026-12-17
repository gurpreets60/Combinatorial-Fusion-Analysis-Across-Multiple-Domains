# ENR-02: Building heating load

Run 2026-12-13 06:58 (1.63 min). 768 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tsanas A., Xifara A. (2012). Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools. Energy and Buildings 49, 560-567

## What was done, in order

1. **Split.** One random split (seed 0): 614 training items and 154 test items (8 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 8.8943; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.2441, test **0.2385**.
- CFA's choice (chosen on training): **WSCP of AB** (ridge regression, XGBoost): training 0.3435, test **0.3656**.
- No skill on the test part (the training median): 9.5988.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1696, -0.0897]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.2385 (XGBoost), best combination 0.3656 (WSCP of AB).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.1470** (sd 0.1358); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.85, p = 0.094: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.2939; difference [-0.0806, -0.0349]: worse than the best single model.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.2385 (xgb (ASC)) | mean 0.2281, range 0.1940 to 0.2618 |
| CFA's choice, test | 0.3656 (WSCP of ridge+xgb) | mean 0.3751, range 0.2595 to 0.7874 |
| CFA minus best single | -0.1272, 95% CI [-0.1696, -0.0897] | mean -0.1470, sd 0.1358, range -0.5455 to -0.0254 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 0, worse: 11 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.85, p = 0.094: no gain shown |

Between splits the best single model's test MAE moved over 0.0677 and the difference over 0.5200 (one split's 95% interval is 0.0887 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.2385 | yes | WSCP of ridge+xgb | 0.3656 | -0.1272 [-0.1696, -0.0897] | worse than the best single model | 1 of 10 | 0% |
| 1 | xgb (ASC): 0.2618 | yes | WSCP of ridge+xgb | 0.4020 | -0.1402 [-0.1895, -0.0926] | worse than the best single model | 1 of 10 | 0% |
| 2 | xgb (ASC): 0.2273 | yes | WSCP of ridge+xgb | 0.3416 | -0.1144 [-0.1563, -0.0737] | worse than the best single model | 2 of 10 | 0% |
| 3 | xgb (ASC): 0.2341 | yes | WSCP of xgb+mlp | 0.2595 | -0.0254 [-0.0487, -0.0041] | worse than the best single model | 6 of 10 | 0% |
| 4 | xgb (ASC): 0.2223 | yes | WSCP of ridge+xgb | 0.3314 | -0.1091 [-0.1477, -0.0721] | worse than the best single model | 2 of 10 | 0% |
| 5 | xgb (ASC): 0.2142 | yes | WSCP of ridge+xgb | 0.3196 | -0.1054 [-0.1450, -0.0691] | worse than the best single model | 2 of 10 | 0% |
| 6 | xgb (ASC): 0.2286 | yes | WSCP of ridge+xgb | 0.3638 | -0.1352 [-0.1828, -0.0873] | worse than the best single model | 2 of 10 | 0% |
| 7 | xgb (ASC): 0.1940 | yes | WSCP of ridge+xgb | 0.3119 | -0.1179 [-0.1551, -0.0823] | worse than the best single model | 1 of 10 | 0% |
| 8 | xgb (ASC): 0.2420 | no | WSCP of ridge+mlp | 0.7874 | -0.5455 [-0.6567, -0.4350] | worse than the best single model | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.2060 | yes | WSCP of ridge+xgb | 0.3189 | -0.1129 [-0.1479, -0.0799] | worse than the best single model | 1 of 10 | 0% |
| 10 | xgb (ASC): 0.2409 | yes | WSCP of ridge+xgb | 0.3246 | -0.0837 [-0.1142, -0.0518] | worse than the best single model | 1 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tsanas & Xifara 2012: random forests and iteratively reweighted least squares, 10-fold cross-validation; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.2385 |
| Ours: CFA's choice, chosen on training (test part) | 0.3656 |
| Ours over 11 splits: best single, mean | 0.2281 |
| Ours over 11 splits: CFA's choice, mean | 0.3751 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.2441 | 0.2385 | [0.1903, 0.2914] | - |
| cfa | WSCP of ridge, xgb | 0.3435 | 0.3656 | [0.3046, 0.4340] | [-0.1696, -0.0897] worse than the best single model |
| type:ASC | ASC of ridge, xgb | 1.0693 | 1.1736 | [0.9944, 1.3782] | [-1.1242, -0.7697] worse than the best single model |
| type:ARC | ARC of ridge, xgb | 2.0004 | 2.1862 | [1.9492, 2.4310] | [-2.1794, -1.7232] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb | 1.0693 | 1.1736 | [0.9944, 1.3782] | [-1.1242, -0.7697] worse than the best single model |
| type:WRCDS | WRCDS of ridge, xgb | 2.0004 | 2.1862 | [1.9492, 2.4310] | [-2.1794, -1.7232] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb | 0.3435 | 0.3656 | [0.3046, 0.4340] | [-0.1696, -0.0897] worse than the best single model |
| type:WRCP | WRCP of ridge, xgb | 2.6227 | 2.8425 | [2.5541, 3.1729] | [-2.9241, -2.3191] worse than the best single model |
| k2 | WSCP of ridge, xgb | 0.3435 | 0.3656 | [0.3046, 0.4340] | [-0.1696, -0.0897] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 2.0306 | 2.8070 | 2.2235 | 3.0189 | yes | A | 0.0 |
| nearest neighbours | neighbours | 1.7991 | 2.6349 | 1.7745 | 2.6987 | yes |  | 0.5 |
| SVR (RBF kernel) | kernel | 1.5605 | 2.5826 | 1.5917 | 2.6738 | yes |  | 0.1 |
| XGBoost | boosted trees | 0.2441 | 1.6442 | 0.2385 | 1.5919 | yes | B | 0.6 |
| neural network (MLP) | neural network | 0.5650 | 1.7575 | 0.5290 | 1.7499 | yes |  | 7.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, xgb | xgb (ASC): 0.4087 | WSCP of ridge+xgb: 0.5914 | [-0.2566, -0.1340] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | ridge, xgb | 0.0520 | WSCP | -0.1272 |

## Notes

- The 768 houses are 12 shapes x 4 orientations x 16 glazing set-ups. Orientation barely changes the load, so a test house usually has a near twin (the same house turned) in training, as in the paper's random folds.
- 768 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

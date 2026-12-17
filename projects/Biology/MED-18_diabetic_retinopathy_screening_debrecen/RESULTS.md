# MED-18: Diabetic retinopathy screening (Debrecen)

Run 2026-12-13 06:02 (0.8 min). 1,151 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Antal B., Hajdu A. (2014). An ensemble-based system for automatic screening of diabetic retinopathy. Knowledge-Based Systems 60, 20-27

## What was done, in order

1. **Split.** One random split (seed 0): 920 training items and 231 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5304; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7315, test **0.7229**.
- CFA's choice (chosen on training): **WRCP of ACD** (logistic regression, XGBoost, neural network (MLP)): training 0.7457, test **0.7359**.
- No skill on the test part (the training class shares): 0.5325.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0173, +0.0433]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7359 (logistic regression), best combination 0.7532 (WRCDS of ABD).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 2, behind in 4; mean difference **-0.0012** (sd 0.0198); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.10, p = 0.921: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+xgb+mlp, test 0.7403; difference [-0.0130, +0.0476]: no gain shown.

On the test part, 46 of 66 combinations score better than the best single model, and 23 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 11 | 10 of 11 |
| Diversity strength | 6 of 11 | 7 of 11 |
| Performance | 8 of 11 | 8 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7229 (mlp (ASC)) | mean 0.7273, range 0.6970 to 0.7532 |
| CFA's choice, test | 0.7359 (WRCP of lr+xgb+mlp) | mean 0.7261, range 0.6797 to 0.7619 |
| CFA minus best single | +0.0130, 95% CI [-0.0173, +0.0433] | mean -0.0012, sd 0.0198, range -0.0303 to +0.0260 |
| Verdict | no gain shown | CFA ahead in 5, tied in 2, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.10, p = 0.921: no gain shown |

Between splits the best single model's test accuracy moved over 0.0563 and the difference over 0.0563 (one split's 95% interval is 0.0941 wide on average). The best single model was among the selected models in 6 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.7229 | yes | WRCP of lr+xgb+mlp | 0.7359 | +0.0130 [-0.0173, +0.0433] | no gain shown | 3 of 10 | 70% |
| 1 | lr (ASC): 0.7446 | yes | WSCDS of lr+mlp | 0.7446 | +0.0000 [-0.0303, +0.0260] | no gain shown | 5 of 10 | 17% |
| 2 | lr (ASC): 0.7100 | no | WRCDS of xgb+mlp | 0.7143 | +0.0043 [-0.0433, +0.0563] | no gain shown | 3 of 10 | 35% |
| 3 | lr (ASC): 0.6970 | no | ARC of xgb+mlp | 0.6797 | -0.0173 [-0.0779, +0.0433] | no gain shown | 2 of 10 | 12% |
| 4 | lr (ASC): 0.7359 | no | ARC of svm+xgb+mlp | 0.7619 | +0.0260 [-0.0260, +0.0823] | no gain shown | 2 of 10 | 50% |
| 5 | mlp (ASC): 0.7100 | yes | WRCDS of lr+svm+xgb+mlp | 0.7186 | +0.0087 [-0.0346, +0.0476] | no gain shown | 3 of 10 | 47% |
| 6 | lr (ASC): 0.7316 | no | ARC of svm+xgb | 0.7013 | -0.0303 [-0.0866, +0.0260] | no gain shown | 2 of 10 | 0% |
| 7 | lr (ASC): 0.7143 | yes | WSCDS of lr+mlp | 0.7403 | +0.0260 [-0.0260, +0.0736] | no gain shown | 7 of 10 | 63% |
| 8 | mlp (ASC): 0.7316 | yes | WRCDS of xgb+mlp | 0.7186 | -0.0130 [-0.0476, +0.0260] | no gain shown | 2 of 10 | 21% |
| 9 | lr (ASC): 0.7489 | no | ARC of svm+xgb | 0.7186 | -0.0303 [-0.0909, +0.0261] | no gain shown | 3 of 10 | 15% |
| 10 | lr (ASC): 0.7532 | yes | ASC of lr+svm+xgb+mlp | 0.7532 | +0.0000 [-0.0519, +0.0519] | no gain shown | 3 of 10 | 41% |

## Beside the paper's numbers

| | Value |
|---|---|
| Antal & Hajdu 2014: an ensemble of classifiers on these features; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7229 |
| Ours: CFA's choice, chosen on training (test part) | 0.7359 |
| Ours over 11 splits: best single, mean | 0.7273 |
| Ours over 11 splits: CFA's choice, mean | 0.7261 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7315 | 0.7229 | [0.6667, 0.7750] | - |
| cfa | WRCP of lr, xgb, mlp | 0.7457 | 0.7359 | [0.6753, 0.7879] | [-0.0173, +0.0433] no gain shown |
| type:ASC | ASC of lr, xgb, mlp | 0.7424 | 0.7316 | [0.6753, 0.7879] | [-0.0260, +0.0433] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.7446 | 0.7359 | [0.6753, 0.7879] | [-0.0173, +0.0433] no gain shown |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.7380 | 0.7273 | [0.6710, 0.7792] | [-0.0303, +0.0390] no gain shown |
| type:WRCDS | WRCDS of lr, xgb, mlp | 0.7446 | 0.7316 | [0.6710, 0.7835] | [-0.0216, +0.0390] no gain shown |
| type:WSCP | WSCP of lr, xgb, mlp | 0.7424 | 0.7316 | [0.6753, 0.7879] | [-0.0260, +0.0433] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.7457 | 0.7359 | [0.6753, 0.7879] | [-0.0173, +0.0433] no gain shown |
| k2 | WRCDS of lr, xgb | 0.7424 | 0.7273 | [0.6667, 0.7793] | [-0.0433, +0.0519] no gain shown |
| k3 | WRCP of lr, xgb, mlp | 0.7457 | 0.7359 | [0.6753, 0.7879] | [-0.0173, +0.0433] no gain shown |
| k4 | WRCDS of lr, svm, xgb, mlp | 0.7435 | 0.7229 | [0.6623, 0.7749] | [-0.0346, +0.0346] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7261 | 0.7261 | 0.7359 | 0.7359 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6576 | 0.6576 | 0.6407 | 0.6407 | yes |  | 0.2 |
| SVM (RBF kernel) | kernel | 0.6924 | 0.6924 | 0.7143 | 0.7143 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.7120 | 0.7120 | 0.6797 | 0.6797 | yes | C | 1.1 |
| neural network (MLP) | neural network | 0.7315 | 0.7315 | 0.7229 | 0.7229 | yes | D | 2.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, svm, xgb, mlp | mlp (ASC): 0.8110 | WRCP of lr+xgb+mlp: 0.8132 | [-0.0240, +0.0278] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.2468 | WSCDS | -0.0087 |
| BD | svm, mlp | 0.2128 | ARC | +0.0130 |
| AB | lr, svm | 0.1777 | WSCDS | -0.0043 |
| AC | lr, xgb | 0.1576 | WRCDS | -0.0087 |
| AD | lr, mlp | 0.0981 | ASC | +0.0000 |
| CD | xgb, mlp | 0.0645 | WRCDS | +0.0260 |

## Notes

- 1,151 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

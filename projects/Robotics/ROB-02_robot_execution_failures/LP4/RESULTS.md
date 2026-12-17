# ROB-02: Robot execution failures, LP4: failures in approach to ungrasp position

Run 2026-12-13 06:28 (0.34 min). 117 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lopes L.S., Camarinha-Matos L.M. (1998). Feature transformation strategies for a robot learning problem. In Liu H., Motoda H. (eds), Feature Extraction, Construction and Selection, Springer, 375-391

## What was done, in order

1. **Split.** One random split (seed 0): 93 training items and 24 test items (90 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6129; 4 of 5 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 3 of 6; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8925, test **0.9167**.
- CFA's choice (chosen on training): **WSCDS of BCD** (SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9247, test **0.9167**.
- No skill on the test part (the training class shares): 0.6250.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9167 (XGBoost), best combination 0.9583 (WSCP of BC).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 9, behind in 1; mean difference **+0.0000** (sd 0.0186); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.00, p = 1.000: **no gain shown**.
- Reference without the selection (all 4 models, 66 combinations): CFA's choice WSCDS of svm+xgb+mlp, test 0.9167; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 6 of 66 combinations score better than the best single model, and 8 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 11 | 0 of 11 |
| Diversity strength | 2 of 11 | 0 of 11 |
| Performance | 3 of 11 | 0 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9167 (xgb (ASC)) | mean 0.8902, range 0.8333 to 0.9583 |
| CFA's choice, test | 0.9167 (WSCDS of svm+xgb+mlp) | mean 0.8902, range 0.8333 to 0.9583 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0000, sd 0.0186, range -0.0417 to +0.0417 |
| Verdict | no gain shown | CFA ahead in 1, tied in 9, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.00, p = 1.000: no gain shown |

Between splits the best single model's test accuracy moved over 0.1250 and the difference over 0.0833 (one split's 95% interval is 0.0417 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9167 | yes | WSCDS of svm+xgb+mlp | 0.9167 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 9% |
| 1 | xgb (ASC): 0.9583 | yes | WRCDS of lr+xgb | 0.9583 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 6 | 0% |
| 2 | xgb (ASC): 0.8750 | yes | WSCP of lr+svm+xgb | 0.8333 | -0.0417 [-0.2083, +0.1250] | no gain shown | 3 of 6 | 14% |
| 3 | xgb (ASC): 0.9167 | yes | ARC of svm+xgb | 0.9583 | +0.0417 [+0.0000, +0.1250] | no gain shown | 3 of 6 | 53% |
| 4 | xgb (ASC): 0.8333 | yes | ARC of svm+xgb | 0.8333 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 44% |
| 5 | xgb (ASC): 0.8333 | yes | ARC of svm+xgb | 0.8333 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 6 | 0% |
| 6 | xgb (ASC): 0.8750 | yes | ARC of svm+xgb | 0.8750 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 21% |
| 7 | xgb (ASC): 0.8333 | yes | ASC of xgb+mlp | 0.8333 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 6 | 33% |
| 8 | mlp (ASC): 0.8750 | yes | ARC of svm+xgb+mlp | 0.8750 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 6 | 36% |
| 9 | xgb (ASC): 0.9167 | yes | WSCP of svm+xgb | 0.9167 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 79% |
| 10 | mlp (ASC): 0.9583 | yes | WSCP of svm+xgb+mlp | 0.9583 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9167 |
| Ours: CFA's choice, chosen on training (test part) | 0.9167 |
| Ours over 11 splits: best single, mean | 0.8902 |
| Ours over 11 splits: CFA's choice, mean | 0.8902 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8925 | 0.9167 | [0.7917, 1.0000] | - |
| cfa | WSCDS of svm, xgb, mlp | 0.9247 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9140 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of svm, xgb | 0.9032 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of svm, xgb, mlp | 0.9247 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, svm, xgb | 0.8817 | 0.8750 | [0.7500, 1.0000] | [-0.1667, +0.0833] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9140 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb | 0.8817 | 0.8750 | [0.7500, 1.0000] | [-0.1667, +0.0833] no gain shown |
| k2 | ASC of xgb, mlp | 0.9140 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.9247 | 0.9167 | [0.7917, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9032 | 0.9167 | [0.7917, 1.0000] | [-0.1250, +0.1250] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7527 | 0.7527 | 0.7500 | 0.7500 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.4516 | 0.4516 | 0.5417 | 0.5417 | no |  | 0.0 |
| SVM (RBF kernel) | kernel | 0.7312 | 0.7312 | 0.7500 | 0.7500 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8925 | 0.8925 | 0.9167 | 0.9167 | yes | C | 0.8 |
| neural network (MLP) | neural network | 0.7849 | 0.7849 | 0.7500 | 0.7500 | yes | D | 0.4 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, xgb | 0.3272 | WSCDS | +0.0000 |
| CD | xgb, mlp | 0.3091 | ASC | +0.0000 |
| AB | lr, svm | 0.1966 | ARC | +0.0000 |
| BD | svm, mlp | 0.1921 | WRCDS | +0.0000 |
| BC | svm, xgb | 0.1699 | ARC | +0.0000 |
| AD | lr, mlp | 0.0484 | WRCDS | +0.0000 |

## Notes

- 117 items: tiny, so the test part has about 23 items and one split says little; 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

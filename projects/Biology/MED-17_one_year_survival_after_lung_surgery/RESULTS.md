# MED-17: One-year survival after lung surgery

Run 2026-12-13 06:01 (0.48 min). 470 rows. Measure: G-mean (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak J.M., Lubicz M., Świątek J. (2014). Boosted SVM for extracting rules from imbalanced data in application to prediction of the post-operative life expectancy in the lung cancer patients. Applied Soft Computing 14, 99-108

## What was done, in order

1. **Split.** One random split (seed 0): 376 training items and 94 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of G-mean: 0.0000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = XGBoost, C = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.6299, test **0.5574**.
- CFA's choice (chosen on training): **ARC of BC** (XGBoost, neural network (MLP)): training 0.6027, test **0.6036**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.2192, +0.3164]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6013 (XGBoost), best combination 0.6648 (WRCDS of AB).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0246** (sd 0.0960); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.44, p = 0.670: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+xgb, test 0.6409; difference [-0.1092, +0.3119]: no gain shown.

On the test part, 19 of 24 combinations score better than the best single model, and 16 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 4 | 3 of 4 |
| Diversity strength | 3 of 4 | 3 of 4 |
| Performance | 3 of 4 | 4 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5574 (lr (ASC)) | mean 0.5794, range 0.3942 to 0.6814 |
| CFA's choice, test | 0.6036 (ARC of xgb+mlp) | mean 0.6040, range 0.5227 to 0.6722 |
| CFA minus best single | +0.0461, 95% CI [-0.2192, +0.3164] | mean +0.0246, sd 0.0960, range -0.0689 to +0.2585 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.44, p = 0.670: no gain shown |

Between splits the best single model's test G-mean moved over 0.2872 and the difference over 0.3274 (one split's 95% interval is 0.3194 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.5574 | no | ARC of xgb+mlp | 0.6036 | +0.0461 [-0.2192, +0.3164] | no gain shown | 2 of 10 | 79% |
| 1 | lr (ASC): 0.6547 | yes | WSCP of lr+xgb | 0.6722 | +0.0175 [-0.1031, +0.1551] | no gain shown | 5 of 10 | 17% |
| 2 | lr (ASC): 0.5976 | yes | WRCDS of lr+xgb | 0.5420 | -0.0556 [-0.2114, +0.0831] | no gain shown | 2 of 10 | 17% |
| 3 | lr (ASC): 0.6614 | yes | WSCP of lr+knn+xgb | 0.6526 | -0.0088 [-0.1573, +0.1256] | no gain shown | 3 of 10 | 23% |
| 4 | xgb (ASC): 0.3942 | yes | ASC of lr+xgb | 0.6526 | +0.2585 [+0.0729, +0.5760] | beat the best single model | 7 of 10 | 100% |
| 5 | lr (ASC): 0.6094 | yes | ARC of lr+knn | 0.5542 | -0.0552 [-0.1799, +0.0727] | no gain shown | 3 of 10 | 5% |
| 6 | knn (ASC): 0.5590 | yes | ASC of lr+knn | 0.6409 | +0.0819 [-0.0256, +0.2258] | no gain shown | 6 of 10 | 94% |
| 7 | lr (ASC): 0.5916 | no | ARC of knn+svm+xgb+mlp | 0.5227 | -0.0689 [-0.2659, +0.1009] | no gain shown | 4 of 10 | 0% |
| 8 | lr (ASC): 0.5477 | no | WRCDS of svm+xgb | 0.6402 | +0.0925 [-0.0419, +0.2734] | no gain shown | 2 of 10 | 96% |
| 9 | lr (ASC): 0.6814 | yes | WRCDS of lr+xgb+mlp | 0.6268 | -0.0546 [-0.1154, +0.0000] | no gain shown | 6 of 10 | 0% |
| 10 | knn (ASC): 0.5184 | yes | WRCDS of lr+knn+svm+mlp | 0.5362 | +0.0178 [-0.1598, +0.1774] | no gain shown | 4 of 10 | 84% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2014: boosted SVM, G-mean; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.5574 |
| Ours: CFA's choice, chosen on training (test part) | 0.6036 |
| Ours over 11 splits: best single, mean | 0.5794 |
| Ours over 11 splits: CFA's choice, mean | 0.6040 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.6299 | 0.5574 | [0.3492, 0.7234] | - |
| cfa | ARC of xgb, mlp | 0.6027 | 0.6036 | [0.4159, 0.7350] | [-0.2192, +0.3164] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.5967 | 0.5809 | [0.3533, 0.7618] | [-0.2443, +0.2776] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.6027 | 0.6036 | [0.4159, 0.7350] | [-0.2192, +0.3164] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.5980 | 0.5809 | [0.3533, 0.7618] | [-0.2443, +0.2776] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.5971 | 0.5379 | [0.3220, 0.7067] | [-0.2756, +0.2331] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.5994 | 0.5809 | [0.3533, 0.7618] | [-0.2443, +0.2776] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.6011 | 0.6196 | [0.4799, 0.7333] | [-0.1541, +0.3283] no gain shown |
| k2 | ARC of xgb, mlp | 0.6027 | 0.6036 | [0.4159, 0.7350] | [-0.2192, +0.3164] no gain shown |
| k3 | ARC of svm, xgb, mlp | 0.5830 | 0.6339 | [0.4679, 0.7659] | [-0.1585, +0.3290] no gain shown |

## Every model

Training = out-of-fold G-mean; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6299 | 0.6299 | 0.5574 | 0.5574 | yes |  | 0.5 |
| nearest neighbours | neighbours | 0.5929 | 0.5929 | 0.4910 | 0.4910 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.5360 | 0.5360 | 0.5227 | 0.5227 | yes | A | 0.0 |
| XGBoost | boosted trees | 0.5997 | 0.5997 | 0.6013 | 0.6013 | yes | B | 1.0 |
| neural network (MLP) | neural network | 0.5502 | 0.5502 | 0.2739 | 0.2739 | yes | C | 2.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | svm, xgb, mlp | lr (ASC): 0.7036 | ARC of xgb+mlp: 0.6357 | [-0.2334, +0.0925] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | xgb, mlp | 0.3540 | ARC | +0.0022 |
| AB | svm, xgb | 0.2530 | WSCDS | +0.0478 |
| AC | svm, mlp | 0.1374 | WRCDS | +0.0379 |

## Notes

- The G-mean needs a cut: it is chosen on the training part's out-of-fold scores, as for every label measure.
- 470 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

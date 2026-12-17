# SWE-01: Defective software modules (NASA MW1)

Run 2026-12-13 07:37 (0.19 min). 253 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 202 training items and 51 test items (37 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = XGBoost, C = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples). 6 resamples miss a class, so the measure is undefined there; the intervals use the rest.
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.7081, test **0.7435**.
- CFA's choice (chosen on training): **ASC of AC** (SVM (RBF kernel), neural network (MLP)): training 0.7038, test **0.7696**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.2254, +0.3092]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7609 (SVM (RBF kernel)), best combination 0.8130 (WSCDS of ABC).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0294** (sd 0.0532); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.94, p = 0.367: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+svm, test 0.8391; difference [-0.0694, +0.3175]: no gain shown.

On the test part, 24 of 24 combinations score better than the best single model, and 17 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7435 (lr (ASC)) | mean 0.6111, range 0.3435 to 0.8870 |
| CFA's choice, test | 0.7696 (ASC of svm+mlp) | mean 0.6405, range 0.3543 to 0.8609 |
| CFA minus best single | +0.0261, 95% CI [-0.2254, +0.3092] | mean +0.0294, sd 0.0532, range -0.0261 to +0.1522 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.94, p = 0.367: no gain shown |

Between splits the best single model's test AUC moved over 0.5435 and the difference over 0.1783 (one split's 95% interval is 0.2580 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.7435 | no | ASC of svm+mlp | 0.7696 | +0.0261 [-0.2254, +0.3092] | no gain shown | 2 of 10 | 100% |
| 1 | knn (ASC): 0.6348 | yes | WSCDS of lr+knn | 0.6435 | +0.0087 [-0.0292, +0.0556] | no gain shown | 4 of 10 | 90% |
| 2 | knn (ASC): 0.7630 | yes | WSCP of lr+knn | 0.7783 | +0.0152 [-0.0261, +0.0585] | no gain shown | 6 of 10 | 75% |
| 3 | svm (ASC): 0.8870 | yes | WRCP of svm+mlp | 0.8609 | -0.0261 [-0.1064, +0.0371] | no gain shown | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.5391 | yes | WSCP of lr+knn+xgb+mlp | 0.6304 | +0.0913 [+0.0000, +0.2411] | no gain shown | 8 of 10 | 97% |
| 5 | lr (ASC): 0.5174 | yes | WSCP of lr+svm+xgb | 0.5261 | +0.0087 [-0.0976, +0.1074] | no gain shown | 2 of 10 | 83% |
| 6 | xgb (ASC): 0.3435 | yes | ARC of lr+xgb+mlp | 0.3543 | +0.0109 [-0.2435, +0.2665] | no gain shown | 3 of 10 | 61% |
| 7 | mlp (ASC): 0.5652 | yes | ARC of svm+mlp | 0.7174 | +0.1522 [+0.0000, +0.3268] | no gain shown | 2 of 10 | 100% |
| 8 | mlp (ASC): 0.6870 | no | ASC of lr+svm | 0.6826 | -0.0043 [-0.2449, +0.1880] | no gain shown | 3 of 10 | 92% |
| 9 | knn (ASC): 0.4674 | yes | WSCDS of lr+knn+svm | 0.5304 | +0.0630 [+0.0000, +0.1559] | no gain shown | 3 of 10 | 100% |
| 10 | svm (ASC): 0.5739 | yes | ASC of svm+xgb | 0.5522 | -0.0217 [-0.0915, +0.0278] | no gain shown | 3 of 10 | 86% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.7435 |
| Ours: CFA's choice, chosen on training (test part) | 0.7696 |
| Ours over 11 splits: best single, mean | 0.6111 |
| Ours over 11 splits: CFA's choice, mean | 0.6405 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.7081 | 0.7435 | [0.4600, 0.9796] | - |
| cfa | ASC of svm, mlp | 0.7038 | 0.7696 | [0.3812, 0.9792] | [-0.2254, +0.3092] no gain shown |
| type:ASC | ASC of svm, mlp | 0.7038 | 0.7696 | [0.3812, 0.9792] | [-0.2254, +0.3092] no gain shown |
| type:ARC | ARC of svm, mlp | 0.6914 | 0.7783 | [0.5449, 0.9609] | [-0.2768, +0.3400] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.7033 | 0.7696 | [0.3777, 0.9852] | [-0.2253, +0.3034] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.6902 | 0.7783 | [0.5449, 0.9609] | [-0.2768, +0.3400] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.7033 | 0.7739 | [0.3812, 0.9852] | [-0.2234, +0.3118] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.6902 | 0.7783 | [0.5449, 0.9609] | [-0.2768, +0.3400] no gain shown |
| k2 | ASC of svm, mlp | 0.7038 | 0.7696 | [0.3812, 0.9792] | [-0.2254, +0.3092] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.6965 | 0.8087 | [0.5598, 0.9796] | [-0.1000, +0.2986] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7081 | 0.7081 | 0.7435 | 0.7435 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.6808 | 0.6808 | 0.7326 | 0.7348 | yes |  | 0.0 |
| SVM (RBF kernel) | kernel | 0.6980 | 0.6980 | 0.7609 | 0.7609 | yes | A | 0.0 |
| XGBoost | boosted trees | 0.6434 | 0.6434 | 0.7478 | 0.7457 | yes | B | 0.5 |
| neural network (MLP) | neural network | 0.6616 | 0.6616 | 0.5609 | 0.5630 | yes | C | 0.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | svm, xgb, mlp | xgb (ASC): 0.2731 | ASC of svm+xgb+mlp: 0.3348 | [-0.2986, +0.5636] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, xgb | 0.1573 | WSCP | -0.0087 |
| BC | xgb, mlp | 0.1290 | ASC | +0.0217 |
| AC | svm, mlp | 0.1107 | ASC | +0.0087 |

## Notes

- 253 modules, 27 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

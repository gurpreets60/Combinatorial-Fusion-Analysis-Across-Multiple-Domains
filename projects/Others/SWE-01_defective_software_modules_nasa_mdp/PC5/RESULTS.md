# SWE-01: Defective software modules (NASA PC5)

Run 2026-12-13 07:47 (1.34 min). 1,711 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 1,368 training items and 343 test items (38 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7710, test **0.7828**.
- CFA's choice (chosen on training): **WSCP of ABC** (nearest neighbours, SVM (RBF kernel), XGBoost): training 0.7844, test **0.8030**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0005, +0.0431]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7929 (nearest neighbours), best combination 0.8116 (WRCDS of ABC).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0119** (sd 0.0190); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.07, p = 0.311: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+svm+xgb+mlp, test 0.8008; difference [-0.0016, +0.0399]: no gain shown.

On the test part, 24 of 24 combinations score better than the best single model, and 24 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7828 (xgb (ASC)) | mean 0.7798, range 0.7435 to 0.8185 |
| CFA's choice, test | 0.8030 (WSCP of knn+svm+xgb) | mean 0.7917, range 0.7392 to 0.8294 |
| CFA minus best single | +0.0202, 95% CI [+0.0005, +0.0431] | mean +0.0119, sd 0.0190, range -0.0242 to +0.0320 |
| Verdict | beat the best single model | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.07, p = 0.311: no gain shown |

Between splits the best single model's test AUC moved over 0.0750 and the difference over 0.0563 (one split's 95% interval is 0.0493 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7828 | yes | WSCP of knn+svm+xgb | 0.8030 | +0.0202 [+0.0005, +0.0431] | beat the best single model | 2 of 10 | 100% |
| 1 | knn (ASC): 0.7435 | yes | WRCDS of knn+xgb | 0.7506 | +0.0071 [-0.0105, +0.0251] | no gain shown | 3 of 10 | 82% |
| 2 | knn (ASC): 0.8185 | no | ASC of svm+xgb | 0.7996 | -0.0189 [-0.0596, +0.0206] | no gain shown | 2 of 10 | 12% |
| 3 | knn (ASC): 0.7716 | yes | WRCDS of knn+xgb | 0.7921 | +0.0205 [+0.0006, +0.0406] | beat the best single model | 3 of 10 | 80% |
| 4 | knn (ASC): 0.7634 | no | WSCDS of svm+xgb+mlp | 0.7392 | -0.0242 [-0.0596, +0.0131] | no gain shown | 2 of 10 | 0% |
| 5 | knn (ASC): 0.8179 | yes | ASC of knn+svm+xgb | 0.8294 | +0.0116 [-0.0093, +0.0344] | no gain shown | 2 of 10 | 75% |
| 6 | knn (ASC): 0.7802 | yes | WRCDS of knn+xgb | 0.8122 | +0.0320 [+0.0143, +0.0534] | beat the best single model | 3 of 10 | 70% |
| 7 | xgb (ASC): 0.7947 | yes | WSCDS of knn+svm+xgb | 0.7974 | +0.0027 [-0.0197, +0.0306] | no gain shown | 2 of 10 | 50% |
| 8 | knn (ASC): 0.7857 | yes | ASC of knn+svm+xgb | 0.8054 | +0.0197 [-0.0039, +0.0425] | no gain shown | 3 of 10 | 61% |
| 9 | xgb (ASC): 0.7651 | yes | WSCP of knn+svm+xgb | 0.7968 | +0.0316 [+0.0120, +0.0526] | beat the best single model | 3 of 10 | 97% |
| 10 | xgb (ASC): 0.7547 | yes | ARC of lr+knn+xgb | 0.7827 | +0.0280 [+0.0030, +0.0538] | beat the best single model | 3 of 10 | 86% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.7828 |
| Ours: CFA's choice, chosen on training (test part) | 0.8030 |
| Ours over 11 splits: best single, mean | 0.7798 |
| Ours over 11 splits: CFA's choice, mean | 0.7917 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7710 | 0.7828 | [0.7270, 0.8355] | - |
| cfa | WSCP of knn, svm, xgb | 0.7844 | 0.8030 | [0.7498, 0.8526] | [+0.0005, +0.0431] beat the best single model |
| type:ASC | ASC of knn, svm, xgb | 0.7843 | 0.8034 | [0.7500, 0.8531] | [+0.0002, +0.0438] beat the best single model |
| type:ARC | ARC of knn, xgb | 0.7828 | 0.8052 | [0.7530, 0.8533] | [+0.0005, +0.0455] beat the best single model |
| type:WSCDS | WSCDS of knn, svm, xgb | 0.7840 | 0.8036 | [0.7508, 0.8533] | [+0.0015, +0.0435] beat the best single model |
| type:WRCDS | WRCDS of knn, xgb | 0.7826 | 0.8047 | [0.7521, 0.8533] | [-0.0016, +0.0465] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb | 0.7844 | 0.8030 | [0.7498, 0.8526] | [+0.0005, +0.0431] beat the best single model |
| type:WRCP | WRCP of knn, xgb | 0.7828 | 0.8051 | [0.7525, 0.8531] | [+0.0004, +0.0456] beat the best single model |
| k2 | ASC of knn, xgb | 0.7835 | 0.7998 | [0.7457, 0.8495] | [-0.0026, +0.0388] no gain shown |
| k3 | WSCP of knn, svm, xgb | 0.7844 | 0.8030 | [0.7498, 0.8526] | [+0.0005, +0.0431] beat the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7326 | 0.7326 | 0.7516 | 0.7516 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.7672 | 0.7672 | 0.7929 | 0.7927 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.6967 | 0.6967 | 0.7584 | 0.7584 | yes | B | 0.2 |
| XGBoost | boosted trees | 0.7710 | 0.7710 | 0.7828 | 0.7830 | yes | C | 52.9 |
| neural network (MLP) | neural network | 0.7307 | 0.7307 | 0.7567 | 0.7569 | yes |  | 1.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | knn, svm, xgb | xgb (ASC): 0.3729 | WSCDS of knn+svm+xgb: 0.4173 | [-0.0326, +0.1210] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.2055 | WSCP | +0.0068 |
| AB | knn, svm | 0.1662 | WSCP | +0.0104 |
| AC | knn, xgb | 0.1203 | ASC | +0.0069 |

## Notes

- 1,711 modules, 471 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

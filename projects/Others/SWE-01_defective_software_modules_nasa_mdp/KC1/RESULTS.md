# SWE-01: Defective software modules (NASA KC1)

Run 2026-12-13 07:44 (0.6 min). 1,183 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 946 training items and 237 test items (21 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.6845, test **0.6818**.
- CFA's choice (chosen on training): **WSCP of ABC** (logistic regression, SVM (RBF kernel), XGBoost): training 0.6929, test **0.7386**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0059, +0.1174]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7246 (XGBoost), best combination 0.7529 (WRCP of BCD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0259** (sd 0.0129); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.43, p = 0.006: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+svm+xgb, test 0.7386; difference [+0.0059, +0.1174]: beat the best single model.

On the test part, 66 of 66 combinations score better than the best single model, and 45 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 11 of 11 |
| Diversity strength | 11 of 11 | 11 of 11 |
| Performance | 11 of 11 | 11 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6818 (lr (ASC)) | mean 0.6765, range 0.6128 to 0.7219 |
| CFA's choice, test | 0.7386 (WSCP of lr+svm+xgb) | mean 0.7023, range 0.6406 to 0.7444 |
| CFA minus best single | +0.0568, 95% CI [+0.0059, +0.1174] | mean +0.0259, sd 0.0129, range +0.0065 to +0.0568 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.43, p = 0.006: beat the best single model |

Between splits the best single model's test AUC moved over 0.1091 and the difference over 0.0504 (one split's 95% interval is 0.1035 wide on average). The best single model was among the selected models in 7 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.6818 | yes | WSCP of lr+svm+xgb | 0.7386 | +0.0568 [+0.0059, +0.1174] | beat the best single model | 3 of 10 | 100% |
| 1 | lr (ASC): 0.7101 | no | WSCP of svm+xgb+mlp | 0.7297 | +0.0196 [-0.0422, +0.0868] | no gain shown | 2 of 10 | 88% |
| 2 | mlp (ASC): 0.6749 | no | WSCDS of svm+xgb | 0.7021 | +0.0272 [-0.0434, +0.1016] | no gain shown | 2 of 10 | 75% |
| 3 | lr (ASC): 0.6625 | yes | WSCP of lr+knn+xgb+mlp | 0.6796 | +0.0172 [-0.0397, +0.0753] | no gain shown | 8 of 10 | 88% |
| 4 | xgb (ASC): 0.7219 | yes | WSCDS of lr+svm+xgb+mlp | 0.7444 | +0.0224 [-0.0162, +0.0651] | no gain shown | 8 of 10 | 94% |
| 5 | lr (ASC): 0.6959 | no | WSCP of svm+xgb+mlp | 0.7343 | +0.0384 [-0.0108, +0.0890] | no gain shown | 3 of 10 | 91% |
| 6 | xgb (ASC): 0.6128 | yes | ASC of svm+xgb+mlp | 0.6406 | +0.0277 [-0.0186, +0.0800] | no gain shown | 2 of 10 | 88% |
| 7 | lr (ASC): 0.6787 | no | ASC of knn+svm+xgb | 0.6997 | +0.0210 [-0.0561, +0.0958] | no gain shown | 2 of 10 | 100% |
| 8 | xgb (ASC): 0.6689 | yes | WSCP of svm+xgb | 0.6753 | +0.0065 [-0.0066, +0.0210] | no gain shown | 2 of 10 | 88% |
| 9 | mlp (ASC): 0.7052 | yes | WRCDS of svm+xgb+mlp | 0.7305 | +0.0254 [-0.0217, +0.0742] | no gain shown | 2 of 10 | 92% |
| 10 | xgb (ASC): 0.6284 | yes | ARC of svm+xgb+mlp | 0.6506 | +0.0222 [-0.0186, +0.0639] | no gain shown | 2 of 10 | 96% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.6818 |
| Ours: CFA's choice, chosen on training (test part) | 0.7386 |
| Ours over 11 splits: best single, mean | 0.6765 |
| Ours over 11 splits: CFA's choice, mean | 0.7023 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.6845 | 0.6818 | [0.5971, 0.7631] | - |
| cfa | WSCP of lr, svm, xgb | 0.6929 | 0.7386 | [0.6533, 0.8116] | [+0.0059, +0.1174] beat the best single model |
| type:ASC | ASC of lr, svm, xgb | 0.6925 | 0.7395 | [0.6543, 0.8122] | [+0.0063, +0.1194] beat the best single model |
| type:ARC | ARC of lr, xgb | 0.6882 | 0.7271 | [0.6412, 0.8029] | [+0.0066, +0.0874] beat the best single model |
| type:WSCDS | WSCDS of lr, svm | 0.6902 | 0.6920 | [0.6045, 0.7709] | [-0.0143, +0.0393] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.6915 | 0.7152 | [0.6274, 0.7931] | [+0.0078, +0.0608] beat the best single model |
| type:WSCP | WSCP of lr, svm, xgb | 0.6929 | 0.7386 | [0.6533, 0.8116] | [+0.0059, +0.1174] beat the best single model |
| type:WRCP | WRCP of lr, xgb | 0.6878 | 0.7283 | [0.6422, 0.8043] | [+0.0063, +0.0904] beat the best single model |
| k2 | WRCDS of lr, xgb | 0.6915 | 0.7152 | [0.6274, 0.7931] | [+0.0078, +0.0608] beat the best single model |
| k3 | WSCP of lr, svm, xgb | 0.6929 | 0.7386 | [0.6533, 0.8116] | [+0.0059, +0.1174] beat the best single model |
| k4 | WSCP of lr, svm, xgb, mlp | 0.6910 | 0.7332 | [0.6465, 0.8080] | [+0.0109, +0.0998] beat the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6845 | 0.6845 | 0.6818 | 0.6816 | yes | A | 1.2 |
| nearest neighbours | neighbours | 0.6405 | 0.6405 | 0.6622 | 0.6621 | yes |  | 0.0 |
| SVM (RBF kernel) | kernel | 0.6580 | 0.6580 | 0.7234 | 0.7235 | yes | B | 0.2 |
| XGBoost | boosted trees | 0.6538 | 0.6538 | 0.7246 | 0.7245 | yes | C | 58.4 |
| neural network (MLP) | neural network | 0.6479 | 0.6479 | 0.6846 | 0.6848 | yes | D | 1.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, svm, xgb, mlp | lr (ASC): 0.3419 | ARC of lr+xgb: 0.3662 | [-0.0861, +0.1413] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1677 | WRCP | +0.0254 |
| AC | lr, xgb | 0.1236 | WRCDS | -0.0094 |
| CD | xgb, mlp | 0.1034 | ASC | +0.0120 |
| BD | svm, mlp | 0.0761 | WSCDS | -0.0152 |
| AB | lr, svm | 0.0698 | WSCDS | -0.0314 |
| AD | lr, mlp | 0.0299 | WSCDS | +0.0036 |

## Notes

- 1,183 modules, 314 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

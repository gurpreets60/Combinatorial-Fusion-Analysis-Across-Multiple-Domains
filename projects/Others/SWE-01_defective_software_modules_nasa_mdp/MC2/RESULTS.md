# SWE-01: Defective software modules (NASA MC2)

Run 2026-12-13 07:37 (0.18 min). 125 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 100 training items and 25 test items (39 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7512, test **0.6319**.
- CFA's choice (chosen on training): **WSCDS of BDE** (nearest neighbours, XGBoost, neural network (MLP)): training 0.7763, test **0.6250**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1090, +0.0769]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7257 (nearest neighbours), best combination 0.6944 (ARC of AB).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 1, behind in 3; mean difference **+0.0227** (sd 0.0369); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.06, p = 0.316: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+xgb+mlp, test 0.6250; difference [-0.1090, +0.0769]: no gain shown.

On the test part, 48 of 156 combinations score better than the best single model, and 2 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 9 of 26 | 7 of 26 |
| Diversity strength | 9 of 26 | 7 of 26 |
| Performance | 9 of 26 | 7 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6319 (xgb (ASC)) | mean 0.6843, range 0.5000 to 0.7778 |
| CFA's choice, test | 0.6250 (WSCDS of knn+xgb+mlp) | mean 0.7071, range 0.5486 to 0.8125 |
| CFA minus best single | -0.0069, 95% CI [-0.1090, +0.0769] | mean +0.0227, sd 0.0369, range -0.0278 to +0.0833 |
| Verdict | no gain shown | CFA ahead in 7, tied in 1, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.06, p = 0.316: no gain shown |

Between splits the best single model's test AUC moved over 0.2778 and the difference over 0.1111 (one split's 95% interval is 0.2200 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.6319 | yes | WSCDS of knn+xgb+mlp | 0.6250 | -0.0069 [-0.1090, +0.0769] | no gain shown | 7 of 10 | 31% |
| 1 | xgb (ASC): 0.6736 | yes | ASC of knn+xgb+mlp | 0.7569 | +0.0833 [-0.0147, +0.1930] | no gain shown | 4 of 10 | 96% |
| 2 | knn (ASC): 0.7292 | yes | WRCDS of knn+xgb | 0.7361 | +0.0069 [-0.0764, +0.1026] | no gain shown | 6 of 10 | 98% |
| 3 | knn (ASC): 0.7222 | yes | WSCDS of knn+svm | 0.7569 | +0.0347 [-0.0417, +0.1347] | no gain shown | 2 of 10 | 100% |
| 4 | svm (ASC): 0.7222 | yes | WRCDS of svm+mlp | 0.6944 | -0.0278 [-0.1299, +0.0534] | no gain shown | 3 of 10 | 48% |
| 5 | xgb (ASC): 0.7083 | yes | WSCDS of xgb+mlp | 0.6875 | -0.0208 [-0.1039, +0.0417] | no gain shown | 5 of 10 | 84% |
| 6 | svm (ASC): 0.7153 | yes | WRCDS of knn+svm+mlp | 0.7500 | +0.0347 [+0.0000, +0.1067] | no gain shown | 4 of 10 | 88% |
| 7 | knn (ASC): 0.7361 | yes | WSCP of knn+svm+xgb | 0.8125 | +0.0764 [-0.0867, +0.2950] | no gain shown | 4 of 10 | 60% |
| 8 | lr (ASC): 0.6111 | yes | WSCDS of lr+xgb | 0.6319 | +0.0208 [-0.1474, +0.2361] | no gain shown | 9 of 10 | 100% |
| 9 | knn (ASC): 0.5000 | yes | ASC of knn+mlp | 0.5486 | +0.0486 [-0.0769, +0.1807] | no gain shown | 8 of 10 | 71% |
| 10 | svm (ASC): 0.7778 | yes | WRCDS of svm+xgb+mlp | 0.7778 | +0.0000 [-0.1090, +0.1029] | no gain shown | 5 of 10 | 17% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.6319 |
| Ours: CFA's choice, chosen on training (test part) | 0.6250 |
| Ours over 11 splits: best single, mean | 0.6843 |
| Ours over 11 splits: CFA's choice, mean | 0.7071 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7512 | 0.6319 | [0.3666, 0.8751] | - |
| cfa | WSCDS of knn, xgb, mlp | 0.7763 | 0.6250 | [0.3509, 0.8667] | [-0.1090, +0.0769] no gain shown |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.7749 | 0.6250 | [0.3717, 0.8529] | [-0.1600, +0.1229] no gain shown |
| type:ARC | ARC of knn, xgb | 0.7697 | 0.6528 | [0.3846, 0.8901] | [-0.0789, +0.1234] no gain shown |
| type:WSCDS | WSCDS of knn, xgb, mlp | 0.7763 | 0.6250 | [0.3509, 0.8667] | [-0.1090, +0.0769] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.7710 | 0.6528 | [0.3958, 0.8832] | [-0.0956, +0.1316] no gain shown |
| type:WSCP | WSCP of knn, xgb, mlp | 0.7754 | 0.6250 | [0.3509, 0.8667] | [-0.1090, +0.0769] no gain shown |
| type:WRCP | WRCP of knn, xgb | 0.7688 | 0.6528 | [0.3846, 0.8901] | [-0.0789, +0.1234] no gain shown |
| k2 | WSCDS of lr, xgb | 0.7710 | 0.5903 | [0.3193, 0.8333] | [-0.1691, +0.0556] no gain shown |
| k3 | WSCDS of knn, xgb, mlp | 0.7763 | 0.6250 | [0.3509, 0.8667] | [-0.1090, +0.0769] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.7754 | 0.6250 | [0.3654, 0.8534] | [-0.1558, +0.0975] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.7710 | 0.6111 | [0.3492, 0.8382] | [-0.1733, +0.1104] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7059 | 0.7059 | 0.5972 | 0.5938 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7451 | 0.7451 | 0.7222 | 0.7257 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7222 | 0.7222 | 0.6389 | 0.6493 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7512 | 0.7512 | 0.6319 | 0.6181 | yes | D | 0.4 |
| neural network (MLP) | neural network | 0.6866 | 0.6866 | 0.6181 | 0.6146 | yes | E | 1.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | knn (ASC): 0.2381 | WSCDS of lr+knn+xgb: 0.0965 | [-0.6458, +0.3359] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | xgb, mlp | 0.1419 | WSCP | +0.0069 |
| BD | knn, xgb | 0.1395 | WRCDS | -0.0694 |
| CD | svm, xgb | 0.1263 | ASC | -0.0208 |
| AE | lr, mlp | 0.1049 | WSCP | -0.0208 |
| AB | lr, knn | 0.0943 | WSCDS | -0.0417 |
| AC | lr, svm | 0.0871 | ASC | -0.0139 |
| BE | knn, mlp | 0.0684 | WSCP | -0.0556 |
| BC | knn, svm | 0.0586 | WSCDS | -0.0278 |
| AD | lr, xgb | 0.0546 | WSCDS | -0.0417 |
| CE | svm, mlp | 0.0388 | WSCP | -0.0208 |

## Notes

- 125 modules, 44 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

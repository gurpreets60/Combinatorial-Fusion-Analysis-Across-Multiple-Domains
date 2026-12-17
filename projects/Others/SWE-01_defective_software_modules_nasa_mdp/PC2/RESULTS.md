# SWE-01: Defective software modules (NASA PC2)

Run 2026-12-13 07:43 (0.46 min). 745 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 596 training items and 149 test items (36 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples). 46 resamples miss a class, so the measure is undefined there; the intervals use the rest.
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8318, test **0.9041**.
- CFA's choice (chosen on training): **WSCDS of BCDE** (nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.8646, test **0.9201**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0608, +0.1285]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9041 (SVM (RBF kernel)), best combination 0.9772 (WRCP of CE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0187** (sd 0.0908); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.35, p = 0.732: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+svm+xgb+mlp, test 0.9201; difference [-0.0608, +0.1285]: no gain shown.

On the test part, 116 of 156 combinations score better than the best single model, and 140 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 15 of 26 | 24 of 26 |
| Diversity strength | 15 of 26 | 23 of 26 |
| Performance | 15 of 26 | 24 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9041 (svm (ASC)) | mean 0.7951, range 0.6187 to 0.9201 |
| CFA's choice, test | 0.9201 (WSCDS of knn+svm+xgb+mlp) | mean 0.8138, range 0.6393 to 0.9338 |
| CFA minus best single | +0.0160, 95% CI [-0.0608, +0.1285] | mean +0.0187, sd 0.0908, range -0.1735 to +0.1781 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.35, p = 0.732: no gain shown |

Between splits the best single model's test AUC moved over 0.3014 and the difference over 0.3516 (one split's 95% interval is 0.2456 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9041 | yes | WSCDS of knn+svm+xgb+mlp | 0.9201 | +0.0160 [-0.0608, +0.1285] | no gain shown | 5 of 10 | 74% |
| 1 | svm (ASC): 0.9201 | yes | WSCDS of svm+xgb | 0.9247 | +0.0046 [-0.0541, +0.0608] | no gain shown | 3 of 10 | 56% |
| 2 | xgb (ASC): 0.8995 | yes | WSCP of lr+knn+xgb+mlp | 0.8744 | -0.0251 [-0.2095, +0.1689] | no gain shown | 8 of 10 | 66% |
| 3 | lr (ASC): 0.8265 | yes | WSCP of lr+xgb | 0.8402 | +0.0137 [-0.0204, +0.0608] | no gain shown | 5 of 10 | 58% |
| 4 | lr (ASC): 0.6233 | yes | WSCP of lr+knn+xgb | 0.7740 | +0.1507 [-0.1898, +0.6284] | no gain shown | 5 of 10 | 96% |
| 5 | svm (ASC): 0.6895 | yes | ASC of lr+svm | 0.7078 | +0.0183 [-0.0340, +0.0884] | no gain shown | 5 of 10 | 92% |
| 6 | svm (ASC): 0.7534 | yes | ASC of lr+svm+xgb | 0.7648 | +0.0114 [-0.0686, +0.1150] | no gain shown | 5 of 10 | 58% |
| 7 | svm (ASC): 0.9201 | yes | ARC of lr+svm | 0.9338 | +0.0137 [-0.0405, +0.0612] | no gain shown | 5 of 10 | 38% |
| 8 | xgb (ASC): 0.6187 | yes | WSCP of lr+knn+xgb | 0.7968 | +0.1781 [-0.0068, +0.3824] | no gain shown | 8 of 10 | 100% |
| 9 | xgb (ASC): 0.8128 | yes | WSCDS of lr+knn+xgb | 0.6393 | -0.1735 [-0.2415, -0.1156] | worse than the best single model | 8 of 10 | 1% |
| 10 | lr (ASC): 0.7785 | yes | WSCDS of lr+knn+mlp | 0.7763 | -0.0023 [-0.0880, +0.1088] | no gain shown | 8 of 10 | 83% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.9041 |
| Ours: CFA's choice, chosen on training (test part) | 0.9201 |
| Ours over 11 splits: best single, mean | 0.7951 |
| Ours over 11 splits: CFA's choice, mean | 0.8138 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8318 | 0.9041 | [0.8108, 0.9791] | - |
| cfa | WSCDS of knn, svm, xgb, mlp | 0.8646 | 0.9201 | [0.8378, 0.9730] | [-0.0608, +0.1285] no gain shown |
| type:ASC | ASC of knn, svm, xgb | 0.8621 | 0.9041 | [0.8229, 0.9655] | [-0.0744, +0.0952] no gain shown |
| type:ARC | ARC of lr, knn, svm | 0.8444 | 0.9087 | [0.8579, 0.9529] | [-0.0609, +0.0680] no gain shown |
| type:WSCDS | WSCDS of knn, svm, xgb, mlp | 0.8646 | 0.9201 | [0.8378, 0.9730] | [-0.0608, +0.1285] no gain shown |
| type:WRCDS | WRCDS of knn, svm | 0.8365 | 0.9178 | [0.8517, 0.9797] | [-0.0270, +0.0676] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb | 0.8623 | 0.9041 | [0.8229, 0.9655] | [-0.0744, +0.0952] no gain shown |
| type:WRCP | WRCP of lr, knn, svm | 0.8433 | 0.9087 | [0.8579, 0.9529] | [-0.0609, +0.0680] no gain shown |
| k2 | WSCDS of svm, mlp | 0.8580 | 0.9521 | [0.8918, 0.9932] | [-0.0136, +0.1554] no gain shown |
| k3 | WSCP of knn, svm, xgb | 0.8623 | 0.9041 | [0.8229, 0.9655] | [-0.0744, +0.0952] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.8646 | 0.9201 | [0.8378, 0.9730] | [-0.0608, +0.1285] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.8620 | 0.9155 | [0.8462, 0.9658] | [-0.0541, +0.1082] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7719 | 0.7719 | 0.8721 | 0.8721 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.7384 | 0.7384 | 0.7637 | 0.7637 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.8318 | 0.8318 | 0.9041 | 0.9018 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7538 | 0.7538 | 0.8813 | 0.8813 | yes | D | 0.9 |
| neural network (MLP) | neural network | 0.7358 | 0.7358 | 0.8425 | 0.8459 | yes | E | 1.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.2386 | ARC of lr+xgb+mlp: -0.0118 | [-0.6745, +0.0217] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1947 | ASC | +0.0320 |
| AC | lr, svm | 0.1897 | ARC | +0.0034 |
| BC | knn, svm | 0.1734 | WRCP | +0.0091 |
| CE | svm, mlp | 0.1643 | WSCDS | +0.0479 |
| AB | lr, knn | 0.0845 | WSCP | +0.0274 |
| BD | knn, xgb | 0.0803 | WSCP | +0.0137 |
| DE | xgb, mlp | 0.0518 | WRCP | +0.0251 |
| AE | lr, mlp | 0.0507 | ARC | +0.0479 |
| BE | knn, mlp | 0.0476 | ASC | +0.0342 |
| AD | lr, xgb | 0.0281 | WSCP | +0.0046 |

## Notes

- 745 modules, 16 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

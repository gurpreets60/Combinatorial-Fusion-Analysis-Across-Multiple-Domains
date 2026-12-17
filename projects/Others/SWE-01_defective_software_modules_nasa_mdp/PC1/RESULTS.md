# SWE-01: Defective software modules (NASA PC1)

Run 2026-12-13 07:43 (2.05 min). 705 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 564 training items and 141 test items (37 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8229, test **0.8818**.
- CFA's choice (chosen on training): **WSCDS of ABDE** (logistic regression, nearest neighbours, XGBoost, neural network (MLP)): training 0.8390, test **0.8508**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1001, +0.0313]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8821 (XGBoost), best combination 0.8934 (ASC of CE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0164** (sd 0.0334); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.84, p = 0.420: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+xgb+mlp, test 0.8508; difference [-0.1001, +0.0313]: no gain shown.

On the test part, 16 of 156 combinations score better than the best single model, and 48 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 1 of 26 |
| Diversity strength | 4 of 26 | 2 of 26 |
| Performance | 4 of 26 | 1 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8818 (xgb (ASC)) | mean 0.8625, range 0.8211 to 0.9109 |
| CFA's choice, test | 0.8508 (WSCDS of lr+knn+xgb+mlp) | mean 0.8789, range 0.8204 to 0.9296 |
| CFA minus best single | -0.0310, 95% CI [-0.1001, +0.0313] | mean +0.0164, sd 0.0334, range -0.0310 to +0.0769 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.84, p = 0.420: no gain shown |

Between splits the best single model's test AUC moved over 0.0898 and the difference over 0.1079 (one split's 95% interval is 0.1162 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8818 | yes | WSCDS of lr+knn+xgb+mlp | 0.8508 | -0.0310 [-0.1001, +0.0313] | no gain shown | 6 of 10 | 10% |
| 1 | xgb (ASC): 0.8895 | yes | ARC of lr+knn+svm+xgb | 0.9008 | +0.0113 [-0.0231, +0.0546] | no gain shown | 7 of 10 | 72% |
| 2 | xgb (ASC): 0.8960 | yes | ARC of knn+xgb | 0.9076 | +0.0116 [-0.0244, +0.0448] | no gain shown | 2 of 10 | 25% |
| 3 | xgb (ASC): 0.8527 | yes | ARC of lr+knn+svm+xgb | 0.9212 | +0.0685 [+0.0160, +0.1350] | beat the best single model | 6 of 10 | 100% |
| 4 | xgb (ASC): 0.8236 | yes | WRCP of lr+knn+svm+xgb+mlp | 0.8204 | -0.0032 [-0.0623, +0.0580] | no gain shown | 6 of 10 | 8% |
| 5 | xgb (ASC): 0.9096 | yes | ASC of lr+knn+xgb+mlp | 0.9296 | +0.0200 [-0.0426, +0.0823] | no gain shown | 6 of 10 | 56% |
| 6 | xgb (ASC): 0.9109 | yes | ASC of lr+xgb | 0.8837 | -0.0271 [-0.0733, +0.0203] | no gain shown | 3 of 10 | 62% |
| 7 | lr (ASC): 0.8211 | yes | ASC of lr+xgb | 0.8979 | +0.0769 [-0.0115, +0.2176] | no gain shown | 2 of 10 | 100% |
| 8 | lr (ASC): 0.8256 | yes | WRCDS of lr+knn+xgb | 0.8540 | +0.0284 [-0.0405, +0.0874] | no gain shown | 6 of 10 | 100% |
| 9 | xgb (ASC): 0.8307 | yes | WRCDS of svm+xgb | 0.8388 | +0.0081 [-0.0511, +0.0600] | no gain shown | 2 of 10 | 88% |
| 10 | xgb (ASC): 0.8463 | yes | ARC of knn+xgb | 0.8634 | +0.0171 [-0.0179, +0.0561] | no gain shown | 6 of 10 | 98% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.8818 |
| Ours: CFA's choice, chosen on training (test part) | 0.8508 |
| Ours over 11 splits: best single, mean | 0.8625 |
| Ours over 11 splits: CFA's choice, mean | 0.8789 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8229 | 0.8818 | [0.7873, 0.9522] | - |
| cfa | WSCDS of lr, knn, xgb, mlp | 0.8390 | 0.8508 | [0.7407, 0.9451] | [-0.1001, +0.0313] no gain shown |
| type:ASC | ASC of lr, knn, xgb, mlp | 0.8384 | 0.8488 | [0.7376, 0.9443] | [-0.1059, +0.0328] no gain shown |
| type:ARC | ARC of lr, knn, xgb | 0.8302 | 0.8456 | [0.7336, 0.9405] | [-0.1086, +0.0235] no gain shown |
| type:WSCDS | WSCDS of lr, knn, xgb, mlp | 0.8390 | 0.8508 | [0.7407, 0.9451] | [-0.1001, +0.0313] no gain shown |
| type:WRCDS | WRCDS of lr, knn, xgb | 0.8290 | 0.8398 | [0.7266, 0.9352] | [-0.1206, +0.0221] no gain shown |
| type:WSCP | WSCP of lr, knn, xgb, mlp | 0.8390 | 0.8475 | [0.7365, 0.9443] | [-0.1086, +0.0301] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.8299 | 0.8443 | [0.7314, 0.9399] | [-0.1111, +0.0226] no gain shown |
| k2 | WSCDS of lr, xgb | 0.8335 | 0.8353 | [0.7249, 0.9252] | [-0.1095, +0.0122] no gain shown |
| k3 | WSCDS of lr, xgb, mlp | 0.8378 | 0.8366 | [0.7273, 0.9267] | [-0.1287, +0.0338] no gain shown |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.8390 | 0.8508 | [0.7407, 0.9451] | [-0.1001, +0.0313] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8327 | 0.8708 | [0.7665, 0.9511] | [-0.0573, +0.0361] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8013 | 0.8013 | 0.7209 | 0.7216 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7815 | 0.7815 | 0.8456 | 0.8456 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7560 | 0.7560 | 0.8172 | 0.8162 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.8229 | 0.8229 | 0.8818 | 0.8821 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.7461 | 0.7461 | 0.7926 | 0.7926 | yes | E | 1.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | knn (ASC): 0.3859 | ARC of lr+knn+svm+xgb: 0.3383 | [-0.1675, +0.0960] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1640 | WRCDS | -0.0032 |
| CE | svm, mlp | 0.1363 | WSCP | +0.0756 |
| AC | lr, svm | 0.1273 | WRCDS | -0.0291 |
| BC | knn, svm | 0.1183 | WSCDS | +0.0226 |
| BD | knn, xgb | 0.0933 | ARC | +0.0032 |
| BE | knn, mlp | 0.0573 | WSCP | +0.0149 |
| AD | lr, xgb | 0.0540 | WSCDS | -0.0465 |
| AB | lr, knn | 0.0510 | WSCP | -0.0110 |
| DE | xgb, mlp | 0.0463 | WSCDS | -0.0174 |
| AE | lr, mlp | 0.0355 | WSCP | -0.0252 |

## Notes

- 705 modules, 61 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

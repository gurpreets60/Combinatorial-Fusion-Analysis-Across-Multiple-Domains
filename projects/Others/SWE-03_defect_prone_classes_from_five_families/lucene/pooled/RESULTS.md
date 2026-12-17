# SWE-03: Defect-prone classes, Lucene, all inputs pooled (five models)

Run 2026-12-14 18:39 (0.77 min). 691 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 552 training items and 139 test items (76 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7796, test **0.7973**.
- CFA's choice (chosen on training): **WRCDS of BCE** (nearest neighbours, SVM (RBF kernel), neural network (MLP)): training 0.8059, test **0.8022**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1000, +0.1181]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8242 (XGBoost), best combination 0.8370 (ASC of ABE).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0171** (sd 0.0236); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.24, p = 0.244: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of knn+svm+mlp, test 0.8022; difference [-0.1000, +0.1181]: no gain shown.

On the test part, 100 of 156 combinations score better than the best single model, and 48 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 19 of 26 |
| Diversity strength | 12 of 26 | 22 of 26 |
| Performance | 15 of 26 | 19 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7973 (mlp (ASC)) | mean 0.7656, range 0.7186 to 0.8217 |
| CFA's choice, test | 0.8022 (WRCDS of knn+svm+mlp) | mean 0.7827, range 0.7179 to 0.8327 |
| CFA minus best single | +0.0049, 95% CI [-0.1000, +0.1181] | mean +0.0171, sd 0.0236, range -0.0305 to +0.0525 |
| Verdict | no gain shown | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.24, p = 0.244: no gain shown |

Between splits the best single model's test AUC moved over 0.1032 and the difference over 0.0830 (one split's 95% interval is 0.1380 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.7973 | yes | WRCDS of knn+svm+mlp | 0.8022 | +0.0049 [-0.1000, +0.1181] | no gain shown | 6 of 10 | 64% |
| 1 | xgb (ASC): 0.7466 | yes | WSCP of lr+xgb+mlp | 0.7772 | +0.0305 [-0.0531, +0.1355] | no gain shown | 5 of 10 | 49% |
| 2 | xgb (ASC): 0.7637 | yes | WRCP of svm+xgb+mlp | 0.8059 | +0.0421 [-0.0299, +0.1137] | no gain shown | 5 of 10 | 69% |
| 3 | xgb (ASC): 0.7485 | yes | WSCP of lr+knn+xgb+mlp | 0.8010 | +0.0525 [-0.0509, +0.1667] | no gain shown | 4 of 10 | 89% |
| 4 | xgb (ASC): 0.8217 | yes | ARC of knn+xgb | 0.8327 | +0.0110 [-0.0353, +0.0554] | no gain shown | 5 of 10 | 90% |
| 5 | xgb (ASC): 0.7186 | yes | ARC of knn+xgb+mlp | 0.7436 | +0.0250 [-0.0164, +0.0703] | no gain shown | 7 of 10 | 96% |
| 6 | xgb (ASC): 0.8168 | yes | WRCDS of knn+xgb | 0.8223 | +0.0055 [-0.0309, +0.0443] | no gain shown | 4 of 10 | 64% |
| 7 | xgb (ASC): 0.7234 | yes | ASC of lr+knn+xgb+mlp | 0.7485 | +0.0250 [-0.0520, +0.0938] | no gain shown | 5 of 10 | 41% |
| 8 | knn (ASC): 0.8077 | yes | ASC of lr+knn+svm+mlp | 0.7772 | -0.0305 [-0.1145, +0.0496] | no gain shown | 5 of 10 | 4% |
| 9 | xgb (ASC): 0.7259 | yes | WRCDS of knn+xgb | 0.7179 | -0.0079 [-0.0481, +0.0334] | no gain shown | 5 of 10 | 79% |
| 10 | xgb (ASC): 0.7509 | yes | WRCDS of lr+knn+xgb+mlp | 0.7808 | +0.0299 [-0.0203, +0.0861] | no gain shown | 4 of 10 | 73% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7796 | 0.7973 | [0.6124, 0.9328] | - |
| cfa | WRCDS of knn, svm, mlp | 0.8059 | 0.8022 | [0.6473, 0.9229] | [-0.1000, +0.1181] no gain shown |
| type:ASC | ASC of lr, knn, mlp | 0.7980 | 0.8370 | [0.6958, 0.9418] | [-0.0646, +0.1608] no gain shown |
| type:ARC | ARC of knn, svm, mlp | 0.7981 | 0.7833 | [0.6003, 0.9198] | [-0.1628, +0.1292] no gain shown |
| type:WSCDS | WSCDS of lr, knn, mlp | 0.7962 | 0.8358 | [0.6939, 0.9418] | [-0.0697, +0.1621] no gain shown |
| type:WRCDS | WRCDS of knn, svm, mlp | 0.8059 | 0.8022 | [0.6473, 0.9229] | [-0.1000, +0.1181] no gain shown |
| type:WSCP | WSCP of lr, knn, mlp | 0.7986 | 0.8370 | [0.6962, 0.9403] | [-0.0625, +0.1565] no gain shown |
| type:WRCP | WRCP of knn, svm, mlp | 0.7972 | 0.7821 | [0.5977, 0.9191] | [-0.1659, +0.1287] no gain shown |
| k2 | WRCDS of svm, mlp | 0.8004 | 0.7979 | [0.6272, 0.9263] | [-0.0838, +0.0791] no gain shown |
| k3 | WRCDS of knn, svm, mlp | 0.8059 | 0.8022 | [0.6473, 0.9229] | [-0.1000, +0.1181] no gain shown |
| k4 | WRCDS of knn, svm, xgb, mlp | 0.7995 | 0.8187 | [0.6794, 0.9279] | [-0.0810, +0.1304] no gain shown |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.7974 | 0.8278 | [0.6850, 0.9375] | [-0.0846, +0.1546] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7405 | 0.7405 | 0.8181 | 0.8172 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7431 | 0.7431 | 0.7473 | 0.7476 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7591 | 0.7591 | 0.7253 | 0.7253 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7578 | 0.7578 | 0.8236 | 0.8242 | yes | D | 1.5 |
| neural network (MLP) | neural network | 0.7796 | 0.7796 | 0.7973 | 0.7967 | yes | E | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | svm (ASC): 0.4205 | WSCDS of knn+svm+mlp: 0.4502 | [-0.0168, +0.0885] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2029 | ARC | -0.0223 |
| BC | knn, svm | 0.1715 | WSCP | +0.0177 |
| AC | lr, svm | 0.1618 | ASC | -0.0507 |
| CE | svm, mlp | 0.1557 | WRCDS | +0.0006 |
| AB | lr, knn | 0.0980 | WSCP | +0.0031 |
| AD | lr, xgb | 0.0782 | ASC | -0.0085 |
| BD | knn, xgb | 0.0724 | ARC | -0.0119 |
| AE | lr, mlp | 0.0603 | WSCP | +0.0043 |
| DE | xgb, mlp | 0.0588 | WRCDS | +0.0073 |
| BE | knn, mlp | 0.0425 | ARC | -0.0064 |

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

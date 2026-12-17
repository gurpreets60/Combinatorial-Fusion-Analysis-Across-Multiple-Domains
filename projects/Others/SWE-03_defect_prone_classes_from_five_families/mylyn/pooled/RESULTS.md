# SWE-03: Defect-prone classes, Mylyn, all inputs pooled (five models)

Run 2026-12-14 18:46 (1.99 min). 1,862 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 1,489 training items and 373 test items (76 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8425, test **0.8336**.
- CFA's choice (chosen on training): **ARC of ABD** (logistic regression, nearest neighbours, XGBoost): training 0.8488, test **0.8351**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0216, +0.0220]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8338 (XGBoost), best combination 0.8353 (ARC of AD).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 0, behind in 8; mean difference **-0.0053** (sd 0.0090); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.00, p = 0.340: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+knn+xgb, test 0.8351; difference [-0.0216, +0.0220]: no gain shown.

On the test part, 4 of 66 combinations score better than the best single model, and 28 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 2 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 2 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8336 (xgb (ASC)) | mean 0.8322, range 0.7889 to 0.8758 |
| CFA's choice, test | 0.8351 (ARC of lr+knn+xgb) | mean 0.8270, range 0.7902 to 0.8713 |
| CFA minus best single | +0.0015, 95% CI [-0.0216, +0.0220] | mean -0.0053, sd 0.0090, range -0.0134 to +0.0146 |
| Verdict | no gain shown | CFA ahead in 3, tied in 0, behind in 8 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.00, p = 0.340: no gain shown |

Between splits the best single model's test AUC moved over 0.0869 and the difference over 0.0279 (one split's 95% interval is 0.0549 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8336 | yes | ARC of lr+knn+xgb | 0.8351 | +0.0015 [-0.0216, +0.0220] | no gain shown | 3 of 10 | 6% |
| 1 | xgb (ASC): 0.8087 | yes | WSCP of lr+svm+xgb | 0.7987 | -0.0100 [-0.0488, +0.0234] | no gain shown | 2 of 10 | 33% |
| 2 | xgb (ASC): 0.8758 | yes | ARC of lr+knn+xgb | 0.8661 | -0.0097 [-0.0403, +0.0187] | no gain shown | 3 of 10 | 5% |
| 3 | xgb (ASC): 0.8515 | yes | ARC of knn+xgb | 0.8436 | -0.0079 [-0.0283, +0.0111] | no gain shown | 2 of 10 | 25% |
| 4 | xgb (ASC): 0.8364 | yes | WSCDS of lr+xgb | 0.8235 | -0.0128 [-0.0472, +0.0234] | no gain shown | 2 of 10 | 0% |
| 5 | xgb (ASC): 0.7889 | yes | WSCDS of lr+xgb | 0.8035 | +0.0146 [-0.0181, +0.0463] | no gain shown | 3 of 10 | 95% |
| 6 | xgb (ASC): 0.8377 | yes | WRCDS of svm+xgb | 0.8314 | -0.0063 [-0.0282, +0.0157] | no gain shown | 2 of 10 | 38% |
| 7 | xgb (ASC): 0.8645 | yes | WSCDS of lr+svm+xgb+mlp | 0.8713 | +0.0068 [-0.0156, +0.0304] | no gain shown | 3 of 10 | 38% |
| 8 | xgb (ASC): 0.8009 | yes | WSCDS of lr+xgb | 0.7902 | -0.0106 [-0.0443, +0.0249] | no gain shown | 2 of 10 | 8% |
| 9 | xgb (ASC): 0.8349 | yes | ARC of knn+xgb | 0.8251 | -0.0099 [-0.0322, +0.0107] | no gain shown | 3 of 10 | 14% |
| 10 | xgb (ASC): 0.8217 | yes | WSCDS of lr+xgb | 0.8084 | -0.0134 [-0.0392, +0.0134] | no gain shown | 2 of 10 | 46% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8425 | 0.8336 | [0.7780, 0.8875] | - |
| cfa | ARC of lr, knn, xgb | 0.8488 | 0.8351 | [0.7752, 0.8878] | [-0.0216, +0.0220] no gain shown |
| type:ASC | ASC of lr, knn, xgb | 0.8444 | 0.8165 | [0.7526, 0.8737] | [-0.0476, +0.0096] no gain shown |
| type:ARC | ARC of lr, knn, xgb | 0.8488 | 0.8351 | [0.7752, 0.8878] | [-0.0216, +0.0220] no gain shown |
| type:WSCDS | WSCDS of lr, knn, xgb | 0.8451 | 0.8183 | [0.7551, 0.8741] | [-0.0448, +0.0100] no gain shown |
| type:WRCDS | WRCDS of lr, knn, xgb | 0.8478 | 0.8331 | [0.7724, 0.8854] | [-0.0253, +0.0218] no gain shown |
| type:WSCP | WSCP of lr, knn, xgb | 0.8445 | 0.8168 | [0.7531, 0.8737] | [-0.0472, +0.0097] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.8487 | 0.8348 | [0.7744, 0.8877] | [-0.0225, +0.0219] no gain shown |
| k2 | ARC of knn, xgb | 0.8449 | 0.8265 | [0.7671, 0.8796] | [-0.0240, +0.0098] no gain shown |
| k3 | ARC of lr, knn, xgb | 0.8488 | 0.8351 | [0.7752, 0.8878] | [-0.0216, +0.0220] no gain shown |
| k4 | WRCDS of lr, knn, svm, xgb | 0.8437 | 0.8316 | [0.7720, 0.8831] | [-0.0288, +0.0207] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8085 | 0.8085 | 0.8023 | 0.8022 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8046 | 0.8046 | 0.7767 | 0.7766 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7694 | 0.7694 | 0.7708 | 0.7708 | yes | C | 0.3 |
| XGBoost | boosted trees | 0.8425 | 0.8425 | 0.8336 | 0.8338 | yes | D | 7.1 |
| neural network (MLP) | neural network | 0.8034 | 0.8034 | 0.7926 | 0.7924 | yes |  | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb | xgb (ASC): 0.4033 | WSCDS of lr+xgb: 0.4276 | [-0.0321, +0.0655] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1252 | WRCDS | -0.0106 |
| AC | lr, svm | 0.0955 | WSCP | +0.0053 |
| BD | knn, xgb | 0.0840 | ARC | -0.0071 |
| BC | knn, svm | 0.0706 | WSCDS | +0.0212 |
| AD | lr, xgb | 0.0645 | WSCDS | -0.0099 |
| AB | lr, knn | 0.0549 | WSCDS | +0.0017 |

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

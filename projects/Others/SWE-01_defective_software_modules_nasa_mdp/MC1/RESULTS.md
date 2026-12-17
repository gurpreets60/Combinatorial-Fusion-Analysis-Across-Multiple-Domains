# SWE-01: Defective software modules (NASA MC1)

Run 2026-12-13 07:50 (3.19 min). 1,988 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 1,590 training items and 398 test items (38 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8694, test **0.8235**.
- CFA's choice (chosen on training): **ARC of BD** (nearest neighbours, XGBoost): training 0.8707, test **0.8338**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0102, +0.0371]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8235 (XGBoost), best combination 0.8615 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 0, behind in 6; mean difference **+0.0102** (sd 0.0261); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.67, p = 0.520: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of knn+xgb, test 0.8338; difference [-0.0102, +0.0371]: no gain shown.

On the test part, 30 of 156 combinations score better than the best single model, and 53 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 5 of 26 |
| Diversity strength | 5 of 26 | 7 of 26 |
| Performance | 5 of 26 | 4 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8235 (xgb (ASC)) | mean 0.8436, range 0.7306 to 0.9526 |
| CFA's choice, test | 0.8338 (ARC of knn+xgb) | mean 0.8538, range 0.7311 to 0.9462 |
| CFA minus best single | +0.0103, 95% CI [-0.0102, +0.0371] | mean +0.0102, sd 0.0261, range -0.0189 to +0.0568 |
| Verdict | no gain shown | CFA ahead in 5, tied in 0, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.67, p = 0.520: no gain shown |

Between splits the best single model's test AUC moved over 0.2219 and the difference over 0.0757 (one split's 95% interval is 0.0766 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8235 | yes | ARC of knn+xgb | 0.8338 | +0.0103 [-0.0102, +0.0371] | no gain shown | 5 of 10 | 19% |
| 1 | xgb (ASC): 0.8729 | yes | WSCP of knn+xgb | 0.8643 | -0.0086 [-0.0367, +0.0194] | no gain shown | 5 of 10 | 35% |
| 2 | xgb (ASC): 0.7698 | yes | WSCP of lr+knn+xgb | 0.7509 | -0.0189 [-0.0971, +0.0673] | no gain shown | 5 of 10 | 3% |
| 3 | xgb (ASC): 0.8797 | yes | ARC of knn+xgb | 0.8776 | -0.0021 [-0.0096, +0.0055] | no gain shown | 5 of 10 | 4% |
| 4 | xgb (ASC): 0.9196 | yes | WSCP of lr+knn+xgb | 0.9112 | -0.0084 [-0.0376, +0.0173] | no gain shown | 5 of 10 | 15% |
| 5 | xgb (ASC): 0.8769 | yes | WSCDS of lr+xgb+mlp | 0.9163 | +0.0394 [-0.0243, +0.1203] | no gain shown | 5 of 10 | 49% |
| 6 | xgb (ASC): 0.8195 | yes | ARC of knn+xgb | 0.8185 | -0.0010 [-0.0074, +0.0061] | no gain shown | 5 of 10 | 96% |
| 7 | xgb (ASC): 0.7306 | yes | ARC of knn+xgb | 0.7311 | +0.0004 [-0.0106, +0.0138] | no gain shown | 5 of 10 | 81% |
| 8 | xgb (ASC): 0.9526 | yes | ARC of knn+xgb | 0.9462 | -0.0064 [-0.0171, +0.0035] | no gain shown | 5 of 10 | 14% |
| 9 | xgb (ASC): 0.8555 | yes | WSCDS of lr+knn+xgb+mlp | 0.9123 | +0.0568 [-0.0254, +0.1611] | no gain shown | 5 of 10 | 54% |
| 10 | xgb (ASC): 0.7795 | yes | WSCDS of lr+xgb+mlp | 0.8298 | +0.0503 [-0.0010, +0.1140] | no gain shown | 5 of 10 | 42% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.8235 |
| Ours: CFA's choice, chosen on training (test part) | 0.8338 |
| Ours over 11 splits: best single, mean | 0.8436 |
| Ours over 11 splits: CFA's choice, mean | 0.8538 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8694 | 0.8235 | [0.5984, 0.9645] | - |
| cfa | ARC of knn, xgb | 0.8707 | 0.8338 | [0.6058, 0.9709] | [-0.0102, +0.0371] no gain shown |
| type:ASC | ASC of knn, xgb | 0.8609 | 0.8258 | [0.5929, 0.9808] | [-0.0472, +0.0516] no gain shown |
| type:ARC | ARC of knn, xgb | 0.8707 | 0.8338 | [0.6058, 0.9709] | [-0.0102, +0.0371] no gain shown |
| type:WSCDS | WSCDS of knn, xgb | 0.8613 | 0.8258 | [0.5929, 0.9808] | [-0.0472, +0.0516] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.8706 | 0.8349 | [0.6070, 0.9709] | [-0.0111, +0.0402] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.8612 | 0.8258 | [0.5929, 0.9808] | [-0.0472, +0.0516] no gain shown |
| type:WRCP | WRCP of knn, xgb | 0.8706 | 0.8346 | [0.6070, 0.9709] | [-0.0111, +0.0395] no gain shown |
| k2 | ARC of knn, xgb | 0.8707 | 0.8338 | [0.6058, 0.9709] | [-0.0102, +0.0371] no gain shown |
| k3 | ARC of lr, knn, xgb | 0.8584 | 0.8403 | [0.6565, 0.9580] | [-0.0270, +0.0646] no gain shown |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.8501 | 0.8241 | [0.6216, 0.9568] | [-0.0330, +0.0366] no gain shown |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.8395 | 0.8232 | [0.6064, 0.9624] | [-0.0296, +0.0275] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7921 | 0.7921 | 0.8046 | 0.8043 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7805 | 0.7805 | 0.7842 | 0.7846 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7225 | 0.7225 | 0.7452 | 0.7452 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.8694 | 0.8694 | 0.8235 | 0.8235 | yes | D | 0.9 |
| neural network (MLP) | neural network | 0.7904 | 0.7904 | 0.7318 | 0.7322 | yes | E | 2.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.1541 | ASC of svm+xgb: 0.2586 | [-0.0580, +0.4216] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1861 | WRCDS | -0.0071 |
| AC | lr, svm | 0.1733 | WRCDS | +0.0071 |
| BC | knn, svm | 0.1726 | WSCP | -0.0184 |
| CE | svm, mlp | 0.1573 | WSCP | +0.0528 |
| DE | xgb, mlp | 0.0553 | ARC | -0.0260 |
| BD | knn, xgb | 0.0490 | ARC | +0.0103 |
| AE | lr, mlp | 0.0445 | ASC | -0.0331 |
| AD | lr, xgb | 0.0393 | ARC | +0.0027 |
| BE | knn, mlp | 0.0325 | ASC | +0.0213 |
| AB | lr, knn | 0.0258 | WSCP | +0.0568 |

## Notes

- 1,988 modules, 46 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

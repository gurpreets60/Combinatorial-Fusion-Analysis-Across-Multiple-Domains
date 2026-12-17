# MED-24: Liver-cancer (HCC) survival

Run 2026-12-13 06:16 (0.2 min). 165 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Santos M.S., Abreu P.H., García-Laencina P.J., Simão A., Carvalho A. (2015). A new cluster-based oversampling method for improving survival prediction of hepatocellular carcinoma patients. Journal of Biomedical Informatics 58, 49-59

## What was done, in order

1. **Split.** One random split (seed 0): 132 training items and 33 test items (49 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6212; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7652, test **0.7879**.
- CFA's choice (chosen on training): **ASC of AB** (SVM (RBF kernel), XGBoost): training 0.7576, test **0.7273**.
- No skill on the test part (the training class shares): 0.6061.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1818, +0.0606]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7879 (XGBoost), best combination 0.7273 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 4, behind in 6; mean difference **-0.0248** (sd 0.0354); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.20, p = 0.258: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb, test 0.7273; difference [-0.1818, +0.0606]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7879 (xgb (ASC)) | mean 0.7190, range 0.6061 to 0.8485 |
| CFA's choice, test | 0.7273 (ASC of svm+xgb) | mean 0.6942, range 0.6061 to 0.8182 |
| CFA minus best single | -0.0606, 95% CI [-0.1818, +0.0606] | mean -0.0248, sd 0.0354, range -0.0909 to +0.0303 |
| Verdict | no gain shown | CFA ahead in 1, tied in 4, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.20, p = 0.258: no gain shown |

Between splits the best single model's test accuracy moved over 0.2424 and the difference over 0.1212 (one split's 95% interval is 0.1515 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7879 | yes | ASC of svm+xgb | 0.7273 | -0.0606 [-0.1818, +0.0606] | no gain shown | 1 of 10 | 0% |
| 1 | xgb (ASC): 0.6667 | yes | WRCDS of lr+svm+xgb | 0.6667 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 10 | 51% |
| 2 | xgb (ASC): 0.6061 | no | ASC of lr+svm | 0.6061 | +0.0000 [-0.1212, +0.1212] | no gain shown | 1 of 10 | 0% |
| 3 | svm (ASC): 0.6364 | yes | ASC of knn+svm | 0.6061 | -0.0303 [-0.0909, +0.0000] | no gain shown | 6 of 10 | 79% |
| 4 | xgb (ASC): 0.8485 | yes | WSCDS of svm+xgb | 0.8182 | -0.0303 [-0.0909, +0.0000] | no gain shown | 3 of 10 | 5% |
| 5 | xgb (ASC): 0.6970 | yes | WSCDS of lr+xgb | 0.6061 | -0.0909 [-0.2424, +0.0606] | no gain shown | 3 of 10 | 0% |
| 6 | xgb (ASC): 0.6970 | yes | WRCDS of knn+xgb | 0.6970 | +0.0000 [-0.1212, +0.1212] | no gain shown | 4 of 10 | 53% |
| 7 | xgb (ASC): 0.7273 | yes | WSCDS of svm+xgb | 0.6667 | -0.0606 [-0.1515, +0.0000] | no gain shown | 3 of 10 | 0% |
| 8 | xgb (ASC): 0.7273 | yes | ASC of svm+xgb | 0.7576 | +0.0303 [+0.0000, +0.0909] | no gain shown | 3 of 10 | 15% |
| 9 | lr (ASC): 0.7879 | yes | ASC of lr+svm | 0.7576 | -0.0303 [-0.1515, +0.0606] | no gain shown | 9 of 10 | 4% |
| 10 | lr (ASC): 0.7273 | yes | ASC of lr+knn | 0.7273 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 27% |

## Beside the paper's numbers

| | Value |
|---|---|
| Santos et al. 2015: accuracy and F-measure of their oversampling with a neural network; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7879 |
| Ours: CFA's choice, chosen on training (test part) | 0.7273 |
| Ours over 11 splits: best single, mean | 0.7190 |
| Ours over 11 splits: CFA's choice, mean | 0.6942 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7652 | 0.7879 | [0.6364, 0.9091] | - |
| cfa | ASC of svm, xgb | 0.7576 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:ASC | ASC of svm, xgb | 0.7576 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:ARC | ARC of svm, xgb | 0.7424 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.7576 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.7424 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.7576 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.7424 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |
| k2 | ASC of svm, xgb | 0.7576 | 0.7273 | [0.5758, 0.8788] | [-0.1818, +0.0606] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7273 | 0.7273 | 0.6364 | 0.6364 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.6667 | 0.6667 | 0.6667 | 0.6667 | yes |  | 0.2 |
| SVM (RBF kernel) | kernel | 0.7348 | 0.7348 | 0.6970 | 0.6667 | yes | A | 0.0 |
| XGBoost | boosted trees | 0.7652 | 0.7652 | 0.7879 | 0.7879 | yes | B | 0.4 |
| neural network (MLP) | neural network | 0.6742 | 0.6742 | 0.6061 | 0.6061 | yes |  | 1.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| F1 | svm, xgb | xgb (ASC): 0.6957 | ARC of svm+xgb: 0.6667 | [-0.2839, +0.2442] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, xgb | 0.2451 | ASC | -0.0606 |

## Notes

- 10% of the values are missing: numbers get the training median.
- The paper's oversampling (k-means plus SMOTE) is not used: every model here sees the real patients only.
- 165 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

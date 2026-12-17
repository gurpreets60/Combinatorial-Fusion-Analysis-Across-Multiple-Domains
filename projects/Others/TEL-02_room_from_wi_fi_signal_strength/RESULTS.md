# TEL-02: Room from Wi-Fi signal strength

Run 2026-12-13 07:22 (3.11 min). 2,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Rohra J.G., Perumal B., Narayanan S.J., Thakur P., Bhatt R.B. (2017). User localization in an indoor environment using fuzzy hybrid of particle swarm optimization & gravitational search algorithm with neural networks. Advances in Intelligent Systems and Computing 546, 286-295

## What was done, in order

1. **Split.** One random split (seed 0): 1,600 training items and 400 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2500; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9812, test **0.9900**.
- CFA's choice (chosen on training): **ASC of ABCD** (logistic regression, nearest neighbours, SVM (RBF kernel), XGBoost): training 0.9838, test **0.9850**.
- No skill on the test part (the training class shares): 0.2500.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0150, +0.0050]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9900 (XGBoost), best combination 0.9925 (ASC of DE).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 2, behind in 2; mean difference **+0.0014** (sd 0.0038); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.62, p = 0.549: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+knn+svm+xgb, test 0.9850; difference [-0.0150, +0.0050]: no gain shown.

On the test part, 4 of 156 combinations score better than the best single model, and 4 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 1 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9900 (xgb (ASC)) | mean 0.9830, range 0.9700 to 0.9900 |
| CFA's choice, test | 0.9850 (ASC of lr+knn+svm+xgb) | mean 0.9843, range 0.9725 to 0.9925 |
| CFA minus best single | -0.0050, 95% CI [-0.0150, +0.0050] | mean +0.0014, sd 0.0038, range -0.0050 to +0.0075 |
| Verdict | no gain shown | CFA ahead in 7, tied in 2, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.62, p = 0.549: no gain shown |

Between splits the best single model's test accuracy moved over 0.0200 and the difference over 0.0125 (one split's 95% interval is 0.0130 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9900 | yes | ASC of lr+knn+svm+xgb | 0.9850 | -0.0050 [-0.0150, +0.0050] | no gain shown | 5 of 10 | 3% |
| 1 | svm (ASC): 0.9800 | yes | WSCDS of knn+xgb | 0.9800 | +0.0000 [-0.0075, +0.0075] | no gain shown | 5 of 10 | 7% |
| 2 | svm (ASC): 0.9900 | yes | ASC of knn+svm+mlp | 0.9900 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 3 | mlp (ASC): 0.9800 | yes | ARC of knn+xgb | 0.9875 | +0.0075 [+0.0000, +0.0175] | no gain shown | 5 of 10 | 82% |
| 4 | xgb (ASC): 0.9825 | yes | ARC of knn+xgb | 0.9850 | +0.0025 [+0.0000, +0.0100] | no gain shown | 5 of 10 | 26% |
| 5 | mlp (ASC): 0.9875 | yes | ASC of knn+xgb+mlp | 0.9900 | +0.0025 [+0.0000, +0.0075] | no gain shown | 5 of 10 | 28% |
| 6 | mlp (ASC): 0.9875 | yes | ASC of lr+xgb+mlp | 0.9900 | +0.0025 [-0.0050, +0.0100] | no gain shown | 5 of 10 | 33% |
| 7 | xgb (ASC): 0.9750 | yes | ASC of svm+xgb | 0.9800 | +0.0050 [+0.0000, +0.0125] | no gain shown | 5 of 10 | 99% |
| 8 | xgb (ASC): 0.9700 | yes | ASC of lr+knn+xgb+mlp | 0.9725 | +0.0025 [-0.0050, +0.0125] | no gain shown | 5 of 10 | 49% |
| 9 | xgb (ASC): 0.9800 | yes | ASC of svm+xgb | 0.9750 | -0.0050 [-0.0150, +0.0025] | no gain shown | 5 of 10 | 23% |
| 10 | xgb (ASC): 0.9900 | yes | ASC of knn+svm+xgb | 0.9925 | +0.0025 [+0.0000, +0.0100] | no gain shown | 5 of 10 | 34% |

## Beside the paper's numbers

| | Value |
|---|---|
| Rohra et al. 2017: accuracy of their hybrid neural network; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9900 |
| Ours: CFA's choice, chosen on training (test part) | 0.9850 |
| Ours over 11 splits: best single, mean | 0.9830 |
| Ours over 11 splits: CFA's choice, mean | 0.9843 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9812 | 0.9900 | [0.9800, 0.9975] | - |
| cfa | ASC of lr, knn, svm, xgb | 0.9838 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb | 0.9838 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:ARC | ARC of knn, svm, xgb | 0.9819 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:WSCDS | WSCDS of knn, xgb | 0.9825 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.9819 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb | 0.9838 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:WRCP | WRCP of knn, svm, xgb | 0.9812 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| k2 | WSCDS of knn, xgb | 0.9825 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.9831 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |
| k4 | ASC of lr, knn, svm, xgb | 0.9838 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9819 | 0.9825 | [0.9675, 0.9925] | [-0.0200, +0.0025] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9781 | 0.9781 | 0.9850 | 0.9850 | yes | A | 0.7 |
| nearest neighbours | neighbours | 0.9762 | 0.9762 | 0.9800 | 0.9800 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9794 | 0.9794 | 0.9825 | 0.9825 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.9812 | 0.9812 | 0.9900 | 0.9900 | yes | D | 51.9 |
| neural network (MLP) | neural network | 0.9794 | 0.9794 | 0.9900 | 0.9900 | yes | E | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9900 | ASC of lr+knn+svm+xgb: 0.9850 | [-0.0154, +0.0047] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.5675 | ASC | -0.0050 |
| CE | svm, mlp | 0.5549 | ASC | -0.0050 |
| BC | knn, svm | 0.5287 | ARC | -0.0025 |
| AC | lr, svm | 0.5059 | ASC | -0.0025 |
| AD | lr, xgb | 0.1089 | ARC | +0.0000 |
| BD | knn, xgb | 0.1013 | WSCDS | -0.0050 |
| AE | lr, mlp | 0.0839 | ARC | +0.0000 |
| BE | knn, mlp | 0.0756 | ASC | +0.0000 |
| AB | lr, knn | 0.0315 | ASC | +0.0000 |
| DE | xgb, mlp | 0.0274 | ARC | +0.0025 |

## Notes

- 2,000 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

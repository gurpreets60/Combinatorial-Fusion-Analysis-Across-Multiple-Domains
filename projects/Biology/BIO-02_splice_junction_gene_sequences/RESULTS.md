# BIO-02: Splice-junction gene sequences

Run 2026-12-13 05:49 (1.56 min). 3,190 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Noordewier M.O., Towell G.G., Shavlik J.W. (1991). Training knowledge-based neural networks to recognize genes in DNA sequences. Advances in Neural Information Processing Systems 3, 530-536; the error table is in the data set's splice.names (10-fold cross-validation on 1,000 random examples)

## What was done, in order

1. **Split.** One random split (seed 0): 2,552 training items and 638 test items (60 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5188; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9639, test **0.9608**.
- CFA's choice (chosen on training): **ASC of BD** (nearest neighbours, XGBoost): training 0.9667, test **0.9655**.
- No skill on the test part (the training class shares): 0.5188.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0031, +0.0125]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9671 (XGBoost), best combination 0.9687 (WRCDS of CD).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 5, behind in 2; mean difference **+0.0011** (sd 0.0036); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.54, p = 0.604: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of knn+xgb, test 0.9655; difference [-0.0031, +0.0125]: no gain shown.

On the test part, 54 of 156 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 26 | 8 of 26 |
| Diversity strength | 6 of 26 | 9 of 26 |
| Performance | 13 of 26 | 7 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9608 (svm (ASC)) | mean 0.9662, range 0.9577 to 0.9734 |
| CFA's choice, test | 0.9655 (ASC of knn+xgb) | mean 0.9674, range 0.9577 to 0.9749 |
| CFA minus best single | +0.0047, 95% CI [-0.0031, +0.0125] | mean +0.0011, sd 0.0036, range -0.0047 to +0.0078 |
| Verdict | no gain shown | CFA ahead in 4, tied in 5, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.54, p = 0.604: no gain shown |

Between splits the best single model's test accuracy moved over 0.0157 and the difference over 0.0125 (one split's 95% interval is 0.0094 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9608 | yes | ASC of knn+xgb | 0.9655 | +0.0047 [-0.0031, +0.0125] | no gain shown | 5 of 10 | 35% |
| 1 | svm (ASC): 0.9577 | yes | WSCDS of svm+xgb+mlp | 0.9577 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 12% |
| 2 | svm (ASC): 0.9671 | yes | WSCDS of svm+xgb | 0.9702 | +0.0031 [-0.0031, +0.0094] | no gain shown | 5 of 10 | 19% |
| 3 | xgb (ASC): 0.9655 | yes | WRCDS of knn+svm+xgb | 0.9608 | -0.0047 [-0.0141, +0.0047] | no gain shown | 5 of 10 | 0% |
| 4 | xgb (ASC): 0.9655 | yes | ASC of knn+xgb | 0.9655 | +0.0000 [-0.0047, +0.0047] | no gain shown | 5 of 10 | 26% |
| 5 | xgb (ASC): 0.9687 | yes | WRCDS of svm+xgb | 0.9687 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 15% |
| 6 | xgb (ASC): 0.9702 | yes | WSCDS of svm+xgb+mlp | 0.9671 | -0.0031 [-0.0141, +0.0063] | no gain shown | 8 of 10 | 6% |
| 7 | svm (ASC): 0.9655 | yes | WSCDS of svm+xgb | 0.9734 | +0.0078 [+0.0016, +0.0157] | beat the best single model | 5 of 10 | 40% |
| 8 | svm (ASC): 0.9639 | yes | ASC of knn+svm+xgb+mlp | 0.9639 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 26% |
| 9 | xgb (ASC): 0.9734 | yes | WRCDS of svm+xgb | 0.9734 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 10 | svm (ASC): 0.9702 | yes | WSCDS of svm+xgb | 0.9749 | +0.0047 [-0.0016, +0.0110] | no gain shown | 5 of 10 | 22% |

## Beside the paper's numbers

| | Value |
|---|---|
| KBANN, error % within each class: neither, EI, IE | 4.62, 7.56, 8.47 |
| backpropagation network | 5.29, 5.74, 10.75 |
| nearest neighbour | 31.11, 11.65, 9.09 |
| Reproduced here: our mlp, error % within each class (their set-up) | neither 5.37, EI 7.37, IE 7.82 |
| Reproduced here: our knn, error % within each class (their set-up) | neither 22.59, EI 12.90, IE 4.12 |
| Ours: best single, chosen on training (test part) | 0.9608 |
| Ours: CFA's choice, chosen on training (test part) | 0.9655 |
| Ours over 11 splits: best single, mean | 0.9662 |
| Ours over 11 splits: CFA's choice, mean | 0.9674 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9639 | 0.9608 | [0.9451, 0.9734] | - |
| cfa | ASC of knn, xgb | 0.9667 | 0.9655 | [0.9514, 0.9781] | [-0.0031, +0.0125] no gain shown |
| type:ASC | ASC of knn, xgb | 0.9667 | 0.9655 | [0.9514, 0.9781] | [-0.0031, +0.0125] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.9632 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of knn, svm, xgb, mlp | 0.9659 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.9659 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.9663 | 0.9671 | [0.9530, 0.9796] | [-0.0031, +0.0157] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.9632 | 0.9592 | [0.9420, 0.9718] | [-0.0047, +0.0000] no gain shown |
| k2 | ASC of knn, xgb | 0.9667 | 0.9655 | [0.9514, 0.9781] | [-0.0031, +0.0125] no gain shown |
| k3 | WRCDS of knn, svm, xgb | 0.9659 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.9659 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9620 | 0.9608 | [0.9451, 0.9734] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9373 | 0.9373 | 0.9530 | 0.9530 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.8448 | 0.8448 | 0.8339 | 0.8339 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9639 | 0.9639 | 0.9608 | 0.9608 | yes | C | 1.5 |
| XGBoost | boosted trees | 0.9639 | 0.9639 | 0.9671 | 0.9671 | yes | D | 3.8 |
| neural network (MLP) | neural network | 0.9510 | 0.9510 | 0.9608 | 0.9608 | yes | E | 2.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9638 | ASC of knn+xgb: 0.9624 | [-0.0088, +0.0061] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.4790 | ASC | -0.0016 |
| AB | lr, knn | 0.4462 | WSCP | +0.0000 |
| BC | knn, svm | 0.4322 | WRCDS | +0.0000 |
| BE | knn, mlp | 0.4282 | WSCP | +0.0016 |
| AC | lr, svm | 0.1164 | WSCDS | -0.0016 |
| CE | svm, mlp | 0.1138 | WSCDS | +0.0000 |
| CD | svm, xgb | 0.1015 | ASC | -0.0016 |
| DE | xgb, mlp | 0.0750 | WSCDS | +0.0000 |
| AD | lr, xgb | 0.0557 | WSCDS | -0.0016 |
| AE | lr, mlp | 0.0247 | WRCDS | +0.0000 |

## Notes

- Each base position is one-hot encoded (A, C, G, T; ambiguity codes are rarer than 1% and dropped).
- 3,190 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

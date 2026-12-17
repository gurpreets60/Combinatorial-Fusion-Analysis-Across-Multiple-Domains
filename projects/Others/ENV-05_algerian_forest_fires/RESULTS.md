# ENV-05: Algerian forest fires

Run 2026-12-13 07:13 (1.12 min). 244 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Abid F., Izeboudjen N. (2020). Predicting forest fire in Algeria using data mining techniques: case study of the decision tree algorithm. Advances in Intelligent Systems and Computing 1105, 363-370

## What was done, in order

1. **Split.** One random split (seed 0): 195 training items and 49 test items (12 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5641; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9846, test **1.0000**.
- CFA's choice (chosen on training): **WSCDS of AD** (logistic regression, XGBoost): training 0.9897, test **1.0000**.
- No skill on the test part (the training class shares): 0.5714.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.0000 (XGBoost), best combination 1.0000 (WSCDS of AD).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 9, behind in 2; mean difference **-0.0037** (sd 0.0083); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.77, p = 0.460: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb, test 1.0000; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 1.0000 (xgb (ASC)) | mean 0.9889, range 0.9592 to 1.0000 |
| CFA's choice, test | 1.0000 (WSCDS of lr+xgb) | mean 0.9852, range 0.9592 to 1.0000 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean -0.0037, sd 0.0083, range -0.0204 to +0.0000 |
| Verdict | no gain shown | CFA ahead in 0, tied in 9, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.77, p = 0.460: no gain shown |

Between splits the best single model's test accuracy moved over 0.0408 and the difference over 0.0204 (one split's 95% interval is 0.0111 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 1.0000 | yes | WSCDS of lr+xgb | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 0% |
| 1 | xgb (ASC): 1.0000 | yes | ASC of lr+xgb | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 0% |
| 2 | xgb (ASC): 1.0000 | yes | ASC of svm+xgb | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 3 | xgb (ASC): 0.9592 | yes | ASC of svm+xgb | 0.9592 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.9796 | yes | WSCDS of knn+xgb | 0.9796 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |
| 5 | xgb (ASC): 1.0000 | yes | ASC of svm+xgb | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 6 | xgb (ASC): 0.9796 | yes | ASC of svm+xgb | 0.9592 | -0.0204 [-0.0612, +0.0000] | no gain shown | 6 of 10 | 0% |
| 7 | xgb (ASC): 0.9796 | yes | ASC of knn+xgb | 0.9796 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 8 | xgb (ASC): 0.9796 | yes | ASC of svm+xgb | 0.9796 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 4% |
| 9 | xgb (ASC): 1.0000 | yes | ASC of svm+xgb | 0.9796 | -0.0204 [-0.0612, +0.0000] | no gain shown | 2 of 10 | 0% |
| 10 | xgb (ASC): 1.0000 | yes | ASC of lr+xgb | 1.0000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Abid & Izeboudjen 2020: decision-tree accuracy; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 1.0000 |
| Ours: CFA's choice, chosen on training (test part) | 1.0000 |
| Ours over 11 splits: best single, mean | 0.9889 |
| Ours over 11 splits: CFA's choice, mean | 0.9852 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9846 | 1.0000 | [1.0000, 1.0000] | - |
| cfa | WSCDS of lr, xgb | 0.9897 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of svm, xgb | 0.9897 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9795 | 0.9796 | [0.9388, 1.0000] | [-0.0612, +0.0000] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.9897 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9795 | 0.9796 | [0.9388, 1.0000] | [-0.0612, +0.0000] no gain shown |
| type:WSCP | WSCP of lr, xgb | 0.9897 | 0.9796 | [0.9388, 1.0000] | [-0.0612, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.9795 | 0.9796 | [0.9388, 1.0000] | [-0.0612, +0.0000] no gain shown |
| k2 | WSCDS of lr, xgb | 0.9897 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | ASC of lr, knn, xgb | 0.9795 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k4 | ASC of lr, knn, svm, xgb | 0.9795 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9590 | 0.9796 | [0.9388, 1.0000] | [-0.0612, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9538 | 0.9538 | 0.9388 | 0.9592 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.9282 | 0.9282 | 0.8980 | 0.8980 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9385 | 0.9385 | 0.9184 | 0.8980 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9846 | 0.9846 | 1.0000 | 1.0000 | yes | D | 0.3 |
| neural network (MLP) | neural network | 0.9333 | 0.9333 | 0.9796 | 0.9796 | yes | E | 2.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 1.0000 | WSCDS of lr+xgb: 1.0000 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2379 | ASC | +0.0000 |
| CE | svm, mlp | 0.2118 | ARC | -0.0408 |
| BD | knn, xgb | 0.1862 | ASC | +0.0000 |
| AC | lr, svm | 0.1649 | ASC | -0.0204 |
| BE | knn, mlp | 0.1563 | ARC | -0.0408 |
| BC | knn, svm | 0.1219 | ASC | +0.0000 |
| AD | lr, xgb | 0.1134 | WSCDS | +0.0000 |
| AB | lr, knn | 0.0939 | ASC | +0.0000 |
| AE | lr, mlp | 0.0718 | ASC | -0.0408 |
| DE | xgb, mlp | 0.0552 | WSCDS | +0.0000 |

## Notes

- One row (14 July 2012, Sidi Bel-Abbes) has DC and ISI run together ('14.6 9') in the file: read as DC 14.6, ISI 9.
- 244 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

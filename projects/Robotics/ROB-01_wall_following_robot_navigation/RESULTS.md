# ROB-01: Wall-following robot navigation

Run 2026-12-13 06:26 (3.04 min). 5,456 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Freire A.L., Barreto G.A., Veloso M., Varela A.T. (2009). Short-term memory mechanisms in neural network learning of robot navigation tasks: a case study. 6th Latin American Robotics Symposium (LARS 2009)

## What was done, in order

1. **Split.** One random split (seed 0): 4,364 training items and 1,092 test items (24 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4042; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9961, test **0.9963**.
- CFA's choice (chosen on training): **WSCP of AD** (logistic regression, XGBoost): training 0.9954, test **0.9954**.
- No skill on the test part (the training class shares): 0.4038.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0027, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9963 (XGBoost), best combination 0.9973 (WSCDS of DE).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 7, behind in 4; mean difference **-0.0005** (sd 0.0008); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.14, p = 0.281: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+xgb, test 0.9954; difference [-0.0027, +0.0000]: no gain shown.

On the test part, 1 of 156 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9963 (xgb (ASC)) | mean 0.9973, range 0.9945 to 0.9991 |
| CFA's choice, test | 0.9954 (WSCP of lr+xgb) | mean 0.9968, range 0.9927 to 0.9991 |
| CFA minus best single | -0.0009, 95% CI [-0.0027, +0.0000] | mean -0.0005, sd 0.0008, range -0.0018 to +0.0000 |
| Verdict | no gain shown | CFA ahead in 0, tied in 7, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.14, p = 0.281: no gain shown |

Between splits the best single model's test accuracy moved over 0.0046 and the difference over 0.0018 (one split's 95% interval is 0.0022 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9963 | yes | WSCP of lr+xgb | 0.9954 | -0.0009 [-0.0027, +0.0000] | no gain shown | 5 of 10 | 1% |
| 1 | xgb (ASC): 0.9991 | yes | WSCP of lr+xgb | 0.9991 | +0.0000 [-0.0018, +0.0027] | no gain shown | 5 of 10 | 0% |
| 2 | xgb (ASC): 0.9954 | yes | WSCP of lr+xgb | 0.9936 | -0.0018 [-0.0046, +0.0000] | no gain shown | 5 of 10 | 0% |
| 3 | xgb (ASC): 0.9982 | yes | WSCP of lr+xgb | 0.9982 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 4 | xgb (ASC): 0.9973 | yes | WSCDS of xgb+mlp | 0.9963 | -0.0009 [-0.0027, +0.0000] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.9973 | yes | WSCP of lr+xgb | 0.9973 | +0.0000 [-0.0027, +0.0027] | no gain shown | 5 of 10 | 0% |
| 6 | xgb (ASC): 0.9973 | yes | WSCP of lr+xgb | 0.9973 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 7 | xgb (ASC): 0.9982 | yes | WSCP of lr+xgb | 0.9982 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 3% |
| 8 | xgb (ASC): 0.9945 | yes | WSCP of lr+xgb | 0.9927 | -0.0018 [-0.0046, +0.0000] | no gain shown | 5 of 10 | 1% |
| 9 | xgb (ASC): 0.9973 | yes | WSCP of lr+xgb | 0.9973 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 1% |
| 10 | xgb (ASC): 0.9991 | yes | WSCDS of knn+xgb | 0.9991 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Freire et al. 2009: four neural networks; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9963 |
| Ours: CFA's choice, chosen on training (test part) | 0.9954 |
| Ours over 11 splits: best single, mean | 0.9973 |
| Ours over 11 splits: CFA's choice, mean | 0.9968 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9961 | 0.9963 | [0.9918, 0.9991] | - |
| cfa | WSCP of lr, xgb | 0.9954 | 0.9954 | [0.9908, 0.9991] | [-0.0027, +0.0000] no gain shown |
| type:ASC | ASC of svm, xgb | 0.9947 | 0.9945 | [0.9899, 0.9982] | [-0.0046, +0.0000] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9553 | 0.9652 | [0.9542, 0.9762] | [-0.0412, -0.0211] worse than the best single model |
| type:WSCDS | WSCDS of knn, xgb | 0.9954 | 0.9954 | [0.9908, 0.9991] | [-0.0027, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9645 | 0.9625 | [0.9505, 0.9734] | [-0.0449, -0.0238] worse than the best single model |
| type:WSCP | WSCP of lr, xgb | 0.9954 | 0.9954 | [0.9908, 0.9991] | [-0.0027, +0.0000] no gain shown |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9407 | 0.9423 | [0.9286, 0.9551] | [-0.0678, -0.0403] worse than the best single model |
| k2 | WSCP of lr, xgb | 0.9954 | 0.9954 | [0.9908, 0.9991] | [-0.0027, +0.0000] no gain shown |
| k3 | WSCP of lr, knn, xgb | 0.9872 | 0.9872 | [0.9799, 0.9936] | [-0.0156, -0.0027] worse than the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.9672 | 0.9698 | [0.9597, 0.9789] | [-0.0366, -0.0174] worse than the best single model |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9505 | 0.9579 | [0.9460, 0.9689] | [-0.0504, -0.0266] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7019 | 0.7019 | 0.6923 | 0.6923 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.8568 | 0.8568 | 0.8590 | 0.8590 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.8792 | 0.8792 | 0.8681 | 0.8681 | yes | C | 1.6 |
| XGBoost | boosted trees | 0.9961 | 0.9961 | 0.9963 | 0.9963 | yes | D | 3.4 |
| neural network (MLP) | neural network | 0.9196 | 0.9196 | 0.9267 | 0.9267 | yes | E | 13.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9944 | WSCP of lr+xgb: 0.9934 | [-0.0034, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, xgb | 0.5166 | WSCP | -0.0009 |
| AE | lr, mlp | 0.4077 | WSCP | +0.0000 |
| BD | knn, xgb | 0.3439 | WSCDS | -0.0009 |
| AC | lr, svm | 0.3237 | WSCP | -0.0073 |
| CD | svm, xgb | 0.2242 | ASC | -0.0018 |
| BC | knn, svm | 0.2222 | WSCDS | +0.0110 |
| AB | lr, knn | 0.2170 | WSCP | +0.0027 |
| BE | knn, mlp | 0.2161 | WSCDS | -0.0046 |
| CE | svm, mlp | 0.2084 | WSCDS | -0.0037 |
| DE | xgb, mlp | 0.1846 | WSCDS | +0.0009 |

## Notes

- The rows are consecutive readings (about 9 per second), so a random split puts near-identical neighbours on both sides; every model looks better than on a new run of the robot. The comparison of CFA with the best single model uses the same split, so it stays fair.
- 328 slight-left turns: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

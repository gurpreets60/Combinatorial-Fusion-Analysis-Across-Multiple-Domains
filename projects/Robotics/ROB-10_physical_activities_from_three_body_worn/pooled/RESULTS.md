# ROB-10: Activity from three body-worn inertial units and a heart-rate monitor, all inputs pooled (five models)

Run 2026-12-14 20:43 (12.31 min). 16,819 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Reiss A., Stricker D. (2012). Introducing a new benchmarked dataset for activity monitoring. 16th International Symposium on Wearable Computers, 108-109; benchmark tables in Reiss A. (2014), Personalized mobile physical activity monitoring for everyday life, PhD thesis, TU Kaiserslautern

## What was done, in order

1. **Split.** One random split (seed 0): 12,965 training items and 3,854 test items (119 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1258; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9231, test **0.9216**.
- CFA's choice (chosen on training): **ASC of CDE** (SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9406, test **0.9447**.
- No skill on the test part (the training class shares): 0.1458.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0182, +0.0285]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9486 (XGBoost), best combination 0.9569 (ARC of CD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0297** (sd 0.0066); corrected resampled t-test (Nadeau & Bengio 2003): t = 7.25, p < 0.001: **beat the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb+mlp, test 0.9447; difference [+0.0182, +0.0285]: beat the best single model.

On the test part, 147 of 156 combinations score better than the best single model, and 63 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 24 of 26 | 26 of 26 |
| Diversity strength | 25 of 26 | 23 of 26 |
| Performance | 24 of 26 | 25 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9216 (mlp (ASC)) | mean 0.9152, range 0.8908 to 0.9266 |
| CFA's choice, test | 0.9447 (ASC of svm+xgb+mlp) | mean 0.9449, range 0.9320 to 0.9536 |
| CFA minus best single | +0.0231, 95% CI [+0.0182, +0.0285] | mean +0.0297, sd 0.0066, range +0.0208 to +0.0413 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 11, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 7.25, p < 0.001: beat the best single model |

Between splits the best single model's test accuracy moved over 0.0358 and the difference over 0.0205 (one split's 95% interval is 0.0120 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.9216 | yes | ASC of svm+xgb+mlp | 0.9447 | +0.0231 [+0.0182, +0.0285] | beat the best single model | 5 of 10 | 94% |
| 1 | mlp (ASC): 0.8908 | yes | ASC of xgb+mlp | 0.9320 | +0.0413 [+0.0348, +0.0480] | beat the best single model | 5 of 10 | 96% |
| 2 | mlp (ASC): 0.9115 | yes | ASC of xgb+mlp | 0.9427 | +0.0311 [+0.0249, +0.0371] | beat the best single model | 5 of 10 | 94% |
| 3 | mlp (ASC): 0.9146 | yes | ASC of svm+xgb+mlp | 0.9481 | +0.0335 [+0.0270, +0.0394] | beat the best single model | 5 of 10 | 93% |
| 4 | mlp (ASC): 0.9180 | yes | ASC of xgb+mlp | 0.9388 | +0.0208 [+0.0158, +0.0257] | beat the best single model | 5 of 10 | 95% |
| 5 | mlp (ASC): 0.9087 | yes | ASC of svm+xgb+mlp | 0.9455 | +0.0368 [+0.0306, +0.0431] | beat the best single model | 5 of 10 | 94% |
| 6 | mlp (ASC): 0.9183 | yes | WSCP of svm+xgb+mlp | 0.9455 | +0.0272 [+0.0215, +0.0330] | beat the best single model | 5 of 10 | 93% |
| 7 | mlp (ASC): 0.9209 | yes | ASC of svm+xgb | 0.9536 | +0.0327 [+0.0254, +0.0405] | beat the best single model | 5 of 10 | 94% |
| 8 | mlp (ASC): 0.9266 | yes | ASC of svm+xgb | 0.9528 | +0.0262 [+0.0197, +0.0332] | beat the best single model | 5 of 10 | 90% |
| 9 | mlp (ASC): 0.9115 | yes | ASC of svm+xgb+mlp | 0.9445 | +0.0330 [+0.0275, +0.0389] | beat the best single model | 7 of 10 | 93% |
| 10 | mlp (ASC): 0.9248 | yes | ASC of xgb+mlp | 0.9460 | +0.0213 [+0.0166, +0.0262] | beat the best single model | 5 of 10 | 92% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reiss 2014 (thesis, Table 4.9), all 12 activities, leave one person out: kNN (k = 7) | 0.8924 |
| ... boosted C4.5 | 0.8796 |
| ... bagging C4.5 | 0.8554 |
| ... naive Bayes | 0.8365 |
| ... C4.5 decision tree | 0.8244 |
| ... F-measure, kNN | 0.911 |
| ... F-measure, boosted C4.5 | 0.8928 |
| Ours: best single, chosen on training (test part) | 0.9216 |
| Ours: CFA's choice, chosen on training (test part) | 0.9447 |
| Ours over 11 splits: best single, mean | 0.9152 |
| Ours over 11 splits: CFA's choice, mean | 0.9449 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9231 | 0.9216 | [0.9128, 0.9297] | - |
| cfa | ASC of svm, xgb, mlp | 0.9406 | 0.9447 | [0.9372, 0.9517] | [+0.0182, +0.0285] beat the best single model |
| type:ASC | ASC of svm, xgb, mlp | 0.9406 | 0.9447 | [0.9372, 0.9517] | [+0.0182, +0.0285] beat the best single model |
| type:ARC | ARC of lr, svm, xgb, mlp | 0.9283 | 0.9432 | [0.9357, 0.9507] | [+0.0161, +0.0272] beat the best single model |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.9387 | 0.9393 | [0.9312, 0.9471] | [+0.0132, +0.0223] beat the best single model |
| type:WRCDS | WRCDS of lr, svm, xgb, mlp | 0.9302 | 0.9427 | [0.9349, 0.9502] | [+0.0161, +0.0259] beat the best single model |
| type:WSCP | WSCP of svm, xgb, mlp | 0.9402 | 0.9447 | [0.9372, 0.9515] | [+0.0182, +0.0280] beat the best single model |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.9318 | 0.9385 | [0.9310, 0.9460] | [+0.0104, +0.0236] beat the best single model |
| k2 | ASC of xgb, mlp | 0.9371 | 0.9434 | [0.9359, 0.9502] | [+0.0171, +0.0262] beat the best single model |
| k3 | ASC of svm, xgb, mlp | 0.9406 | 0.9447 | [0.9372, 0.9517] | [+0.0182, +0.0285] beat the best single model |
| k4 | WSCP of knn, svm, xgb, mlp | 0.9386 | 0.9442 | [0.9362, 0.9512] | [+0.0174, +0.0278] beat the best single model |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9324 | 0.9424 | [0.9346, 0.9497] | [+0.0156, +0.0262] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9032 | 0.9032 | 0.8853 | 0.8853 | yes | A | 1.1 |
| nearest neighbours | neighbours | 0.8744 | 0.8744 | 0.9271 | 0.9271 | yes | B | 0.5 |
| SVM (RBF kernel) | kernel | 0.8858 | 0.8858 | 0.9286 | 0.9286 | yes | C | 4.4 |
| XGBoost | boosted trees | 0.8935 | 0.8935 | 0.9486 | 0.9486 | yes | D | 38.6 |
| neural network (MLP) | neural network | 0.9231 | 0.9231 | 0.9216 | 0.9216 | yes | E | 14.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9364 | ASC of lr+xgb+mlp: 0.9499 | [+0.0096, +0.0176] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.3479 | WSCDS | +0.0034 |
| AC | lr, svm | 0.3091 | ASC | -0.0332 |
| BC | knn, svm | 0.2951 | WSCDS | +0.0112 |
| CD | svm, xgb | 0.2734 | ASC | +0.0052 |
| DE | xgb, mlp | 0.1311 | ASC | -0.0052 |
| BE | knn, mlp | 0.1077 | WSCDS | +0.0026 |
| AD | lr, xgb | 0.0729 | WSCDS | +0.0021 |
| AE | lr, mlp | 0.0597 | ASC | -0.0021 |
| AB | lr, knn | 0.0511 | WSCP | +0.0036 |
| BD | knn, xgb | 0.0350 | WSCDS | +0.0054 |

## Notes

- The benchmark's leave-one-person-out results are the mean of nine folds (eight people to train, one to test); ours are one split with people held out, and ten more such splits. Both measure accuracy on people never seen in training.
- Features follow the thesis without its 16 features that combine units and its two age-normalised heart-rate features, so that each feature belongs to one sensor (119 inputs instead of 137).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

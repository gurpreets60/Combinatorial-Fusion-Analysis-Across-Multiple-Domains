# SWE-01: Defective software modules (NASA PC4)

Run 2026-12-13 07:46 (1.15 min). 1,287 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Shepperd M., Song Q., Sun Z., Mair C. (2013). Data quality: some comments on the NASA software defect datasets. IEEE Transactions on Software Engineering 39(9), 1208-1215

## What was done, in order

1. **Split.** One random split (seed 0): 1,029 training items and 258 test items (37 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9362, test **0.9222**.
- CFA's choice (chosen on training): **WSCDS of AD** (logistic regression, XGBoost): training 0.9352, test **0.9229**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0234, +0.0241]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9222 (XGBoost), best combination 0.9304 (WSCDS of ABDE).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **-0.0001** (sd 0.0099); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.02, p = 0.984: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb, test 0.9229; difference [-0.0234, +0.0241]: no gain shown.

On the test part, 42 of 156 combinations score better than the best single model, and 91 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 26 | 7 of 26 |
| Diversity strength | 9 of 26 | 6 of 26 |
| Performance | 7 of 26 | 6 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9222 (xgb (ASC)) | mean 0.9395, range 0.9058 to 0.9628 |
| CFA's choice, test | 0.9229 (WSCDS of lr+xgb) | mean 0.9393, range 0.9012 to 0.9669 |
| CFA minus best single | +0.0006, 95% CI [-0.0234, +0.0241] | mean -0.0001, sd 0.0099, range -0.0187 to +0.0163 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.02, p = 0.984: no gain shown |

Between splits the best single model's test AUC moved over 0.0570 and the difference over 0.0350 (one split's 95% interval is 0.0403 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9222 | yes | WSCDS of lr+xgb | 0.9229 | +0.0006 [-0.0234, +0.0241] | no gain shown | 6 of 10 | 27% |
| 1 | xgb (ASC): 0.9058 | yes | WSCP of svm+xgb+mlp | 0.9012 | -0.0046 [-0.0300, +0.0183] | no gain shown | 4 of 10 | 22% |
| 2 | xgb (ASC): 0.9555 | yes | WSCDS of xgb+mlp | 0.9562 | +0.0006 [-0.0120, +0.0147] | no gain shown | 2 of 10 | 12% |
| 3 | xgb (ASC): 0.9436 | yes | WSCDS of xgb+mlp | 0.9349 | -0.0087 [-0.0285, +0.0089] | no gain shown | 2 of 10 | 12% |
| 4 | xgb (ASC): 0.9481 | yes | WRCDS of lr+svm+xgb | 0.9402 | -0.0079 [-0.0303, +0.0143] | no gain shown | 2 of 10 | 25% |
| 5 | xgb (ASC): 0.9318 | yes | ARC of xgb+mlp | 0.9482 | +0.0163 [-0.0029, +0.0374] | no gain shown | 2 of 10 | 100% |
| 6 | xgb (ASC): 0.9628 | yes | WSCDS of xgb+mlp | 0.9669 | +0.0041 [-0.0082, +0.0170] | no gain shown | 2 of 10 | 62% |
| 7 | xgb (ASC): 0.9365 | yes | WSCP of lr+svm+xgb | 0.9350 | -0.0014 [-0.0192, +0.0187] | no gain shown | 2 of 10 | 12% |
| 8 | xgb (ASC): 0.9429 | yes | WSCDS of lr+xgb | 0.9242 | -0.0187 [-0.0538, +0.0059] | no gain shown | 2 of 10 | 25% |
| 9 | xgb (ASC): 0.9303 | yes | ARC of lr+xgb | 0.9422 | +0.0119 [-0.0094, +0.0361] | no gain shown | 4 of 10 | 58% |
| 10 | xgb (ASC): 0.9545 | yes | WSCDS of xgb+mlp | 0.9609 | +0.0064 [-0.0086, +0.0221] | no gain shown | 2 of 10 | 75% |

## Beside the paper's numbers

| | Value |
|---|---|
| Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own | not comparable |
| Ours: best single, chosen on training (test part) | 0.9222 |
| Ours: CFA's choice, chosen on training (test part) | 0.9229 |
| Ours over 11 splits: best single, mean | 0.9395 |
| Ours over 11 splits: CFA's choice, mean | 0.9393 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9362 | 0.9222 | [0.8771, 0.9587] | - |
| cfa | WSCDS of lr, xgb | 0.9352 | 0.9229 | [0.8803, 0.9626] | [-0.0234, +0.0241] no gain shown |
| type:ASC | ASC of lr, svm, xgb | 0.9348 | 0.9166 | [0.8640, 0.9619] | [-0.0409, +0.0243] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9319 | 0.9218 | [0.8806, 0.9591] | [-0.0239, +0.0259] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.9352 | 0.9229 | [0.8803, 0.9626] | [-0.0234, +0.0241] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.9342 | 0.9184 | [0.8693, 0.9608] | [-0.0242, +0.0154] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.9350 | 0.9168 | [0.8646, 0.9620] | [-0.0398, +0.0243] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.9314 | 0.9213 | [0.8801, 0.9590] | [-0.0244, +0.0254] no gain shown |
| k2 | WSCDS of lr, xgb | 0.9352 | 0.9229 | [0.8803, 0.9626] | [-0.0234, +0.0241] no gain shown |
| k3 | WSCP of lr, svm, xgb | 0.9350 | 0.9168 | [0.8646, 0.9620] | [-0.0398, +0.0243] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9313 | 0.9186 | [0.8661, 0.9642] | [-0.0407, +0.0263] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9255 | 0.9289 | [0.8893, 0.9651] | [-0.0133, +0.0275] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8952 | 0.8952 | 0.8866 | 0.8865 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8622 | 0.8622 | 0.8824 | 0.8824 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.8929 | 0.8929 | 0.8793 | 0.8791 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.9362 | 0.9362 | 0.9222 | 0.9221 | yes | D | 1.0 |
| neural network (MLP) | neural network | 0.8849 | 0.8849 | 0.9076 | 0.9076 | yes | E | 1.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.5399 | WSCP of lr+svm+xgb: 0.6250 | [-0.0261, +0.2042] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1948 | WRCDS | -0.0038 |
| AC | lr, svm | 0.1539 | WRCP | +0.0082 |
| CE | svm, mlp | 0.1499 | WRCP | -0.0019 |
| BD | knn, xgb | 0.1250 | ARC | +0.0036 |
| BC | knn, svm | 0.1224 | ARC | +0.0167 |
| AB | lr, knn | 0.0752 | WRCDS | +0.0143 |
| BE | knn, mlp | 0.0656 | WRCDS | +0.0092 |
| DE | xgb, mlp | 0.0630 | WSCDS | +0.0031 |
| AD | lr, xgb | 0.0576 | WSCDS | +0.0006 |
| AE | lr, mlp | 0.0206 | WSCDS | -0.0046 |

## Notes

- 1,287 modules, 177 defective; small data sets get 10 extra splits, as everywhere.
- With so few defective modules in some projects, the test part holds only a handful of them: wide intervals.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

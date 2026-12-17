# ROB-09: Activity from five body-worn sensor units, all inputs pooled (five models)

Run 2026-12-14 22:12 (23.9 min). 9,120 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Altun K., Barshan B., Tuncel O. (2010). Comparative study on classifying human activities with miniature inertial and magnetic sensors. Pattern Recognition 43(10), 3605-3620; and Barshan B., Yuksek M.C. (2014). Recognizing daily and sports activities in two open source machine learning environments using body-worn sensor units. The Computer Journal 57(11), 1649-1667

## What was done, in order

1. **Split.** One random split (seed 0): 6,840 training items and 2,280 test items (1170 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0526; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.8865, test **0.8882**.
- CFA's choice (chosen on training): **ARC of AD** (logistic regression, XGBoost): training 0.9057, test **0.9254**.
- No skill on the test part (the training class shares): 0.0526.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0285, +0.0465]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9070 (XGBoost), best combination 0.9303 (ARC of DE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0075** (sd 0.0205); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.56, p = 0.586: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+xgb, test 0.9254; difference [+0.0285, +0.0465]: beat the best single model.

On the test part, 130 of 156 combinations score better than the best single model, and 45 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 24 of 26 | 20 of 26 |
| Diversity strength | 23 of 26 | 20 of 26 |
| Performance | 24 of 26 | 19 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8882 (lr (ASC)) | mean 0.9138, range 0.8833 to 0.9421 |
| CFA's choice, test | 0.9254 (ARC of lr+xgb) | mean 0.9213, range 0.8895 to 0.9632 |
| CFA minus best single | +0.0373, 95% CI [+0.0285, +0.0465] | mean +0.0075, sd 0.0205, range -0.0268 to +0.0373 |
| Verdict | beat the best single model | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 6, no gain shown: 2, worse: 3 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.56, p = 0.586: no gain shown |

Between splits the best single model's test accuracy moved over 0.0588 and the difference over 0.0640 (one split's 95% interval is 0.0155 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.8882 | yes | ARC of lr+xgb | 0.9254 | +0.0373 [+0.0285, +0.0465] | beat the best single model | 5 of 10 | 83% |
| 1 | mlp (ASC): 0.9066 | yes | ASC of xgb+mlp | 0.9175 | +0.0110 [+0.0048, +0.0180] | beat the best single model | 5 of 10 | 55% |
| 2 | lr (ASC): 0.9241 | yes | ASC of lr+xgb | 0.9079 | -0.0162 [-0.0254, -0.0070] | worse than the best single model | 5 of 10 | 69% |
| 3 | mlp (ASC): 0.9162 | yes | WSCDS of xgb+mlp | 0.9171 | +0.0009 [-0.0083, +0.0101] | no gain shown | 5 of 10 | 8% |
| 4 | lr (ASC): 0.9013 | yes | ARC of lr+svm | 0.8895 | -0.0118 [-0.0184, -0.0061] | worse than the best single model | 5 of 10 | 56% |
| 5 | lr (ASC): 0.8833 | yes | WSCDS of lr+knn+svm+xgb | 0.8934 | +0.0101 [+0.0044, +0.0162] | beat the best single model | 5 of 10 | 62% |
| 6 | mlp (ASC): 0.9421 | yes | ASC of xgb+mlp | 0.9154 | -0.0268 [-0.0355, -0.0175] | worse than the best single model | 5 of 10 | 4% |
| 7 | lr (ASC): 0.9289 | yes | ASC of lr+svm+xgb | 0.9364 | +0.0075 [+0.0035, +0.0114] | beat the best single model | 5 of 10 | 55% |
| 8 | mlp (ASC): 0.9263 | yes | WSCDS of xgb+mlp | 0.9346 | +0.0083 [+0.0000, +0.0162] | no gain shown | 5 of 10 | 42% |
| 9 | mlp (ASC): 0.9303 | yes | ASC of xgb+mlp | 0.9632 | +0.0329 [+0.0237, +0.0421] | beat the best single model | 5 of 10 | 28% |
| 10 | xgb (ASC): 0.9044 | yes | WSCDS of lr+xgb | 0.9338 | +0.0294 [+0.0206, +0.0382] | beat the best single model | 5 of 10 | 97% |

## Beside the paper's numbers

| | Value |
|---|---|
| Altun et al. 2010, leave one person out: SVM | 0.876 |
| ... k nearest neighbours (k = 7) | 0.869 |
| ... least squares | 0.853 |
| ... dynamic time warping (DTW2) | 0.852 |
| ... Bayesian decision | 0.758 |
| ... neural network | 0.743 |
| Barshan & Yuksek 2014, leave one person out, all five units: neural network (WEKA) | 0.91 |
| ... SVM (WEKA) | 0.899 |
| ... naive Bayes (WEKA) | 0.892 |
| ... random forest (WEKA) | 0.868 |
| ... one unit only, best of their classifiers: torso (SVM) | 0.703 |
| ... right arm (SVM) | 0.676 |
| ... left arm (SVM) | 0.655 |
| ... right leg (SVM) | 0.834 |
| ... left leg (SVM) | 0.841 |
| Ours: best single, chosen on training (test part) | 0.8882 |
| Ours: CFA's choice, chosen on training (test part) | 0.9254 |
| Ours over 11 splits: best single, mean | 0.9138 |
| Ours over 11 splits: CFA's choice, mean | 0.9213 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8865 | 0.8882 | [0.8737, 0.9013] | - |
| cfa | ARC of lr, xgb | 0.9057 | 0.9254 | [0.9140, 0.9360] | [+0.0285, +0.0465] beat the best single model |
| type:ASC | ASC of lr, xgb | 0.9006 | 0.9224 | [0.9114, 0.9333] | [+0.0268, +0.0425] beat the best single model |
| type:ARC | ARC of lr, xgb | 0.9057 | 0.9254 | [0.9140, 0.9360] | [+0.0285, +0.0465] beat the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.9000 | 0.9228 | [0.9118, 0.9338] | [+0.0268, +0.0430] beat the best single model |
| type:WRCDS | WRCDS of lr, svm, xgb, mlp | 0.8987 | 0.9075 | [0.8947, 0.9193] | [+0.0140, +0.0254] beat the best single model |
| type:WSCP | WSCP of lr, xgb | 0.9020 | 0.9215 | [0.9101, 0.9325] | [+0.0263, +0.0412] beat the best single model |
| type:WRCP | WRCP of lr, xgb, mlp | 0.8966 | 0.9254 | [0.9145, 0.9364] | [+0.0294, +0.0456] beat the best single model |
| k2 | ARC of lr, xgb | 0.9057 | 0.9254 | [0.9140, 0.9360] | [+0.0285, +0.0465] beat the best single model |
| k3 | WSCDS of lr, xgb, mlp | 0.8988 | 0.9075 | [0.8947, 0.9193] | [+0.0132, +0.0254] beat the best single model |
| k4 | WRCDS of lr, svm, xgb, mlp | 0.8987 | 0.9075 | [0.8947, 0.9193] | [+0.0140, +0.0254] beat the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8886 | 0.9004 | [0.8868, 0.9136] | [+0.0070, +0.0184] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8865 | 0.8865 | 0.8882 | 0.8882 | yes | A | 6.1 |
| nearest neighbours | neighbours | 0.8506 | 0.8506 | 0.8535 | 0.8535 | yes | B | 0.5 |
| SVM (RBF kernel) | kernel | 0.8418 | 0.8418 | 0.8851 | 0.8851 | yes | C | 30.0 |
| XGBoost | boosted trees | 0.8446 | 0.8446 | 0.9070 | 0.9070 | yes | D | 1300.9 |
| neural network (MLP) | neural network | 0.8768 | 0.8768 | 0.8978 | 0.8978 | yes | E | 11.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.8822 | ARC of lr+xgb: 0.9221 | [+0.0316, +0.0490] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2845 | ARC | +0.0206 |
| AC | lr, svm | 0.2790 | WRCDS | -0.0004 |
| CE | svm, mlp | 0.2787 | WSCP | -0.0018 |
| BC | knn, svm | 0.2625 | ARC | -0.0189 |
| AB | lr, knn | 0.1342 | WRCDS | -0.0092 |
| BE | knn, mlp | 0.1290 | ARC | -0.0298 |
| AD | lr, xgb | 0.1165 | ARC | +0.0184 |
| DE | xgb, mlp | 0.1104 | ASC | +0.0101 |
| BD | knn, xgb | 0.0605 | ARC | -0.0281 |
| AE | lr, mlp | 0.0083 | ARC | -0.0031 |

## Notes

- The papers' leave-one-person-out results are the mean of eight folds (seven people to train, one to test); ours are one split with one or two people held out, and ten more such splits. Both measure accuracy on people never seen in training.
- The papers keep 30 principal components of the 1,170 features (fitted on all windows); every model here gets all 1,170 (pooled) or a unit's 234 (views), scaled on the training part only.
- XGBoost ran on the GPU here (the same settings; the panel uses the GPU above 20,000 training rows, where it is faster).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

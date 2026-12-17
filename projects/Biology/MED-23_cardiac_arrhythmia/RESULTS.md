# MED-23: Cardiac arrhythmia

Run 2026-12-13 08:25 (2.75 min). 452 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Güvenir H.A., Acar B., Demiröz G., Çekin A. (1997). A supervised machine learning algorithm for arrhythmia analysis. Computers in Cardiology 1997, 433-436

## What was done, in order

1. **Split.** One random split (seed 0): 361 training items and 91 test items (278 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5429; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7479, test **0.7363**.
- CFA's choice (chosen on training): **WRCDS of AD** (logistic regression, XGBoost): training 0.7368, test **0.7363**.
- No skill on the test part (the training class shares): 0.5385.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0440, +0.0440]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7363 (XGBoost), best combination 0.7363 (ASC of AD).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 1, behind in 9; mean difference **-0.0210** (sd 0.0180); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.99, p = 0.075: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+xgb, test 0.7363; difference [-0.0440, +0.0440]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 13 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7363 (xgb (ASC)) | mean 0.7463, range 0.6813 to 0.7912 |
| CFA's choice, test | 0.7363 (WRCDS of lr+xgb) | mean 0.7253, range 0.6593 to 0.8022 |
| CFA minus best single | +0.0000, 95% CI [-0.0440, +0.0440] | mean -0.0210, sd 0.0180, range -0.0549 to +0.0110 |
| Verdict | no gain shown | CFA ahead in 1, tied in 1, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.99, p = 0.075: no gain shown |

Between splits the best single model's test accuracy moved over 0.1099 and the difference over 0.0659 (one split's 95% interval is 0.1019 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7363 | yes | WRCDS of lr+xgb | 0.7363 | +0.0000 [-0.0440, +0.0440] | no gain shown | 5 of 10 | 0% |
| 1 | xgb (ASC): 0.7253 | no | ASC of lr+mlp | 0.6703 | -0.0549 [-0.1209, +0.0110] | no gain shown | 3 of 10 | 0% |
| 2 | xgb (ASC): 0.7912 | yes | WSCP of lr+xgb | 0.8022 | +0.0110 [-0.0440, +0.0659] | no gain shown | 5 of 10 | 2% |
| 3 | xgb (ASC): 0.7692 | yes | WRCDS of lr+xgb | 0.7473 | -0.0220 [-0.0549, +0.0000] | no gain shown | 5 of 10 | 0% |
| 4 | xgb (ASC): 0.7253 | yes | WSCP of lr+xgb | 0.6923 | -0.0330 [-0.0772, +0.0110] | no gain shown | 5 of 10 | 3% |
| 5 | xgb (ASC): 0.7802 | yes | WRCDS of lr+xgb | 0.7692 | -0.0110 [-0.0330, +0.0000] | no gain shown | 5 of 10 | 0% |
| 6 | xgb (ASC): 0.7363 | yes | ASC of lr+xgb | 0.7143 | -0.0220 [-0.0879, +0.0440] | no gain shown | 5 of 10 | 1% |
| 7 | xgb (ASC): 0.7692 | yes | WRCDS of lr+xgb | 0.7363 | -0.0330 [-0.0772, +0.0110] | no gain shown | 5 of 10 | 0% |
| 8 | xgb (ASC): 0.6813 | no | WSCP of lr+mlp | 0.6593 | -0.0220 [-0.0989, +0.0549] | no gain shown | 2 of 10 | 12% |
| 9 | xgb (ASC): 0.7363 | yes | WSCP of lr+xgb | 0.7033 | -0.0330 [-0.0989, +0.0330] | no gain shown | 5 of 10 | 0% |
| 10 | xgb (ASC): 0.7582 | yes | WRCDS of lr+xgb | 0.7473 | -0.0110 [-0.0659, +0.0440] | no gain shown | 5 of 10 | 4% |

## Beside the paper's numbers

| | Value |
|---|---|
| Güvenir et al. 1997: VFI5, 10-fold cross-validation, accuracy | 0.62 |
| ... naive Bayes | 0.5 |
| ... nearest neighbour | 0.53 |
| Reproduced here: our nb, 10-fold cross-validation (their set-up) | accuracy 0.1284 (sd 0.0377) |
| Reproduced here: our knn, 10-fold cross-validation (their set-up) | accuracy 0.5642 (sd 0.0245) |
| Reproduced here: our naive Bayes on inputs cut into 10 equal-width bins, the same folds | accuracy 0.6104 (sd 0.0369) |
| Ours: best single, chosen on training (test part) | 0.7363 |
| Ours: CFA's choice, chosen on training (test part) | 0.7363 |
| Ours over 11 splits: best single, mean | 0.7463 |
| Ours over 11 splits: CFA's choice, mean | 0.7253 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7479 | 0.7363 | [0.6374, 0.8242] | - |
| cfa | WRCDS of lr, xgb | 0.7368 | 0.7363 | [0.6374, 0.8242] | [-0.0440, +0.0440] no gain shown |
| type:ASC | ASC of lr, xgb | 0.7230 | 0.7363 | [0.6481, 0.8242] | [-0.0549, +0.0549] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.7119 | 0.7143 | [0.6154, 0.8022] | [-0.0769, +0.0330] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.7230 | 0.7363 | [0.6481, 0.8242] | [-0.0549, +0.0549] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.7368 | 0.7363 | [0.6374, 0.8242] | [-0.0440, +0.0440] no gain shown |
| type:WSCP | WSCP of lr, xgb | 0.7285 | 0.7363 | [0.6481, 0.8242] | [-0.0549, +0.0549] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.7119 | 0.6813 | [0.5824, 0.7692] | [-0.1209, +0.0110] no gain shown |
| k2 | WRCDS of lr, xgb | 0.7368 | 0.7363 | [0.6374, 0.8242] | [-0.0440, +0.0440] no gain shown |
| k3 | WSCDS of lr, knn, xgb | 0.7202 | 0.7143 | [0.6154, 0.8022] | [-0.0769, +0.0330] no gain shown |
| k4 | WRCDS of lr, knn, svm, xgb | 0.7119 | 0.6813 | [0.5714, 0.7692] | [-0.1209, +0.0110] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.7008 | 0.6923 | [0.5934, 0.7802] | [-0.0992, +0.0110] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6731 | 0.6731 | 0.6593 | 0.6593 | yes | A | 2.3 |
| nearest neighbours | neighbours | 0.5762 | 0.5762 | 0.5604 | 0.5604 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6233 | 0.6233 | 0.5824 | 0.5824 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.7479 | 0.7479 | 0.7363 | 0.7363 | yes | D | 12.3 |
| neural network (MLP) | neural network | 0.6759 | 0.6759 | 0.6813 | 0.6813 | yes | E | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.4394 | WRCDS of lr+xgb: 0.4652 | [-0.0234, +0.0837] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, svm | 0.7421 | WSCP | -0.0220 |
| CD | svm, xgb | 0.7349 | WRCDS | -0.0110 |
| BC | knn, svm | 0.6103 | WSCDS | +0.0000 |
| CE | svm, mlp | 0.5983 | WRCDS | +0.0110 |
| AE | lr, mlp | 0.1712 | WRCP | -0.0220 |
| DE | xgb, mlp | 0.1636 | ASC | -0.0220 |
| AB | lr, knn | 0.1502 | WSCP | -0.0110 |
| BD | knn, xgb | 0.1381 | WSCP | -0.0330 |
| BE | knn, mlp | 0.0705 | WSCDS | +0.0110 |
| AD | lr, xgb | 0.0244 | WRCDS | +0.0000 |

## Notes

- Classes 11-13 (atrioventricular blocks) have no patients in the file; 13 classes remain, three with 5 or fewer patients, so some test parts lack a class.
- The J angle (missing for 376 patients) is left out; the few other missing values get the training median.
- Our nb is Gaussian naive Bayes. It fails here (0.13, below the 0.54 share of normal patients): 53 to 138 of the 278 inputs are constant within each class, so their fitted spread is near zero and one differing value rules a class out. Naive Bayes on binned inputs avoids this. Which form the paper used could not be checked.
- 452 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

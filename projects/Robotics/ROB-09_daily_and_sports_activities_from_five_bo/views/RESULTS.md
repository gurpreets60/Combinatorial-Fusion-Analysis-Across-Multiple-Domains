# ROB-09: Activity from five body-worn sensor units, one model per view (5 views)

Run 2026-12-14 23:03 (51.33 min). 9,120 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Altun K., Barshan B., Tuncel O. (2010). Comparative study on classifying human activities with miniature inertial and magnetic sensors. Pattern Recognition 43(10), 3605-3620; and Barshan B., Yuksek M.C. (2014). Recognizing daily and sports activities in two open source machine learning environments using body-worn sensor units. The Computer Journal 57(11), 1649-1667

## What was done, in order

1. **Split.** One random split (seed 0): 6,840 training items and 2,280 test items (1170 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0526; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates and the best of the rest): A = T, B = RA, C = LA, D = RL, E = LL. The best single model (LA) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **LA** (score form): training 0.8317, test **0.7491**.
- CFA's choice (chosen on training): **WSCDS of ABCDE** (T, RA, LA, RL, LL): training 0.9089, test **0.9114**.
- No skill on the test part (the training class shares): 0.0526.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.1469, +0.1772]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8820 (LL), best combination 0.9219 (ASC of ABCDE).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0551** (sd 0.0520); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.63, p = 0.135: **no gain shown**.

On the test part, 156 of 156 combinations score better than the best single model, and 114 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 26 | 26 of 26 |
| Diversity strength | 26 of 26 | 26 of 26 |
| Performance | 26 of 26 | 26 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7491 (LA (ASC)) | mean 0.8639, range 0.7491 to 0.9149 |
| CFA's choice, test | 0.9114 (WSCDS of T+RA+LA+RL+LL) | mean 0.9190, range 0.8754 to 0.9640 |
| CFA minus best single | +0.1623, 95% CI [+0.1469, +0.1772] | mean +0.0551, sd 0.0520, range -0.0224 to +0.1623 |
| Verdict | beat the best single model | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 9, no gain shown: 1, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.63, p = 0.135: no gain shown |

Between splits the best single model's test accuracy moved over 0.1658 and the difference over 0.1846 (one split's 95% interval is 0.0232 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | LA (ASC): 0.7491 | yes | WSCDS of T+RA+LA+RL+LL | 0.9114 | +0.1623 [+0.1469, +0.1772] | beat the best single model | 2 of 10 | 100% |
| 1 | LL (ASC): 0.8509 | yes | WSCDS of T+RA+LA+RL+LL | 0.9039 | +0.0531 [+0.0417, +0.0645] | beat the best single model | 7 of 10 | 85% |
| 2 | LL (ASC): 0.9035 | yes | WSCDS of T+LA+RL+LL | 0.9224 | +0.0189 [+0.0096, +0.0289] | beat the best single model | 5 of 10 | 72% |
| 3 | LL (ASC): 0.8978 | yes | ASC of LA+LL | 0.8754 | -0.0224 [-0.0329, -0.0118] | worse than the best single model | 6 of 10 | 10% |
| 4 | LL (ASC): 0.8443 | yes | WSCDS of T+RA+LA+RL+LL | 0.9145 | +0.0702 [+0.0570, +0.0829] | beat the best single model | 5 of 10 | 81% |
| 5 | RL (ASC): 0.8083 | yes | WSCP of T+RA+LA+RL+LL | 0.9101 | +0.1018 [+0.0886, +0.1154] | beat the best single model | 4 of 10 | 98% |
| 6 | LL (ASC): 0.9035 | yes | WSCP of T+LA+RL+LL | 0.9346 | +0.0311 [+0.0224, +0.0399] | beat the best single model | 5 of 10 | 74% |
| 7 | LL (ASC): 0.8715 | yes | ASC of T+LA+RL+LL | 0.9307 | +0.0592 [+0.0478, +0.0702] | beat the best single model | 4 of 10 | 76% |
| 8 | LL (ASC): 0.8904 | yes | ASC of T+RA+RL+LL | 0.8882 | -0.0022 [-0.0145, +0.0096] | no gain shown | 2 of 10 | 24% |
| 9 | RL (ASC): 0.8684 | yes | ASC of T+RA+RL+LL | 0.9640 | +0.0956 [+0.0833, +0.1092] | beat the best single model | 5 of 10 | 79% |
| 10 | LL (ASC): 0.9149 | yes | WSCP of T+RA+LA+RL+LL | 0.9535 | +0.0386 [+0.0285, +0.0482] | beat the best single model | 5 of 10 | 46% |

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
| Ours: best single, chosen on training (test part) | 0.7491 |
| Ours: CFA's choice, chosen on training (test part) | 0.9114 |
| Ours over 11 splits: best single, mean | 0.8639 |
| Ours over 11 splits: CFA's choice, mean | 0.9190 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of LA | 0.8317 | 0.7491 | [0.7311, 0.7667] | - |
| cfa | WSCDS of T, RA, LA, RL, LL | 0.9089 | 0.9114 | [0.8996, 0.9228] | [+0.1469, +0.1772] beat the best single model |
| type:ASC | ASC of T, LA, RL, LL | 0.9088 | 0.9013 | [0.8890, 0.9136] | [+0.1342, +0.1697] beat the best single model |
| type:ARC | ARC of T, LA, RL, LL | 0.9015 | 0.9000 | [0.8881, 0.9127] | [+0.1338, +0.1689] beat the best single model |
| type:WSCDS | WSCDS of T, RA, LA, RL, LL | 0.9089 | 0.9114 | [0.8996, 0.9228] | [+0.1469, +0.1772] beat the best single model |
| type:WRCDS | WRCDS of T, LA, RL, LL | 0.8925 | 0.8996 | [0.8877, 0.9123] | [+0.1320, +0.1689] beat the best single model |
| type:WSCP | WSCP of T, RA, LA, RL, LL | 0.9076 | 0.9162 | [0.9048, 0.9281] | [+0.1509, +0.1842] beat the best single model |
| type:WRCP | WRCP of T, LA, RL, LL | 0.8984 | 0.9018 | [0.8899, 0.9149] | [+0.1351, +0.1702] beat the best single model |
| k2 | ASC of LA, RL | 0.9031 | 0.8241 | [0.8083, 0.8399] | [+0.0623, +0.0868] beat the best single model |
| k3 | WSCDS of T, LA, RL | 0.9045 | 0.8658 | [0.8522, 0.8803] | [+0.1022, +0.1307] beat the best single model |
| k4 | ASC of T, LA, RL, LL | 0.9088 | 0.9013 | [0.8890, 0.9136] | [+0.1342, +0.1697] beat the best single model |
| k5 | WSCDS of T, RA, LA, RL, LL | 0.9089 | 0.9114 | [0.8996, 0.9228] | [+0.1469, +0.1772] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| T |  | 0.7918 | 0.7918 | 0.8360 | 0.8360 | yes | A | 54.1 |
| RA |  | 0.7012 | 0.7012 | 0.8096 | 0.8096 | yes | B | 63.9 |
| LA |  | 0.8317 | 0.8317 | 0.7491 | 0.7491 | yes | C | 63.5 |
| RL |  | 0.8295 | 0.8295 | 0.8351 | 0.8351 | yes | D | 48.9 |
| LL |  | 0.8300 | 0.8300 | 0.8820 | 0.8820 | yes | E | 48.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | T, RA, LA, RL, LL | LA (ASC): 0.7419 | WSCDS of T+RA+LA+RL+LL: 0.9057 | [+0.1494, +0.1802] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | RA, LA | 0.0545 | WSCP | -0.0149 |
| AB | T, RA | 0.0379 | WSCP | +0.0386 |
| CD | LA, RL | 0.0359 | ASC | -0.0110 |
| BE | RA, LL | 0.0329 | WSCP | +0.0083 |
| BD | RA, RL | 0.0325 | WSCP | +0.0561 |
| AD | T, RL | 0.0301 | WSCDS | +0.0263 |
| DE | RL, LL | 0.0266 | WSCP | -0.0066 |
| CE | LA, LL | 0.0241 | ARC | -0.0351 |
| AC | T, LA | 0.0209 | ASC | +0.0268 |
| AE | T, LL | 0.0065 | ASC | +0.0048 |

## Notes

- The papers' leave-one-person-out results are the mean of eight folds (seven people to train, one to test); ours are one split with one or two people held out, and ten more such splits. Both measure accuracy on people never seen in training.
- The papers keep 30 principal components of the 1,170 features (fitted on all windows); every model here gets all 1,170 (pooled) or a unit's 234 (views), scaled on the training part only.
- XGBoost ran on the GPU here (the same settings; the panel uses the GPU above 20,000 training rows, where it is faster).
- The views: T (234 inputs: torso), RA (234 inputs: right arm), LA (234 inputs: left arm), RL (234 inputs: right leg), LL (234 inputs: left leg). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

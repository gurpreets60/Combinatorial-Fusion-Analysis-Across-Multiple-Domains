# FIN-05/3year: Polish company bankruptcy, 3rd-year data (status after 3 years)

Run 2026-12-13 05:20 (3.12 min). 10,503 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. Expert Systems with Applications 58, 93-101

## What was done, in order

1. **Split.** One random split (seed 0): 8,402 training items and 2,101 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9189, test **0.9400**.
- CFA's choice (chosen on training): **WSCP of ACD** (logistic regression, SVM (RBF kernel), XGBoost): training 0.8745, test **0.9150**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0502, -0.0034]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9400 (XGBoost), best combination 0.9193 (WSCP of CD).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.0340** (sd 0.0125); corrected resampled t-test (Nadeau & Bengio 2003): t = -4.67, p = 0.001: **worse than the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+svm+xgb, test 0.9150; difference [-0.0502, -0.0034]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 63 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9400 (xgb (ASC)) | mean 0.9301, range 0.9121 to 0.9489 |
| CFA's choice, test | 0.9150 (WSCP of lr+svm+xgb) | mean 0.8961, range 0.8635 to 0.9400 |
| CFA minus best single | -0.0250, 95% CI [-0.0502, -0.0034] | mean -0.0340, sd 0.0125, range -0.0486 to -0.0088 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 1, worse: 10 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -4.67, p = 0.001: worse than the best single model |

Between splits the best single model's test AUC moved over 0.0368 and the difference over 0.0398 (one split's 95% interval is 0.0491 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9400 | yes | WSCP of lr+svm+xgb | 0.9150 | -0.0250 [-0.0502, -0.0034] | worse than the best single model | 5 of 10 | 0% |
| 1 | xgb (ASC): 0.9489 | yes | WSCP of svm+xgb | 0.9400 | -0.0088 [-0.0338, +0.0122] | no gain shown | 2 of 10 | 0% |
| 2 | xgb (ASC): 0.9133 | yes | WSCDS of lr+xgb | 0.8729 | -0.0403 [-0.0725, -0.0126] | worse than the best single model | 5 of 10 | 0% |
| 3 | xgb (ASC): 0.9465 | yes | WSCP of lr+svm+xgb | 0.9199 | -0.0266 [-0.0461, -0.0083] | worse than the best single model | 6 of 10 | 0% |
| 4 | xgb (ASC): 0.9121 | yes | ARC of knn+xgb | 0.8635 | -0.0486 [-0.0646, -0.0327] | worse than the best single model | 2 of 10 | 0% |
| 5 | xgb (ASC): 0.9286 | yes | ARC of knn+xgb | 0.8801 | -0.0486 [-0.0617, -0.0349] | worse than the best single model | 2 of 10 | 0% |
| 6 | xgb (ASC): 0.9180 | yes | WSCP of svm+xgb | 0.8906 | -0.0275 [-0.0549, -0.0014] | worse than the best single model | 2 of 10 | 0% |
| 7 | xgb (ASC): 0.9390 | yes | WSCP of svm+xgb | 0.9145 | -0.0244 [-0.0494, -0.0016] | worse than the best single model | 3 of 10 | 0% |
| 8 | xgb (ASC): 0.9259 | yes | WSCP of svm+xgb | 0.8877 | -0.0382 [-0.0645, -0.0125] | worse than the best single model | 2 of 10 | 0% |
| 9 | xgb (ASC): 0.9313 | yes | WSCP of svm+xgb | 0.8897 | -0.0416 [-0.0740, -0.0128] | worse than the best single model | 2 of 10 | 0% |
| 10 | xgb (ASC): 0.9273 | yes | WSCP of svm+xgb | 0.8830 | -0.0443 [-0.0831, -0.0071] | worse than the best single model | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9400 |
| Ours: CFA's choice, chosen on training (test part) | 0.9150 |
| Ours over 11 splits: best single, mean | 0.9301 |
| Ours over 11 splits: CFA's choice, mean | 0.8961 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9189 | 0.9400 | [0.9177, 0.9599] | - |
| cfa | WSCP of lr, svm, xgb | 0.8745 | 0.9150 | [0.8795, 0.9439] | [-0.0502, -0.0034] worse than the best single model |
| type:ASC | ASC of lr, svm, xgb | 0.8684 | 0.9114 | [0.8753, 0.9415] | [-0.0550, -0.0054] worse than the best single model |
| type:ARC | ARC of knn, xgb | 0.8678 | 0.8994 | [0.8762, 0.9215] | [-0.0544, -0.0274] worse than the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.8712 | 0.8980 | [0.8532, 0.9339] | [-0.0723, -0.0178] worse than the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.8661 | 0.9146 | [0.8924, 0.9367] | [-0.0454, -0.0062] worse than the best single model |
| type:WSCP | WSCP of lr, svm, xgb | 0.8745 | 0.9150 | [0.8795, 0.9439] | [-0.0502, -0.0034] worse than the best single model |
| type:WRCP | WRCP of knn, xgb | 0.8508 | 0.8847 | [0.8600, 0.9085] | [-0.0729, -0.0392] worse than the best single model |
| k2 | WSCP of svm, xgb | 0.8717 | 0.9193 | [0.8841, 0.9496] | [-0.0492, +0.0047] no gain shown |
| k3 | WSCP of lr, svm, xgb | 0.8745 | 0.9150 | [0.8795, 0.9439] | [-0.0502, -0.0034] worse than the best single model |
| k4 | WSCP of lr, svm, xgb, mlp | 0.8639 | 0.8981 | [0.8604, 0.9306] | [-0.0711, -0.0178] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8497 | 0.8908 | [0.8549, 0.9233] | [-0.0762, -0.0247] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7144 | 0.7144 | 0.7732 | 0.7732 | yes | A | 1.1 |
| nearest neighbours | neighbours | 0.6496 | 0.6496 | 0.7171 | 0.7171 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6611 | 0.6611 | 0.7614 | 0.7614 | yes | C | 4.0 |
| XGBoost | boosted trees | 0.9189 | 0.9189 | 0.9400 | 0.9400 | yes | D | 4.0 |
| neural network (MLP) | neural network | 0.7394 | 0.7394 | 0.7374 | 0.7374 | yes | E | 7.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.6440 | WSCP of lr+xgb: 0.6302 | [-0.0292, +0.0008] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2382 | WSCP | -0.0207 |
| BC | knn, svm | 0.2066 | WRCDS | +0.0171 |
| AC | lr, svm | 0.2003 | WSCP | +0.0360 |
| CE | svm, mlp | 0.1765 | WRCDS | +0.0247 |
| DE | xgb, mlp | 0.0992 | WSCDS | -0.0670 |
| BD | knn, xgb | 0.0835 | ARC | -0.0406 |
| AD | lr, xgb | 0.0761 | WSCDS | -0.0420 |
| AE | lr, mlp | 0.0538 | WSCDS | -0.0109 |
| BE | knn, mlp | 0.0420 | ARC | +0.0204 |
| AB | lr, knn | 0.0302 | WRCDS | +0.0142 |

## Notes

- The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so there is no published number to reproduce here.
- About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; they are clipped to the training 0.5-99.5th percentiles before standardising.
- The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year file has 515 bankrupt firms, so it has one split only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

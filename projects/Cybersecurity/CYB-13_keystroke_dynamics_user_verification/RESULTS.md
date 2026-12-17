# CYB-13: Keystroke-dynamics user verification, eleven published detectors

Run 2026-12-16 16:17 (0.02 min). 22,950 rows. Measure: mean equal-error rate per group (lower is better). 11 ready-made scoring systems.

Paper to compare with: Killourhy K.S., Maxion R.A. (2009). Comparing anomaly-detection algorithms for keystroke dynamics. DSN 2009, 125-134, Table 2

## What was done, in order

1. **Split.** One random split (seed 0): 40 training and 11 test subjects; none is divided.
2. **Score.** Eleven of the fourteen anomaly detectors of Killourhy & Maxion (2009), each trained on the subject's own first 200 typings and nothing else. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the subjects, then averaged.
3. **Choose (training part only).** Chance level of mean equal-error rate per group: 0.5006; 11 of 11 models beat it. Cognitive diversity of the 55 pairs, sorted: the knee is at pair 17 of 55; 11 candidates; kept (the best performers of the candidates): A = Manhattan, B = Manhattan (filter), C = Manhattan (scaled), D = Mahalanobis, E = Nearest neighbour (Mahalanobis), F = Outlier count (z-score). The best single model (Outlier count (z-score)) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the subjects). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **Outlier count (z-score)** (score form): training 0.0799, test **0.1022**.
- CFA's choice (chosen on training): **ASC of CEF** (Manhattan (scaled), Nearest neighbour (Mahalanobis), Outlier count (z-score)): training 0.0859, test **0.1168**.
- No skill on the test part (random scores): 0.4944.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0236, -0.0050]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.1022 (Outlier count (z-score)), best combination 0.1040 (WRCDS of EF).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.0064** (sd 0.0060); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.77, p = 0.107: **no gain shown**.

On the test part, 0 of 342 combinations score better than the best single model, and 15 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.1022 (Outlier count (z-score) (ASC)) | mean 0.0886, range 0.0649 to 0.1154 |
| CFA's choice, test | 0.1168 (ASC of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score)) | mean 0.0950, range 0.0632 to 0.1224 |
| CFA minus best single | -0.0145, 95% CI [-0.0236, -0.0050] | mean -0.0064, sd 0.0060, range -0.0145 to +0.0016 |
| Verdict | worse than the best single model | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 8, worse: 3 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.77, p = 0.107: no gain shown |

Between splits the best single model's test mean equal-error rate per group moved over 0.0505 and the difference over 0.0162 (one split's 95% interval is 0.0234 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | Outlier count (z-score) (ASC): 0.1022 | yes | ASC of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.1168 | -0.0145 [-0.0236, -0.0050] | worse than the best single model | 17 of 55 | 0% |
| 1 | Outlier count (z-score) (ASC): 0.0830 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0869 | -0.0038 [-0.0141, +0.0069] | no gain shown | 17 of 55 | 0% |
| 2 | Outlier count (z-score) (ASC): 0.0823 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0954 | -0.0131 [-0.0248, -0.0020] | worse than the best single model | 17 of 55 | 0% |
| 3 | Outlier count (z-score) (ASC): 0.0717 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0765 | -0.0048 [-0.0181, +0.0117] | no gain shown | 17 of 55 | 0% |
| 4 | Outlier count (z-score) (ASC): 0.0911 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0920 | -0.0008 [-0.0091, +0.0091] | no gain shown | 17 of 55 | 0% |
| 5 | Outlier count (z-score) (ASC): 0.0974 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.1057 | -0.0083 [-0.0208, +0.0065] | no gain shown | 17 of 55 | 0% |
| 6 | Outlier count (z-score) (ASC): 0.1154 | yes | ARC of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.1150 | +0.0004 [-0.0113, +0.0143] | no gain shown | 17 of 55 | 14% |
| 7 | Outlier count (z-score) (ASC): 0.0713 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0814 | -0.0101 [-0.0218, +0.0016] | no gain shown | 17 of 55 | 0% |
| 8 | Outlier count (z-score) (ASC): 0.1079 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.1224 | -0.0145 [-0.0262, -0.0010] | worse than the best single model | 17 of 55 | 0% |
| 9 | Outlier count (z-score) (ASC): 0.0873 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0900 | -0.0027 [-0.0154, +0.0102] | no gain shown | 17 of 55 | 0% |
| 10 | Outlier count (z-score) (ASC): 0.0649 | yes | WRCP of Manhattan (scaled)+Nearest neighbour (Mahalanobis)+Outlier count (z-score) | 0.0632 | +0.0016 [-0.0083, +0.0119] | no gain shown | 17 of 55 | 4% |

## Beside the paper's numbers

| | Value |
|---|---|
| Killourhy & Maxion 2009, Manhattan (scaled) (their average over 51 subjects) | 0.096 |
| Killourhy & Maxion 2009, Nearest neighbour (Mahalanobis) (their average over 51 subjects) | 0.1 |
| Killourhy & Maxion 2009, Outlier count (z-score) (their average over 51 subjects) | 0.102 |
| Killourhy & Maxion 2009, SVM (one-class) (their average over 51 subjects) | 0.102 |
| Killourhy & Maxion 2009, Mahalanobis (their average over 51 subjects) | 0.11 |
| Killourhy & Maxion 2009, Mahalanobis (normed) (their average over 51 subjects) | 0.11 |
| Killourhy & Maxion 2009, Manhattan (filter) (their average over 51 subjects) | 0.136 |
| Killourhy & Maxion 2009, Manhattan (their average over 51 subjects) | 0.153 |
| Killourhy & Maxion 2009, Euclidean (their average over 51 subjects) | 0.171 |
| Killourhy & Maxion 2009, Euclidean (normed) (their average over 51 subjects) | 0.215 |
| Killourhy & Maxion 2009, k-means (their average over 51 subjects) | 0.372 |
| Reproduced here: Our versions of their detectors in their own set-up, averaged over the 51 subjects: EER | Outlier count (z-score) 0.085, Manhattan (scaled) 0.096, Nearest neighbour (Mahalanobis) 0.100, Mahalanobis 0.110, Manhattan (filter) 0.128, Manhattan 0.153, k-means 0.155, Mahalanobis (normed) 0.162, SVM (one-class) 0.165, Euclidean 0.171, Euclidean (normed) 0.215 |
| Ours: best single, chosen on training (test part) | 0.1022 |
| Ours: CFA's choice, chosen on training (test part) | 0.1168 |
| Ours over 11 splits: best single, mean | 0.0886 |
| Ours over 11 splits: CFA's choice, mean | 0.0950 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of Outlier count (z-score) | 0.0799 | 0.1022 | [0.0623, 0.1461] | - |
| cfa | ASC of Manhattan (scaled), Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0859 | 0.1168 | [0.0760, 0.1580] | [-0.0236, -0.0050] worse than the best single model |
| type:ASC | ASC of Manhattan (scaled), Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0859 | 0.1168 | [0.0760, 0.1580] | [-0.0236, -0.0050] worse than the best single model |
| type:ARC | ARC of Manhattan (scaled), Outlier count (z-score) | 0.0868 | 0.1192 | [0.0792, 0.1596] | [-0.0277, -0.0060] worse than the best single model |
| type:WSCDS | WSCDS of Manhattan (scaled), Nearest neighbour (Mahalanobis) | 0.0869 | 0.1156 | [0.0796, 0.1548] | [-0.0265, -0.0015] worse than the best single model |
| type:WRCDS | WRCDS of Manhattan (scaled), Outlier count (z-score) | 0.0869 | 0.1216 | [0.0836, 0.1611] | [-0.0309, -0.0083] worse than the best single model |
| type:WSCP | WSCP of Manhattan (filter), Manhattan (scaled), Mahalanobis, Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0864 | 0.1166 | [0.0779, 0.1540] | [-0.0243, -0.0029] worse than the best single model |
| type:WRCP | WRCP of Manhattan (scaled), Outlier count (z-score) | 0.0866 | 0.1200 | [0.0796, 0.1598] | [-0.0273, -0.0078] worse than the best single model |
| k2 | WRCP of Manhattan (scaled), Outlier count (z-score) | 0.0866 | 0.1200 | [0.0796, 0.1598] | [-0.0273, -0.0078] worse than the best single model |
| k3 | ASC of Manhattan (scaled), Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0859 | 0.1168 | [0.0760, 0.1580] | [-0.0236, -0.0050] worse than the best single model |
| k4 | WSCP of Manhattan (filter), Manhattan (scaled), Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0865 | 0.1164 | [0.0770, 0.1552] | [-0.0245, -0.0022] worse than the best single model |
| k5 | WSCP of Manhattan (filter), Manhattan (scaled), Mahalanobis, Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0864 | 0.1166 | [0.0779, 0.1540] | [-0.0243, -0.0029] worse than the best single model |
| k6 | WSCP of Manhattan, Manhattan (filter), Manhattan (scaled), Mahalanobis, Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.0888 | 0.1171 | [0.0791, 0.1547] | [-0.0256, -0.0036] worse than the best single model |

## Every model

The mean equal-error rate per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| Euclidean |  | 0.1684 | 0.1684 | 0.1780 | 0.1780 | yes |  | 0.0 |
| Euclidean (normed) |  | 0.2100 | 0.2100 | 0.2340 | 0.2340 | yes |  | 0.0 |
| Manhattan |  | 0.1481 | 0.1481 | 0.1701 | 0.1701 | yes | A | 0.0 |
| Manhattan (filter) |  | 0.1240 | 0.1240 | 0.1438 | 0.1438 | yes | B | 0.0 |
| Manhattan (scaled) |  | 0.0889 | 0.0889 | 0.1218 | 0.1218 | yes | C | 0.0 |
| Mahalanobis |  | 0.1068 | 0.1068 | 0.1216 | 0.1216 | yes | D | 0.0 |
| Mahalanobis (normed) |  | 0.1539 | 0.1539 | 0.1911 | 0.1911 | yes |  | 0.0 |
| Nearest neighbour (Mahalanobis) |  | 0.0973 | 0.0973 | 0.1079 | 0.1079 | yes | E | 0.0 |
| Outlier count (z-score) |  | 0.0799 | 0.0799 | 0.1022 | 0.1022 | yes | F | 0.0 |
| SVM (one-class) |  | 0.1628 | 0.1628 | 0.1751 | 0.1751 | yes |  | 0.0 |
| k-means |  | 0.1525 | 0.1525 | 0.1642 | 0.1642 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| EF | Nearest neighbour (Mahalanobis), Outlier count (z-score) | 0.2718 | WRCDS | -0.0018 |
| DF | Mahalanobis, Outlier count (z-score) | 0.2660 | ASC | -0.0154 |
| AF | Manhattan, Outlier count (z-score) | 0.1597 | WSCDS | -0.0226 |
| BF | Manhattan (filter), Outlier count (z-score) | 0.1547 | WSCDS | -0.0172 |
| CF | Manhattan (scaled), Outlier count (z-score) | 0.1542 | WRCP | -0.0178 |
| BE | Manhattan (filter), Nearest neighbour (Mahalanobis) | 0.1352 | ARC | -0.0013 |
| AE | Manhattan, Nearest neighbour (Mahalanobis) | 0.1334 | ARC | -0.0198 |
| CE | Manhattan (scaled), Nearest neighbour (Mahalanobis) | 0.1330 | WSCDS | -0.0077 |
| BD | Manhattan (filter), Mahalanobis | 0.1300 | ARC | +0.0077 |
| AD | Manhattan, Mahalanobis | 0.1279 | ARC | -0.0109 |
| CD | Manhattan (scaled), Mahalanobis | 0.1264 | ASC | +0.0052 |
| BC | Manhattan (filter), Manhattan (scaled) | 0.0382 | WSCP | -0.0022 |
| AC | Manhattan, Manhattan (scaled) | 0.0362 | WSCP | -0.0129 |
| AB | Manhattan, Manhattan (filter) | 0.0155 | WSCP | -0.0099 |
| DE | Mahalanobis, Nearest neighbour (Mahalanobis) | 0.0105 | ARC | -0.0049 |

## All 51 subjects, as the paper counts them

The paper trains a detector on each subject in turn and averages the equal-error rate over the 51 subjects. Here every subject is scored by choices made on the other subjects (five folds), so no subject's labels were used for it, and the average is over the same 51 subjects.

| Detector | Published EER (sd) | Ours, same set-up | Difference |
|---|---|---|---|
| Manhattan (scaled) | 0.096 | 0.096 | +0.000 |
| Nearest neighbour (Mahalanobis) | 0.100 | 0.100 | -0.000 |
| Outlier count (z-score) | 0.102 | 0.085 | -0.017 |
| SVM (one-class) | 0.102 | 0.165 | +0.063 |
| Mahalanobis | 0.110 | 0.110 | -0.000 |
| Mahalanobis (normed) | 0.110 | 0.162 | +0.052 |
| Manhattan (filter) | 0.136 | 0.128 | -0.008 |
| Manhattan | 0.153 | 0.153 | -0.000 |
| Euclidean | 0.171 | 0.171 | -0.000 |
| Euclidean (normed) | 0.215 | 0.215 | +0.000 |
| k-means | 0.372 | 0.155 | -0.217 |

| Combination | Mean EER over the 51 subjects |
|---|---|
| The average of all eleven detectors, unselected | 0.1203 |
| Best single detector, chosen on the other subjects | 0.0847 |
| CFA's choice, made on the other subjects | 0.0925 |

CFA minus the best single detector, over the 51 subjects: -0.0078 [-0.0137, -0.0023] (+ = CFA better, 1,000 resamples of the subjects). Our own best detector is Outlier count (z-score) at 0.085, against the paper's best of 0.096.

## Notes

- The detectors are the paper's own, built to its descriptions. Three of the fourteen are left out: the two neural networks (their training details are given only in part, and they are the worst two detectors in the paper at 0.161 and 0.828) and the fuzzy-logic detector (0.221), whose fuzzy sets the paper says it extended without saying how.
- The covariance of 31 features from 200 typings is close to singular, so the Mahalanobis detectors use a pseudo-inverse. The paper does not say what it used.
- Each detector sees only the genuine user's own typing: no impostor data is used for training, which is what makes this verification rather than classification.
- The equal-error rate is the point where the share of impostors let in equals the share of genuine typings turned away. It is computed inside each subject, from that subject's 200 genuine and 250 impostor attempts, and averaged over subjects, as in the paper.
- An impostor typed the password only five times, with no practice; the paper notes that a practised impostor would be harder to catch.
- All eleven detectors read the same 31 timings of the same typing: they differ in how they measure distance, not in what they see. That is the opposite of CYB-14, where each matcher read a different biometric and fusion gained a great deal. This project is the control for that one.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# ROB-10: Activity from three body-worn inertial units and a heart-rate monitor, one model per view (4 views)

Run 2026-12-14 21:14 (30.05 min). 16,819 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Reiss A., Stricker D. (2012). Introducing a new benchmarked dataset for activity monitoring. 16th International Symposium on Wearable Computers, 108-109; benchmark tables in Reiss A. (2014), Personalized mobile physical activity monitoring for everyday life, PhD thesis, TU Kaiserslautern

## What was done, in order

1. **Split.** One random split (seed 0): 12,965 training items and 3,854 test items (119 inputs).
2. **Score.** 4 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1258; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates and the best of the rest): A = hand, B = chest, C = ankle, D = heart. The best single model (hand) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **hand** (score form): training 0.7911, test **0.7333**.
- CFA's choice (chosen on training): **WRCDS of ABCD** (hand, chest, ankle, heart): training 0.9046, test **0.9061**.
- No skill on the test part (the training class shares): 0.1458.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.1578, +0.1868]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8228 (chest), best combination 0.9167 (WSCP of ABCD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.1688** (sd 0.0031); corrected resampled t-test (Nadeau & Bengio 2003): t = 86.91, p < 0.001: **beat the best single model**.

On the test part, 59 of 66 combinations score better than the best single model, and 52 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 9 of 11 |
| Diversity strength | 11 of 11 | 10 of 11 |
| Performance | 11 of 11 | 7 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7333 (hand (ASC)) | mean 0.7366, range 0.7333 to 0.7405 |
| CFA's choice, test | 0.9061 (WRCDS of hand+chest+ankle+heart) | mean 0.9054, range 0.9004 to 0.9107 |
| CFA minus best single | +0.1728, 95% CI [+0.1578, +0.1868] | mean +0.1688, sd 0.0031, range +0.1632 to +0.1728 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 11, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 86.91, p < 0.001: beat the best single model |

Between splits the best single model's test accuracy moved over 0.0073 and the difference over 0.0096 (one split's 95% interval is 0.0290 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | hand (ASC): 0.7333 | yes | WRCDS of hand+chest+ankle+heart | 0.9061 | +0.1728 [+0.1578, +0.1868] | beat the best single model | 4 of 6 | 89% |
| 1 | hand (ASC): 0.7340 | yes | WRCDS of hand+chest+ankle+heart | 0.9053 | +0.1713 [+0.1570, +0.1858] | beat the best single model | 4 of 6 | 89% |
| 2 | hand (ASC): 0.7385 | yes | WRCDS of hand+chest+ankle+heart | 0.9030 | +0.1645 [+0.1489, +0.1793] | beat the best single model | 4 of 6 | 83% |
| 3 | hand (ASC): 0.7405 | yes | WRCDS of hand+chest+ankle+heart | 0.9107 | +0.1702 [+0.1554, +0.1842] | beat the best single model | 4 of 6 | 85% |
| 4 | hand (ASC): 0.7372 | yes | WRCDS of hand+chest+ankle+heart | 0.9063 | +0.1692 [+0.1552, +0.1832] | beat the best single model | 4 of 6 | 85% |
| 5 | hand (ASC): 0.7372 | yes | WRCDS of hand+chest+ankle+heart | 0.9004 | +0.1632 [+0.1489, +0.1780] | beat the best single model | 4 of 6 | 83% |
| 6 | hand (ASC): 0.7372 | yes | WRCDS of hand+chest+ankle+heart | 0.9045 | +0.1674 [+0.1541, +0.1827] | beat the best single model | 4 of 6 | 86% |
| 7 | hand (ASC): 0.7364 | yes | WRCDS of hand+chest+ankle+heart | 0.9027 | +0.1663 [+0.1520, +0.1803] | beat the best single model | 4 of 6 | 83% |
| 8 | hand (ASC): 0.7374 | yes | WRCDS of hand+chest+ankle+heart | 0.9089 | +0.1715 [+0.1570, +0.1860] | beat the best single model | 4 of 6 | 89% |
| 9 | hand (ASC): 0.7366 | yes | WRCDS of hand+chest+ankle+heart | 0.9061 | +0.1694 [+0.1552, +0.1845] | beat the best single model | 4 of 6 | 85% |
| 10 | hand (ASC): 0.7343 | yes | WRCDS of hand+chest+ankle+heart | 0.9058 | +0.1715 [+0.1565, +0.1860] | beat the best single model | 4 of 6 | 85% |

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
| Ours: best single, chosen on training (test part) | 0.7333 |
| Ours: CFA's choice, chosen on training (test part) | 0.9061 |
| Ours over 11 splits: best single, mean | 0.7366 |
| Ours over 11 splits: CFA's choice, mean | 0.9054 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of hand | 0.7911 | 0.7333 | [0.7195, 0.7465] | - |
| cfa | WRCDS of hand, chest, ankle, heart | 0.9046 | 0.9061 | [0.8962, 0.9152] | [+0.1578, +0.1868] beat the best single model |
| type:ASC | ASC of hand, chest, ankle, heart | 0.8926 | 0.9154 | [0.9063, 0.9235] | [+0.1674, +0.1964] beat the best single model |
| type:ARC | ARC of hand, chest, ankle, heart | 0.8971 | 0.9014 | [0.8918, 0.9107] | [+0.1526, +0.1832] beat the best single model |
| type:WSCDS | WSCDS of hand, chest, ankle, heart | 0.8846 | 0.9123 | [0.9030, 0.9203] | [+0.1637, +0.1933] beat the best single model |
| type:WRCDS | WRCDS of hand, chest, ankle, heart | 0.9046 | 0.9061 | [0.8962, 0.9152] | [+0.1578, +0.1868] beat the best single model |
| type:WSCP | WSCP of hand, chest, ankle, heart | 0.8946 | 0.9167 | [0.9076, 0.9250] | [+0.1684, +0.1982] beat the best single model |
| type:WRCP | WRCP of hand, chest, ankle | 0.8767 | 0.8975 | [0.8876, 0.9074] | [+0.1497, +0.1783] beat the best single model |
| k2 | ASC of hand, ankle | 0.8660 | 0.8674 | [0.8563, 0.8775] | [+0.1204, +0.1474] beat the best single model |
| k3 | WSCP of hand, chest, ankle | 0.8920 | 0.9110 | [0.9022, 0.9196] | [+0.1629, +0.1923] beat the best single model |
| k4 | WRCDS of hand, chest, ankle, heart | 0.9046 | 0.9061 | [0.8962, 0.9152] | [+0.1578, +0.1868] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| hand |  | 0.7911 | 0.7911 | 0.7333 | 0.7333 | yes | A | 86.3 |
| chest |  | 0.7190 | 0.7190 | 0.8228 | 0.8228 | yes | B | 79.5 |
| ankle |  | 0.7136 | 0.7136 | 0.7299 | 0.7299 | yes | C | 56.2 |
| heart |  | 0.3370 | 0.3370 | 0.5078 | 0.5078 | yes | D | 33.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | hand, chest, ankle, heart | hand (ASC): 0.7128 | WRCDS of hand+chest+ankle+heart: 0.9106 | [+0.1827, +0.2136] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | chest, heart | 0.6822 | ASC | +0.0054 |
| AD | hand, heart | 0.6711 | WRCDS | +0.0493 |
| CD | ankle, heart | 0.6368 | ASC | +0.0112 |
| BC | chest, ankle | 0.0704 | WSCP | +0.0171 |
| AC | hand, ankle | 0.0534 | ASC | +0.1341 |
| AB | hand, chest | 0.0316 | ASC | +0.0721 |

## Notes

- The benchmark's leave-one-person-out results are the mean of nine folds (eight people to train, one to test); ours are one split with people held out, and ten more such splits. Both measure accuracy on people never seen in training.
- Features follow the thesis without its 16 features that combine units and its two age-normalised heart-rate features, so that each feature belongs to one sensor (119 inputs instead of 137).
- The views: hand (39 inputs: wrist IMU), chest (39 inputs: chest IMU), ankle (39 inputs: ankle IMU), heart (2 inputs: heart-rate monitor). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

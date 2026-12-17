# SWE-03: Defect-prone classes, Lucene, one model per view (6 views)

Run 2026-12-14 18:44 (5.05 min). 691 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 552 training items and 139 test items (76 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 7 of 15; 6 candidates; kept (the candidates): A = process, B = defects, C = code, D = entropy_changes, E = churn_code, F = entropy_code. The best single model (defects) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **defects** (score form): training 0.8199, test **0.8233**.
- CFA's choice (chosen on training): **WRCDS of AB** (process, defects): training 0.8436, test **0.8510**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0377, +0.1007]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8233 (defects), best combination 0.8712 (ASC of ADF).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **+0.0245** (sd 0.0365); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.15, p = 0.279: **no gain shown**.

On the test part, 220 of 342 combinations score better than the best single model, and 250 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 31 of 57 | 43 of 57 |
| Diversity strength | 28 of 57 | 45 of 57 |
| Performance | 32 of 57 | 41 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8233 (defects (ASC)) | mean 0.7901, range 0.7082 to 0.8498 |
| CFA's choice, test | 0.8510 (WRCDS of process+defects) | mean 0.8146, range 0.7292 to 0.8858 |
| CFA minus best single | +0.0278, 95% CI [-0.0377, +0.1007] | mean +0.0245, sd 0.0365, range -0.0244 to +0.0879 |
| Verdict | no gain shown | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.15, p = 0.279: no gain shown |

Between splits the best single model's test AUC moved over 0.1416 and the difference over 0.1123 (one split's 95% interval is 0.1247 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | defects (ASC): 0.8233 | yes | WRCDS of process+defects | 0.8510 | +0.0278 [-0.0377, +0.1007] | no gain shown | 7 of 15 | 64% |
| 1 | defects (ASC): 0.8233 | yes | WRCDS of process+defects+code | 0.8755 | +0.0522 [-0.0145, +0.1257] | no gain shown | 6 of 15 | 23% |
| 2 | defects (ASC): 0.7958 | yes | WSCP of process+defects+entropy_changes+entropy_code | 0.8443 | +0.0485 [+0.0000, +0.1027] | no gain shown | 8 of 15 | 87% |
| 3 | defects (ASC): 0.7537 | yes | WRCDS of process+defects+entropy_changes | 0.7292 | -0.0244 [-0.0788, +0.0286] | no gain shown | 7 of 15 | 14% |
| 4 | defects (ASC): 0.8498 | yes | WSCP of process+entropy_changes+churn_code | 0.8675 | +0.0177 [-0.0156, +0.0496] | no gain shown | 6 of 15 | 55% |
| 5 | process (ASC): 0.7817 | yes | WSCDS of process+entropy_changes | 0.7622 | -0.0195 [-0.1257, +0.0938] | no gain shown | 12 of 15 | 2% |
| 6 | entropy_changes (ASC): 0.8230 | yes | ARC of process+defects+entropy_changes | 0.8858 | +0.0629 [+0.0029, +0.1372] | beat the best single model | 5 of 15 | 79% |
| 7 | defects (ASC): 0.7308 | yes | WRCDS of process+defects | 0.7625 | +0.0317 [-0.0249, +0.0849] | no gain shown | 7 of 15 | 70% |
| 8 | defects (ASC): 0.8318 | yes | WSCDS of process+defects+entropy_changes | 0.8242 | -0.0076 [-0.0482, +0.0348] | no gain shown | 6 of 15 | 59% |
| 9 | process (ASC): 0.7082 | yes | WRCDS of process+defects+code | 0.7961 | +0.0879 [+0.0020, +0.1860] | beat the best single model | 7 of 15 | 89% |
| 10 | defects (ASC): 0.7701 | yes | WRCDS of process+defects+code+entropy_changes+entropy_code | 0.7625 | -0.0076 [-0.0496, +0.0375] | no gain shown | 6 of 15 | 12% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of defects | 0.8199 | 0.8233 | [0.6984, 0.9266] | - |
| cfa | WRCDS of process, defects | 0.8436 | 0.8510 | [0.7427, 0.9361] | [-0.0377, +0.1007] no gain shown |
| type:ASC | ASC of process, defects, entropy_changes | 0.8354 | 0.8419 | [0.7205, 0.9340] | [-0.0560, +0.1282] no gain shown |
| type:ARC | ARC of process, defects | 0.8413 | 0.8480 | [0.7357, 0.9352] | [-0.0462, +0.1050] no gain shown |
| type:WSCDS | WSCDS of process, defects, entropy_changes | 0.8337 | 0.8364 | [0.7147, 0.9314] | [-0.0659, +0.1245] no gain shown |
| type:WRCDS | WRCDS of process, defects | 0.8436 | 0.8510 | [0.7427, 0.9361] | [-0.0377, +0.1007] no gain shown |
| type:WSCP | WSCP of process, defects, entropy_changes | 0.8353 | 0.8413 | [0.7197, 0.9332] | [-0.0564, +0.1272] no gain shown |
| type:WRCP | WRCP of process, defects | 0.8410 | 0.8462 | [0.7356, 0.9323] | [-0.0477, +0.1022] no gain shown |
| k2 | WRCDS of process, defects | 0.8436 | 0.8510 | [0.7427, 0.9361] | [-0.0377, +0.1007] no gain shown |
| k3 | WRCP of process, defects, entropy_changes | 0.8400 | 0.8474 | [0.7351, 0.9322] | [-0.0294, +0.0868] no gain shown |
| k4 | WRCDS of process, defects, code, entropy_changes | 0.8380 | 0.8407 | [0.6966, 0.9451] | [-0.0213, +0.0558] no gain shown |
| k5 | WSCP of process, defects, code, entropy_changes, churn_code | 0.8285 | 0.8254 | [0.6829, 0.9316] | [-0.0764, +0.1064] no gain shown |
| k6 | WSCP of process, defects, code, entropy_changes, churn_code, entropy_code | 0.8237 | 0.8437 | [0.7139, 0.9457] | [-0.0506, +0.1203] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| process |  | 0.7881 | 0.7881 | 0.8071 | 0.8053 | yes | A | 4.0 |
| defects |  | 0.8199 | 0.8199 | 0.8233 | 0.8233 | yes | B | 6.8 |
| code |  | 0.6951 | 0.6951 | 0.7411 | 0.7424 | yes | C | 7.6 |
| entropy_changes |  | 0.8024 | 0.8024 | 0.7924 | 0.7912 | yes | D | 3.8 |
| churn_code |  | 0.7264 | 0.7264 | 0.7799 | 0.7793 | yes | E | 3.3 |
| entropy_code |  | 0.7251 | 0.7251 | 0.8214 | 0.8205 | yes | F | 3.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | process, defects, code, entropy_changes, churn_code, entropy_code | defects (ASC): 0.4098 | WSCP of process+defects+churn_code: 0.4890 | [-0.0259, +0.2169] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | process, code | 0.0763 | ASC | +0.0067 |
| BC | defects, code | 0.0601 | WRCDS | -0.0006 |
| CE | code, churn_code | 0.0582 | WSCP | -0.0327 |
| CD | code, entropy_changes | 0.0494 | WRCDS | +0.0089 |
| AF | process, entropy_code | 0.0482 | WSCDS | +0.0406 |
| AB | process, defects | 0.0403 | WRCDS | +0.0278 |
| BF | defects, entropy_code | 0.0359 | WSCP | +0.0201 |
| EF | churn_code, entropy_code | 0.0327 | ASC | -0.0064 |
| BD | defects, entropy_changes | 0.0317 | ARC | -0.0116 |
| CF | code, entropy_code | 0.0317 | WSCP | -0.0272 |
| AD | process, entropy_changes | 0.0308 | ARC | +0.0287 |
| AE | process, churn_code | 0.0290 | WSCP | +0.0134 |
| BE | defects, churn_code | 0.0260 | WSCDS | -0.0046 |
| DE | entropy_changes, churn_code | 0.0252 | WSCP | +0.0073 |
| DF | entropy_changes, entropy_code | 0.0245 | WSCP | +0.0205 |

## Notes

- The views: process (15 inputs: change log: versions, fixes, authors, lines added and removed), defects (5 inputs: past defects by severity and priority), code (17 inputs: size, coupling, inheritance and complexity of the last version), entropy_changes (5 inputs: how scattered the changes were), churn_code (17 inputs: how much the code metrics moved over the versions), entropy_code (17 inputs: how scattered those moves were). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# BIO-21: Accuracy of CASP16 assembly models from 23 estimation groups (pearson)

Run 2026-12-16 00:42 (0.01 min). 12,021 rows. Measure: mean Pearson correlation per group (higher is better). 23 ready-made scoring systems.

Paper to compare with: Fadini A., Kryshtafovych A. and others (2025). Highlights of model quality assessment in CASP16. Proteins (doi 10.1002/prot.70035); the predictions fused here are the groups' own submissions to CASP16

## What was done, in order

1. **Split.** One random split (seed 0): 28 training and 7 test targets; none is divided.
2. **Score.** Global accuracy estimates of 23 CASP16 estimation (EMA) groups for each predicted assembly; a missing estimate (2.3% of them) is the mean of the groups that scored the structure. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the targets, then averaged.
3. **Choose (training part only).** Chance level of mean Pearson correlation per group: 0.0216; 23 of 23 models beat it. Cognitive diversity of the 253 pairs, sorted: the knee is at pair 47 of 253; 23 candidates; kept (the best performers of the candidates): A = QA027, B = QA051, C = QA148, D = QA314, E = QA345, F = QA425. The best single model (QA314) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the targets). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **QA314** (score form): training 0.7679, test **0.7260**.
- CFA's choice (chosen on training): **WSCDS of ACDEF** (QA027, QA148, QA314, QA345, QA425): training 0.8527, test **0.7637**.
- No skill on the test part (random scores): -0.0070.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0500, +0.1205]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7290 (QA027), best combination 0.7966 (WSCDS of ACD).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0737** (sd 0.0268); corrected resampled t-test (Nadeau & Bengio 2003): t = 4.70, p < 0.001: **beat the best single model**.

On the test part, 86 of 342 combinations score better than the best single model, and 117 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 27 of 57 | 0 of 57 |
| Diversity strength | 32 of 57 | 0 of 57 |
| Performance | 27 of 57 | 0 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7260 (QA314 (ASC)) | mean 0.7406, range 0.6037 to 0.7935 |
| CFA's choice, test | 0.7637 (WSCDS of QA027+QA148+QA314+QA345+QA425) | mean 0.8142, range 0.7246 to 0.8734 |
| CFA minus best single | +0.0377, 95% CI [-0.0500, +0.1205] | mean +0.0737, sd 0.0268, range +0.0374 to +0.1209 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 4, no gain shown: 7, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 4.70, p < 0.001: beat the best single model |

Between splits the best single model's test mean Pearson correlation per group moved over 0.1898 and the difference over 0.0835 (one split's 95% interval is 0.1778 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | QA314 (ASC): 0.7260 | yes | WSCDS of QA027+QA148+QA314+QA345+QA425 | 0.7637 | +0.0377 [-0.0500, +0.1205] | no gain shown | 47 of 253 | 25% |
| 1 | QA314 (ASC): 0.6037 | yes | WSCP of QA027+QA148+QA314+QA425 | 0.7246 | +0.1209 [-0.0059, +0.2598] | no gain shown | 43 of 253 | 69% |
| 2 | QA314 (ASC): 0.7560 | yes | WSCDS of QA027+QA051+QA148+QA314+QA319 | 0.8279 | +0.0719 [-0.0261, +0.1743] | no gain shown | 40 of 253 | 39% |
| 3 | QA314 (ASC): 0.7889 | yes | WSCP of QA027+QA148+QA314+QA345 | 0.8544 | +0.0655 [+0.0162, +0.1116] | beat the best single model | 31 of 253 | 43% |
| 4 | QA314 (ASC): 0.6816 | yes | WSCDS of QA027+QA051+QA148+QA314+QA319 | 0.7553 | +0.0738 [-0.0527, +0.2313] | no gain shown | 43 of 253 | 39% |
| 5 | QA314 (ASC): 0.7795 | yes | WSCDS of QA027+QA148+QA314+QA345 | 0.8445 | +0.0651 [-0.0109, +0.1597] | no gain shown | 38 of 253 | 40% |
| 6 | QA314 (ASC): 0.7935 | yes | WSCDS of QA027+QA148+QA314+QA345 | 0.8486 | +0.0551 [-0.0126, +0.1395] | no gain shown | 42 of 253 | 37% |
| 7 | QA314 (ASC): 0.7847 | yes | WSCDS of QA027+QA148+QA314+QA345 | 0.8606 | +0.0759 [+0.0406, +0.1111] | beat the best single model | 51 of 253 | 45% |
| 8 | QA314 (ASC): 0.7390 | yes | WSCDS of QA027+QA148+QA314+QA319 | 0.7764 | +0.0374 [-0.0503, +0.1376] | no gain shown | 45 of 253 | 36% |
| 9 | QA314 (ASC): 0.7172 | yes | WSCDS of QA027+QA122+QA148+QA314+QA425 | 0.8271 | +0.1099 [+0.0393, +0.2164] | beat the best single model | 49 of 253 | 50% |
| 10 | QA148 (ASC): 0.7761 | yes | WSCP of QA027+QA148+QA314+QA425 | 0.8734 | +0.0972 [+0.0177, +0.1997] | beat the best single model | 45 of 253 | 49% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: QA314 alone, mean over all 35 targets | 0.7595 |
| Reproduced here: QA148 alone, mean over all 35 targets | 0.7427 |
| Reproduced here: QA425 alone, mean over all 35 targets | 0.7199 |
| Reproduced here: QA027 alone, mean over all 35 targets | 0.7191 |
| Reproduced here: QA051 alone, mean over all 35 targets | 0.6999 |
| Reproduced here: best single group, chosen on other targets (five folds), mean over all targets | 0.7334 |
| Reproduced here: CFA's choice, chosen on other targets (five folds), mean over all targets | 0.8318 |
| Ours: best single, chosen on training (test part) | 0.7260 |
| Ours: CFA's choice, chosen on training (test part) | 0.7637 |
| Ours over 11 splits: best single, mean | 0.7406 |
| Ours over 11 splits: CFA's choice, mean | 0.8142 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of QA314 | 0.7679 | 0.7260 | [0.6505, 0.7971] | - |
| cfa | WSCDS of QA027, QA148, QA314, QA345, QA425 | 0.8527 | 0.7637 | [0.6430, 0.8715] | [-0.0500, +0.1205] no gain shown |
| type:ASC | ASC of QA027, QA148, QA314, QA425 | 0.8510 | 0.7686 | [0.6521, 0.8763] | [-0.0419, +0.1251] no gain shown |
| type:ARC | ARC of QA027, QA148, QA314, QA425 | 0.6793 | 0.6117 | [0.4970, 0.7139] | [-0.2118, -0.0104] worse than the best single model |
| type:WSCDS | WSCDS of QA027, QA148, QA314, QA345, QA425 | 0.8527 | 0.7637 | [0.6430, 0.8715] | [-0.0500, +0.1205] no gain shown |
| type:WRCDS | WRCDS of QA027, QA148, QA314, QA425 | 0.6768 | 0.6097 | [0.4924, 0.7113] | [-0.2153, -0.0119] worse than the best single model |
| type:WSCP | WSCP of QA027, QA148, QA314, QA425 | 0.8513 | 0.7688 | [0.6531, 0.8756] | [-0.0401, +0.1244] no gain shown |
| type:WRCP | WRCP of QA027, QA148, QA314, QA425 | 0.6797 | 0.6119 | [0.4964, 0.7146] | [-0.2123, -0.0090] worse than the best single model |
| k2 | WSCDS of QA148, QA425 | 0.8228 | 0.7059 | [0.5525, 0.8543] | [-0.1395, +0.0970] no gain shown |
| k3 | WSCP of QA027, QA148, QA314 | 0.8390 | 0.7958 | [0.7144, 0.8719] | [+0.0182, +0.1231] beat the best single model |
| k4 | WSCP of QA027, QA148, QA314, QA425 | 0.8513 | 0.7688 | [0.6531, 0.8756] | [-0.0401, +0.1244] no gain shown |
| k5 | WSCDS of QA027, QA148, QA314, QA345, QA425 | 0.8527 | 0.7637 | [0.6430, 0.8715] | [-0.0500, +0.1205] no gain shown |
| k6 | WSCDS of QA027, QA051, QA148, QA314, QA345, QA425 | 0.8454 | 0.7473 | [0.6174, 0.8628] | [-0.0738, +0.1117] no gain shown |

## Every model

The mean Pearson correlation per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| QA027 |  | 0.7167 | 0.5274 | 0.7290 | 0.5133 | yes | A | 0.0 |
| QA051 |  | 0.7259 | 0.5135 | 0.5962 | 0.4549 | yes | B | 0.0 |
| QA074 |  | 0.6462 | 0.4452 | 0.6158 | 0.4592 | yes |  | 0.0 |
| QA110 |  | 0.6359 | 0.5015 | 0.5658 | 0.4617 | yes |  | 0.0 |
| QA114 |  | 0.4139 | 0.3190 | 0.3795 | 0.3495 | yes |  | 0.0 |
| QA122 |  | 0.6854 | 0.5183 | 0.6237 | 0.3627 | yes |  | 0.0 |
| QA148 |  | 0.7603 | 0.5110 | 0.6721 | 0.4427 | yes | C | 0.0 |
| QA171 |  | 0.5409 | 0.4587 | 0.3270 | 0.3766 | yes |  | 0.0 |
| QA188 |  | 0.5419 | 0.3861 | 0.5606 | 0.3700 | yes |  | 0.0 |
| QA212 |  | 0.4332 | 0.3637 | 0.2709 | 0.2365 | yes |  | 0.0 |
| QA264 |  | 0.6076 | 0.4822 | 0.5463 | 0.4519 | yes |  | 0.0 |
| QA273 |  | 0.6805 | 0.5150 | 0.6185 | 0.3592 | yes |  | 0.0 |
| QA312 |  | 0.6568 | 0.4895 | 0.6650 | 0.5004 | yes |  | 0.0 |
| QA314 |  | 0.7679 | 0.5557 | 0.7260 | 0.5359 | yes | D | 0.0 |
| QA319 |  | 0.6972 | 0.5086 | 0.5428 | 0.4201 | yes |  | 0.0 |
| QA331 |  | 0.5417 | 0.4257 | 0.4630 | 0.4223 | yes |  | 0.0 |
| QA345 |  | 0.7131 | 0.5141 | 0.5939 | 0.4593 | yes | E | 0.0 |
| QA393 |  | 0.6094 | 0.4893 | 0.5662 | 0.4622 | yes |  | 0.0 |
| QA425 |  | 0.7446 | 0.5167 | 0.6209 | 0.4690 | yes | F | 0.0 |
| QA441 |  | 0.6179 | 0.4906 | 0.5714 | 0.4583 | yes |  | 0.0 |
| QA443 |  | 0.5726 | 0.3919 | 0.5427 | 0.4028 | yes |  | 0.0 |
| QA476 |  | 0.2837 | 0.3251 | 0.2297 | 0.3004 | yes |  | 0.0 |
| QA496 |  | 0.4324 | 0.3687 | 0.2736 | 0.2358 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | QA314, QA345 | 0.2124 | WSCDS | +0.0013 |
| AD | QA027, QA314 | 0.2047 | WSCDS | +0.0618 |
| DF | QA314, QA425 | 0.1913 | WSCDS | -0.0018 |
| BD | QA051, QA314 | 0.1910 | WSCDS | -0.0090 |
| AC | QA027, QA148 | 0.1900 | WSCP | +0.0528 |
| AB | QA027, QA051 | 0.1749 | WSCP | -0.0130 |
| CF | QA148, QA425 | 0.1731 | WSCDS | +0.0338 |
| CD | QA148, QA314 | 0.1727 | WSCP | +0.0278 |
| AF | QA027, QA425 | 0.1715 | WSCP | -0.0247 |
| CE | QA148, QA345 | 0.1642 | WSCDS | +0.0279 |
| AE | QA027, QA345 | 0.1586 | WSCP | -0.0053 |
| BC | QA051, QA148 | 0.1585 | WSCDS | +0.0287 |
| EF | QA345, QA425 | 0.1217 | WSCDS | +0.0091 |
| BF | QA051, QA425 | 0.0988 | WSCDS | +0.0110 |
| BE | QA051, QA345 | 0.0622 | WSCP | +0.0039 |

## Notes

- CASP15 narrowed the accuracy-estimation category to quaternary structure and CASP16 kept it there, so the targets are complexes and oligomers; BIO-17 ran the same design on CASP14's single chains, where the observed accuracy was GDT_TS. Here it is lDDT, the unit CASP16's estimates are given in.
- A group's global score is the first number of its QMODE 1 record, else of its QMODE 2 record. CASP16's new QMODE 3 (pick the best five of thousands of MassiveFold structures) names PDB files rather than CASP structures, so those submissions are skipped.
- Five folds of the targets, choices: WSCDS of QA027+QA148+QA314+QA425; WSCDS of QA027+QA051+QA148+QA273+QA314; WSCP of QA027+QA148+QA314+QA345; WSCDS of QA027+QA148+QA314+QA425; WSCDS of QA027+QA148+QA314+QA345.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# BIO-21: Accuracy of CASP16 assembly models from 23 estimation groups (top1)

Run 2026-12-16 00:42 (0.01 min). 12,021 rows. Measure: mean target of the item scored highest in each group (higher is better). 23 ready-made scoring systems.

Paper to compare with: Fadini A., Kryshtafovych A. and others (2025). Highlights of model quality assessment in CASP16. Proteins (doi 10.1002/prot.70035); the predictions fused here are the groups' own submissions to CASP16

## What was done, in order

1. **Split.** One random split (seed 0): 28 training and 7 test targets; none is divided.
2. **Score.** Global accuracy estimates of 23 CASP16 estimation (EMA) groups for each predicted assembly; a missing estimate (2.3% of them) is the mean of the groups that scored the structure. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the targets, then averaged.
3. **Choose (training part only).** Chance level of mean target of the item scored highest in each group: 0.7845; 18 of 23 models beat it. Cognitive diversity of the 153 pairs, sorted: the knee is at pair 26 of 153; 18 candidates; kept (the best performers of the candidates): A = QA027, B = QA110, C = QA314, D = QA319, E = QA441, F = QA476. The best single model (QA110) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the targets). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **QA110** (score form): training 0.8366, test **0.7861**.
- CFA's choice (chosen on training): **WSCP of BE** (QA110, QA441): training 0.8411, test **0.7887**.
- No skill on the test part (random scores): 0.7564.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0001, +0.0053]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8021 (QA476), best combination 0.8051 (ARC of BDEF).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.0035** (sd 0.0098); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.61, p = 0.554: **no gain shown**.

On the test part, 333 of 342 combinations score better than the best single model, and 85 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 54 of 57 | 57 of 57 |
| Diversity strength | 54 of 57 | 57 of 57 |
| Performance | 54 of 57 | 57 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7861 (QA110 (ASC)) | mean 0.8210, range 0.7831 to 0.8640 |
| CFA's choice, test | 0.7887 (WSCP of QA110+QA441) | mean 0.8175, range 0.7814 to 0.8581 |
| CFA minus best single | +0.0026, 95% CI [+0.0001, +0.0053] | mean -0.0035, sd 0.0098, range -0.0154 to +0.0194 |
| Verdict | beat the best single model | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.61, p = 0.554: no gain shown |

Between splits the best single model's test mean target of the item scored highest in each group moved over 0.0809 and the difference over 0.0349 (one split's 95% interval is 0.0295 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | QA110 (ASC): 0.7861 | yes | WSCP of QA110+QA441 | 0.7887 | +0.0026 [+0.0001, +0.0053] | beat the best single model | 26 of 153 | 97% |
| 1 | QA110 (ASC): 0.8086 | yes | WRCP of QA027+QA110 | 0.8064 | -0.0021 [-0.0210, +0.0139] | no gain shown | 26 of 190 | 29% |
| 2 | QA110 (ASC): 0.8586 | yes | ARC of QA110+QA476 | 0.8581 | -0.0004 [-0.0016, +0.0004] | no gain shown | 24 of 136 | 32% |
| 3 | QA319 (ASC): 0.7831 | yes | WSCDS of QA027+QA319 | 0.8026 | +0.0194 [-0.0063, +0.0533] | no gain shown | 19 of 120 | 95% |
| 4 | QA110 (ASC): 0.7879 | yes | WSCDS of QA110+QA171+QA314 | 0.7814 | -0.0064 [-0.0217, +0.0023] | no gain shown | 28 of 171 | 21% |
| 5 | QA110 (ASC): 0.8309 | yes | WSCDS of QA027+QA110+QA314+QA319+QA441 | 0.8169 | -0.0140 [-0.0336, +0.0010] | no gain shown | 28 of 190 | 0% |
| 6 | QA110 (ASC): 0.8640 | yes | ASC of QA110+QA171 | 0.8486 | -0.0154 [-0.0507, +0.0061] | no gain shown | 20 of 105 | 25% |
| 7 | QA110 (ASC): 0.8094 | yes | WSCDS of QA027+QA110+QA319+QA441 | 0.8083 | -0.0011 [-0.0076, +0.0029] | no gain shown | 25 of 136 | 59% |
| 8 | QA110 (ASC): 0.8304 | yes | WSCDS of QA110+QA319+QA441 | 0.8230 | -0.0074 [-0.0219, +0.0031] | no gain shown | 28 of 171 | 6% |
| 9 | QA110 (ASC): 0.8090 | yes | WSCDS of QA027+QA110+QA314+QA319+QA441 | 0.8086 | -0.0004 [-0.0113, +0.0093] | no gain shown | 22 of 153 | 40% |
| 10 | QA110 (ASC): 0.8633 | yes | WSCDS of QA027+QA319 | 0.8503 | -0.0130 [-0.0429, +0.0083] | no gain shown | 18 of 120 | 12% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: QA110 alone, mean over all 35 targets | 0.8265 |
| Reproduced here: QA027 alone, mean over all 35 targets | 0.8219 |
| Reproduced here: QA319 alone, mean over all 35 targets | 0.8213 |
| Reproduced here: QA476 alone, mean over all 35 targets | 0.8204 |
| Reproduced here: QA441 alone, mean over all 35 targets | 0.8199 |
| Reproduced here: best single group, chosen on other targets (five folds), mean over all targets | 0.8212 |
| Reproduced here: CFA's choice, chosen on other targets (five folds), mean over all targets | 0.8209 |
| Reproduced here: the best structure of each target (no estimate can do better), mean lDDT | 0.8589 |
| Reproduced here: loss of CFA's choice (best structure minus the one it ranks first), chosen on other targets | 0.0379 |
| Reproduced here: loss of the best single group, chosen on other targets | 0.0377 |
| Ours: best single, chosen on training (test part) | 0.7861 |
| Ours: CFA's choice, chosen on training (test part) | 0.7887 |
| Ours over 11 splits: best single, mean | 0.8210 |
| Ours over 11 splits: CFA's choice, mean | 0.8175 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of QA110 | 0.8366 | 0.7861 | [0.7617, 0.8097] | - |
| cfa | WSCP of QA110, QA441 | 0.8411 | 0.7887 | [0.7631, 0.8141] | [+0.0001, +0.0053] beat the best single model |
| type:ASC | ASC of QA110, QA441 | 0.8407 | 0.7887 | [0.7631, 0.8141] | [+0.0001, +0.0053] beat the best single model |
| type:ARC | ARC of QA027, QA110, QA441 | 0.8403 | 0.7897 | [0.7666, 0.8141] | [-0.0107, +0.0179] no gain shown |
| type:WSCDS | WSCDS of QA027, QA110, QA319 | 0.8404 | 0.7796 | [0.7587, 0.8029] | [-0.0204, +0.0006] no gain shown |
| type:WRCDS | WRCDS of QA027, QA110, QA441 | 0.8404 | 0.7897 | [0.7666, 0.8141] | [-0.0107, +0.0179] no gain shown |
| type:WSCP | WSCP of QA110, QA441 | 0.8411 | 0.7887 | [0.7631, 0.8141] | [+0.0001, +0.0053] beat the best single model |
| type:WRCP | WRCP of QA027, QA110, QA441 | 0.8403 | 0.7897 | [0.7666, 0.8141] | [-0.0107, +0.0179] no gain shown |
| k2 | WSCP of QA110, QA441 | 0.8411 | 0.7887 | [0.7631, 0.8141] | [+0.0001, +0.0053] beat the best single model |
| k3 | WSCP of QA027, QA110, QA319 | 0.8408 | 0.7807 | [0.7587, 0.8061] | [-0.0204, +0.0040] no gain shown |
| k4 | WRCDS of QA027, QA110, QA314, QA441 | 0.8399 | 0.7953 | [0.7734, 0.8140] | [-0.0040, +0.0229] no gain shown |
| k5 | ASC of QA027, QA110, QA314, QA319, QA441 | 0.8389 | 0.7976 | [0.7699, 0.8234] | [+0.0027, +0.0217] beat the best single model |
| k6 | ASC of QA027, QA110, QA314, QA319, QA441, QA476 | 0.8330 | 0.7979 | [0.7701, 0.8234] | [+0.0027, +0.0220] beat the best single model |

## Every model

The mean target of the item scored highest in each group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| QA027 |  | 0.8293 | 0.8293 | 0.7921 | 0.7921 | yes | A | 0.0 |
| QA051 |  | 0.8013 | 0.8013 | 0.7889 | 0.7889 | yes |  | 0.0 |
| QA074 |  | 0.8206 | 0.8206 | 0.7800 | 0.7800 | yes |  | 0.0 |
| QA110 |  | 0.8366 | 0.8366 | 0.7861 | 0.7861 | yes | B | 0.0 |
| QA114 |  | 0.7772 | 0.7772 | 0.6596 | 0.6596 | no |  | 0.0 |
| QA122 |  | 0.8011 | 0.8011 | 0.6990 | 0.6990 | yes |  | 0.0 |
| QA148 |  | 0.8169 | 0.8169 | 0.7696 | 0.7696 | yes |  | 0.0 |
| QA171 |  | 0.8164 | 0.8164 | 0.7966 | 0.7966 | yes |  | 0.0 |
| QA188 |  | 0.7960 | 0.7960 | 0.7601 | 0.7601 | yes |  | 0.0 |
| QA212 |  | 0.7758 | 0.7758 | 0.6154 | 0.6154 | no |  | 0.0 |
| QA264 |  | 0.8202 | 0.8202 | 0.7993 | 0.7993 | yes |  | 0.0 |
| QA273 |  | 0.7999 | 0.7999 | 0.6990 | 0.6990 | yes |  | 0.0 |
| QA312 |  | 0.8202 | 0.8202 | 0.7934 | 0.7934 | yes |  | 0.0 |
| QA314 |  | 0.8255 | 0.8255 | 0.7953 | 0.7953 | yes | C | 0.0 |
| QA319 |  | 0.8292 | 0.8292 | 0.7897 | 0.7897 | yes | D | 0.0 |
| QA331 |  | 0.7820 | 0.7820 | 0.7794 | 0.7794 | no |  | 0.0 |
| QA345 |  | 0.8009 | 0.8009 | 0.7939 | 0.7939 | yes |  | 0.0 |
| QA393 |  | 0.8221 | 0.8221 | 0.8020 | 0.8020 | yes |  | 0.0 |
| QA425 |  | 0.7973 | 0.7973 | 0.7871 | 0.7871 | yes |  | 0.0 |
| QA441 |  | 0.8256 | 0.8256 | 0.7971 | 0.7971 | yes | E | 0.0 |
| QA443 |  | 0.7784 | 0.7784 | 0.6897 | 0.6897 | no |  | 0.0 |
| QA476 |  | 0.8250 | 0.8250 | 0.8021 | 0.8021 | yes | F | 0.0 |
| QA496 |  | 0.7756 | 0.7756 | 0.6863 | 0.6863 | no |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | QA314, QA476 | 0.4720 | ASC | -0.0014 |
| DF | QA319, QA476 | 0.4664 | ASC | +0.0004 |
| AF | QA027, QA476 | 0.3582 | WSCDS | +0.0010 |
| BF | QA110, QA476 | 0.3444 | ARC | -0.0061 |
| EF | QA441, QA476 | 0.3372 | ASC | -0.0027 |
| CE | QA314, QA441 | 0.2671 | WRCDS | -0.0027 |
| BC | QA110, QA314 | 0.2629 | ASC | -0.0060 |
| DE | QA319, QA441 | 0.2562 | ASC | -0.0039 |
| BD | QA110, QA319 | 0.2279 | WSCP | -0.0100 |
| AC | QA027, QA314 | 0.2047 | ASC | -0.0020 |
| AB | QA027, QA110 | 0.1916 | WRCDS | +0.0037 |
| AE | QA027, QA441 | 0.1878 | WSCDS | -0.0051 |
| AD | QA027, QA319 | 0.1791 | WSCDS | -0.0001 |
| CD | QA314, QA319 | 0.1777 | ARC | +0.0014 |
| BE | QA110, QA441 | 0.1354 | WSCP | -0.0084 |

## Notes

- CASP15 narrowed the accuracy-estimation category to quaternary structure and CASP16 kept it there, so the targets are complexes and oligomers; BIO-17 ran the same design on CASP14's single chains, where the observed accuracy was GDT_TS. Here it is lDDT, the unit CASP16's estimates are given in.
- A group's global score is the first number of its QMODE 1 record, else of its QMODE 2 record. CASP16's new QMODE 3 (pick the best five of thousands of MassiveFold structures) names PDB files rather than CASP structures, so those submissions are skipped.
- Five folds of the targets, choices: WSCDS of QA027+QA110+QA319+QA441; ASC of QA027+QA110+QA319+QA393+QA441; WRCDS of QA027+QA110; ASC of QA110+QA476; WSCDS of QA110+QA171+QA314.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

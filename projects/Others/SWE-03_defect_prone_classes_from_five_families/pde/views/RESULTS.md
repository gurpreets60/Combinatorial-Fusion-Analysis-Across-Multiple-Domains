# SWE-03: Defect-prone classes, Eclipse PDE UI, one model per view (6 views)

Run 2026-12-14 18:34 (3.95 min). 1,497 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 1,197 training items and 300 test items (76 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 2 of 15; 3 candidates; kept (the candidates and the best of the rest): A = process, B = defects, C = code, D = entropy_changes, E = churn_code, F = entropy_code. The best single model (code) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **code** (score form): training 0.7923, test **0.6802**.
- CFA's choice (chosen on training): **ARC of ABC** (process, defects, code): training 0.8279, test **0.7217**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0263, +0.0991]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7103 (entropy_changes), best combination 0.7433 (ARC of ACDE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0521** (sd 0.0240); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.71, p = 0.004: **beat the best single model**.

On the test part, 323 of 342 combinations score better than the best single model, and 256 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 54 of 57 | 54 of 57 |
| Diversity strength | 53 of 57 | 54 of 57 |
| Performance | 54 of 57 | 54 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6802 (code (ASC)) | mean 0.7127, range 0.6259 to 0.7596 |
| CFA's choice, test | 0.7217 (ARC of process+defects+code) | mean 0.7648, range 0.7163 to 0.8109 |
| CFA minus best single | +0.0414, 95% CI [-0.0263, +0.0991] | mean +0.0521, sd 0.0240, range +0.0248 to +0.0917 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 4, no gain shown: 7, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.71, p = 0.004: beat the best single model |

Between splits the best single model's test AUC moved over 0.1337 and the difference over 0.0669 (one split's 95% interval is 0.1202 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | code (ASC): 0.6802 | yes | ARC of process+defects+code | 0.7217 | +0.0414 [-0.0263, +0.0991] | no gain shown | 2 of 15 | 94% |
| 1 | code (ASC): 0.7278 | yes | WSCDS of process+defects+code+entropy_changes+entropy_code | 0.7735 | +0.0458 [-0.0068, +0.1048] | no gain shown | 6 of 15 | 94% |
| 2 | code (ASC): 0.7183 | yes | WSCDS of defects+code+entropy_changes | 0.7650 | +0.0467 [+0.0121, +0.0835] | beat the best single model | 4 of 15 | 100% |
| 3 | defects (ASC): 0.7596 | yes | WSCP of process+defects+code+entropy_changes | 0.8109 | +0.0513 [-0.0134, +0.1180] | no gain shown | 2 of 15 | 87% |
| 4 | defects (ASC): 0.7111 | yes | WSCDS of process+defects+code+entropy_code | 0.7361 | +0.0250 [-0.0442, +0.0992] | no gain shown | 9 of 15 | 74% |
| 5 | code (ASC): 0.7494 | yes | WSCP of process+defects+code+entropy_code | 0.7743 | +0.0248 [-0.0267, +0.0794] | no gain shown | 12 of 15 | 80% |
| 6 | code (ASC): 0.6993 | yes | ARC of process+defects+code+entropy_code | 0.7451 | +0.0458 [-0.0320, +0.1190] | no gain shown | 6 of 15 | 75% |
| 7 | entropy_changes (ASC): 0.6996 | yes | ARC of code+entropy_changes | 0.7913 | +0.0917 [+0.0403, +0.1461] | beat the best single model | 9 of 15 | 85% |
| 8 | code (ASC): 0.7362 | yes | WSCDS of process+defects+code+entropy_changes | 0.7686 | +0.0324 [-0.0346, +0.0915] | no gain shown | 3 of 15 | 87% |
| 9 | entropy_changes (ASC): 0.6259 | yes | ARC of process+defects+code | 0.7163 | +0.0904 [+0.0269, +0.1549] | beat the best single model | 9 of 15 | 95% |
| 10 | process (ASC): 0.7327 | yes | WRCDS of process+defects+code+entropy_code | 0.8100 | +0.0773 [+0.0186, +0.1405] | beat the best single model | 13 of 15 | 98% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of code | 0.7923 | 0.6802 | [0.5960, 0.7664] | - |
| cfa | ARC of process, defects, code | 0.8279 | 0.7217 | [0.6316, 0.8017] | [-0.0263, +0.0991] no gain shown |
| type:ASC | ASC of process, defects, code, entropy_code | 0.8134 | 0.7071 | [0.6146, 0.7909] | [-0.0438, +0.0985] no gain shown |
| type:ARC | ARC of process, defects, code | 0.8279 | 0.7217 | [0.6316, 0.8017] | [-0.0263, +0.0991] no gain shown |
| type:WSCDS | WSCDS of process, defects, code, entropy_code | 0.8138 | 0.7087 | [0.6164, 0.7934] | [-0.0407, +0.0997] no gain shown |
| type:WRCDS | WRCDS of process, defects, code | 0.8250 | 0.7204 | [0.6285, 0.8017] | [-0.0317, +0.1022] no gain shown |
| type:WSCP | WSCP of process, defects, code, entropy_code | 0.8135 | 0.7073 | [0.6135, 0.7913] | [-0.0427, +0.0986] no gain shown |
| type:WRCP | WRCP of process, defects, code | 0.8271 | 0.7212 | [0.6313, 0.8028] | [-0.0273, +0.0998] no gain shown |
| k2 | ARC of process, code | 0.8185 | 0.7107 | [0.6267, 0.7869] | [-0.0149, +0.0745] no gain shown |
| k3 | ARC of process, defects, code | 0.8279 | 0.7217 | [0.6316, 0.8017] | [-0.0263, +0.0991] no gain shown |
| k4 | ARC of process, defects, code, entropy_code | 0.8234 | 0.7129 | [0.6256, 0.7927] | [-0.0389, +0.1021] no gain shown |
| k5 | ARC of process, defects, code, entropy_changes, entropy_code | 0.8159 | 0.7201 | [0.6285, 0.8010] | [-0.0323, +0.1124] no gain shown |
| k6 | ARC of process, defects, code, entropy_changes, churn_code, entropy_code | 0.8095 | 0.7223 | [0.6341, 0.8027] | [-0.0315, +0.1154] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| process |  | 0.7545 | 0.7545 | 0.6705 | 0.6709 | yes | A | 2.5 |
| defects |  | 0.7493 | 0.7493 | 0.6692 | 0.6696 | yes | B | 2.1 |
| code |  | 0.7923 | 0.7923 | 0.6802 | 0.6801 | yes | C | 3.2 |
| entropy_changes |  | 0.7438 | 0.7438 | 0.7093 | 0.7103 | yes | D | 3.0 |
| churn_code |  | 0.6997 | 0.6997 | 0.6770 | 0.6773 | yes | E | 3.3 |
| entropy_code |  | 0.7344 | 0.7344 | 0.6469 | 0.6465 | yes | F | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | process, defects, code, entropy_changes, churn_code, entropy_code | code (ASC): 0.2415 | ARC of process+defects+code: 0.3056 | [-0.0077, +0.1460] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | code, churn_code | 0.0975 | WRCDS | +0.0323 |
| AE | process, churn_code | 0.0856 | WRCDS | +0.0336 |
| CF | code, entropy_code | 0.0849 | ARC | +0.0034 |
| BE | defects, churn_code | 0.0784 | WRCDS | +0.0112 |
| BC | defects, code | 0.0776 | ARC | +0.0271 |
| AF | process, entropy_code | 0.0739 | WSCP | -0.0084 |
| DE | entropy_changes, churn_code | 0.0642 | WRCDS | +0.0084 |
| CD | code, entropy_changes | 0.0615 | ARC | +0.0197 |
| EF | churn_code, entropy_code | 0.0591 | WRCDS | -0.0090 |
| AB | process, defects | 0.0576 | WSCDS | -0.0075 |
| BF | defects, entropy_code | 0.0560 | ARC | +0.0038 |
| AD | process, entropy_changes | 0.0439 | WSCP | -0.0194 |
| DF | entropy_changes, entropy_code | 0.0393 | WSCP | -0.0234 |
| BD | defects, entropy_changes | 0.0256 | WRCP | -0.0128 |
| AC | process, code | 0.0223 | ARC | +0.0305 |

## Notes

- The views: process (15 inputs: change log: versions, fixes, authors, lines added and removed), defects (5 inputs: past defects by severity and priority), code (17 inputs: size, coupling, inheritance and complexity of the last version), entropy_changes (5 inputs: how scattered the changes were), churn_code (17 inputs: how much the code metrics moved over the versions), entropy_code (17 inputs: how scattered those moves were). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

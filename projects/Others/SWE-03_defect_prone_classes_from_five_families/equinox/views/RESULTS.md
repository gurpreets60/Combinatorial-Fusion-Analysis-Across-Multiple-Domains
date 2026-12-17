# SWE-03: Defect-prone classes, Equinox, one model per view (6 views)

Run 2026-12-14 18:38 (3.63 min). 324 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 259 training items and 65 test items (76 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 4 of 15; 5 candidates; kept (the candidates and the best of the rest): A = process, B = defects, C = code, D = entropy_changes, E = churn_code, F = entropy_code. The best single model (process) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **process** (score form): training 0.8384, test **0.7663**.
- CFA's choice (chosen on training): **ASC of ACD** (process, code, entropy_changes): training 0.8651, test **0.7337**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1256, +0.0511]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7697 (process), best combination 0.7890 (ASC of AF).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.0402** (sd 0.0364); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.89, p = 0.088: **no gain shown**.

On the test part, 102 of 342 combinations score better than the best single model, and 205 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 57 | 25 of 57 |
| Diversity strength | 7 of 57 | 24 of 57 |
| Performance | 12 of 57 | 23 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7663 (process (ASC)) | mean 0.7784, range 0.7002 to 0.8338 |
| CFA's choice, test | 0.7337 (ASC of process+code+entropy_changes) | mean 0.8186, range 0.7337 to 0.8974 |
| CFA minus best single | -0.0325, 95% CI [-0.1256, +0.0511] | mean +0.0402, sd 0.0364, range -0.0325 to +0.0897 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.89, p = 0.088: no gain shown |

Between splits the best single model's test AUC moved over 0.1336 and the difference over 0.1223 (one split's 95% interval is 0.1481 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | process (ASC): 0.7663 | yes | ASC of process+code+entropy_changes | 0.7337 | -0.0325 [-0.1256, +0.0511] | no gain shown | 4 of 15 | 30% |
| 1 | process (ASC): 0.7002 | yes | WSCP of process+code+entropy_code | 0.7899 | +0.0897 [+0.0230, +0.1600] | beat the best single model | 9 of 15 | 100% |
| 2 | process (ASC): 0.7564 | yes | ASC of process+code+entropy_code | 0.8343 | +0.0779 [-0.0011, +0.1671] | no gain shown | 8 of 15 | 84% |
| 3 | process (ASC): 0.8215 | yes | WSCP of process+code+entropy_changes+entropy_code | 0.8580 | +0.0365 [-0.0465, +0.1367] | no gain shown | 4 of 15 | 90% |
| 4 | process (ASC): 0.7998 | yes | ARC of process+code+entropy_changes | 0.8274 | +0.0276 [-0.0313, +0.0910] | no gain shown | 2 of 15 | 77% |
| 5 | process (ASC): 0.7821 | yes | WSCP of process+code+entropy_changes | 0.7899 | +0.0079 [-0.0739, +0.0870] | no gain shown | 6 of 15 | 33% |
| 6 | process (ASC): 0.7697 | yes | WRCDS of process+code+entropy_changes | 0.8432 | +0.0735 [+0.0028, +0.1575] | beat the best single model | 7 of 15 | 97% |
| 7 | process (ASC): 0.8338 | yes | WSCP of process+defects+code | 0.8974 | +0.0636 [+0.0085, +0.1373] | beat the best single model | 4 of 15 | 98% |
| 8 | process (ASC): 0.7446 | yes | WRCDS of process+code | 0.7515 | +0.0069 [-0.0600, +0.0770] | no gain shown | 2 of 15 | 98% |
| 9 | entropy_changes (ASC): 0.8323 | yes | ASC of process+defects+code+entropy_changes | 0.8757 | +0.0434 [-0.0010, +0.1036] | no gain shown | 7 of 15 | 89% |
| 10 | process (ASC): 0.7559 | yes | WSCDS of process+code+entropy_changes | 0.8037 | +0.0478 [-0.0249, +0.1312] | no gain shown | 2 of 15 | 71% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of process | 0.8384 | 0.7663 | [0.6255, 0.8913] | - |
| cfa | ASC of process, code, entropy_changes | 0.8651 | 0.7337 | [0.5967, 0.8440] | [-0.1256, +0.0511] no gain shown |
| type:ASC | ASC of process, code, entropy_changes | 0.8651 | 0.7337 | [0.5967, 0.8440] | [-0.1256, +0.0511] no gain shown |
| type:ARC | ARC of process, code, entropy_changes | 0.8619 | 0.7544 | [0.6272, 0.8712] | [-0.0787, +0.0540] no gain shown |
| type:WSCDS | WSCDS of process, code, entropy_changes, entropy_code | 0.8638 | 0.7446 | [0.6108, 0.8556] | [-0.1272, +0.0797] no gain shown |
| type:WRCDS | WRCDS of process, code, entropy_changes | 0.8599 | 0.7653 | [0.6360, 0.8816] | [-0.0621, +0.0551] no gain shown |
| type:WSCP | WSCP of process, code, entropy_changes | 0.8650 | 0.7347 | [0.5967, 0.8450] | [-0.1255, +0.0517] no gain shown |
| type:WRCP | WRCP of process, code, entropy_changes | 0.8617 | 0.7535 | [0.6267, 0.8693] | [-0.0796, +0.0530] no gain shown |
| k2 | WRCDS of process, code | 0.8597 | 0.7653 | [0.6296, 0.8736] | [-0.0518, +0.0497] no gain shown |
| k3 | ASC of process, code, entropy_changes | 0.8651 | 0.7337 | [0.5967, 0.8440] | [-0.1256, +0.0511] no gain shown |
| k4 | WSCP of process, code, entropy_changes, entropy_code | 0.8640 | 0.7584 | [0.6257, 0.8717] | [-0.1043, +0.0900] no gain shown |
| k5 | WSCP of process, defects, code, entropy_changes, entropy_code | 0.8622 | 0.7653 | [0.6374, 0.8734] | [-0.0932, +0.0870] no gain shown |
| k6 | WSCDS of process, defects, code, entropy_changes, churn_code, entropy_code | 0.8580 | 0.7653 | [0.6364, 0.8765] | [-0.0985, +0.0930] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| process |  | 0.8384 | 0.8384 | 0.7663 | 0.7697 | yes | A | 2.4 |
| defects |  | 0.7855 | 0.7855 | 0.7431 | 0.7387 | yes | B | 2.5 |
| code |  | 0.8146 | 0.8146 | 0.7022 | 0.7022 | yes | C | 2.5 |
| entropy_changes |  | 0.8341 | 0.8341 | 0.7278 | 0.7273 | yes | D | 1.2 |
| churn_code |  | 0.8021 | 0.8021 | 0.7175 | 0.7204 | yes | E | 1.3 |
| entropy_code |  | 0.8141 | 0.8141 | 0.7288 | 0.7313 | yes | F | 1.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | process, defects, code, entropy_changes, churn_code, entropy_code | process (ASC): 0.7726 | WSCDS of process+entropy_changes+entropy_code: 0.7422 | [-0.1128, +0.0370] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | defects, code | 0.1756 | ASC | -0.0015 |
| CE | code, churn_code | 0.1713 | WRCDS | +0.0163 |
| CD | code, entropy_changes | 0.1421 | WRCDS | +0.0345 |
| AE | process, churn_code | 0.1235 | WRCDS | -0.0030 |
| AC | process, code | 0.1179 | WRCDS | -0.0010 |
| CF | code, entropy_code | 0.1113 | ASC | -0.0059 |
| EF | churn_code, entropy_code | 0.0980 | WSCP | +0.0197 |
| BE | defects, churn_code | 0.0934 | ARC | +0.0069 |
| AB | process, defects | 0.0829 | WSCP | -0.0039 |
| BF | defects, entropy_code | 0.0808 | WSCDS | +0.0242 |
| DE | entropy_changes, churn_code | 0.0788 | WRCDS | +0.0059 |
| BD | defects, entropy_changes | 0.0736 | WSCP | -0.0094 |
| AD | process, entropy_changes | 0.0630 | ASC | -0.0178 |
| DF | entropy_changes, entropy_code | 0.0623 | WSCDS | +0.0197 |
| AF | process, entropy_code | 0.0499 | WSCDS | +0.0197 |

## Notes

- The views: process (15 inputs: change log: versions, fixes, authors, lines added and removed), defects (5 inputs: past defects by severity and priority), code (17 inputs: size, coupling, inheritance and complexity of the last version), entropy_changes (5 inputs: how scattered the changes were), churn_code (17 inputs: how much the code metrics moved over the versions), entropy_code (17 inputs: how scattered those moves were). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

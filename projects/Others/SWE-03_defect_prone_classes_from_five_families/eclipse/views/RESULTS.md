# SWE-03: Defect-prone classes, Eclipse JDT Core, one model per view (6 views)

Run 2026-12-14 18:29 (3.8 min). 997 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 797 training items and 200 test items (76 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 4 of 15; 5 candidates; kept (the candidates and the best of the rest): A = process, B = defects, C = code, D = entropy_changes, E = churn_code, F = entropy_code. The best single model (code) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **code** (score form): training 0.8458, test **0.8494**.
- CFA's choice (chosen on training): **ARC of ACEF** (process, code, churn_code, entropy_code): training 0.8838, test **0.8638**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0240, +0.0525]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8500 (code), best combination 0.8649 (ARC of CEF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0405** (sd 0.0156); corrected resampled t-test (Nadeau & Bengio 2003): t = 4.45, p = 0.001: **beat the best single model**.

On the test part, 104 of 342 combinations score better than the best single model, and 233 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 21 of 57 | 15 of 57 |
| Diversity strength | 23 of 57 | 10 of 57 |
| Performance | 21 of 57 | 14 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8494 (code (ASC)) | mean 0.8130, range 0.7294 to 0.8552 |
| CFA's choice, test | 0.8638 (ARC of process+code+churn_code+entropy_code) | mean 0.8534, range 0.7892 to 0.8928 |
| CFA minus best single | +0.0144, 95% CI [-0.0240, +0.0525] | mean +0.0405, sd 0.0156, range +0.0144 to +0.0598 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 4.45, p = 0.001: beat the best single model |

Between splits the best single model's test AUC moved over 0.1258 and the difference over 0.0454 (one split's 95% interval is 0.0977 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | code (ASC): 0.8494 | yes | ARC of process+code+churn_code+entropy_code | 0.8638 | +0.0144 [-0.0240, +0.0525] | no gain shown | 4 of 15 | 30% |
| 1 | entropy_code (ASC): 0.8552 | yes | ARC of code+entropy_changes+entropy_code | 0.8732 | +0.0180 [-0.0154, +0.0545] | no gain shown | 3 of 15 | 56% |
| 2 | entropy_changes (ASC): 0.7859 | yes | WRCDS of process+code+entropy_changes+churn_code+entropy_code | 0.8326 | +0.0468 [+0.0045, +0.0910] | beat the best single model | 1 of 15 | 96% |
| 3 | code (ASC): 0.8178 | yes | ARC of code+entropy_changes+entropy_code | 0.8675 | +0.0498 [+0.0038, +0.1000] | beat the best single model | 9 of 15 | 100% |
| 4 | code (ASC): 0.7846 | yes | WSCDS of code+entropy_changes+entropy_code | 0.8242 | +0.0396 [-0.0219, +0.1028] | no gain shown | 14 of 15 | 100% |
| 5 | code (ASC): 0.8415 | yes | WSCP of process+code+entropy_changes+entropy_code | 0.8928 | +0.0512 [-0.0021, +0.1152] | no gain shown | 4 of 15 | 98% |
| 6 | code (ASC): 0.8037 | yes | WSCDS of code+entropy_changes+entropy_code | 0.8543 | +0.0506 [+0.0034, +0.1091] | beat the best single model | 3 of 15 | 100% |
| 7 | code (ASC): 0.8372 | yes | WRCDS of code+entropy_changes+entropy_code | 0.8879 | +0.0506 [+0.0124, +0.0909] | beat the best single model | 1 of 15 | 100% |
| 8 | code (ASC): 0.8441 | yes | ARC of code+entropy_changes+entropy_code | 0.8882 | +0.0440 [-0.0054, +0.0947] | no gain shown | 1 of 15 | 93% |
| 9 | entropy_code (ASC): 0.7294 | yes | ARC of process+code+entropy_changes+churn_code+entropy_code | 0.7892 | +0.0598 [+0.0091, +0.1185] | beat the best single model | 6 of 15 | 98% |
| 10 | code (ASC): 0.7937 | yes | ARC of code+entropy_changes+churn_code+entropy_code | 0.8141 | +0.0204 [-0.0329, +0.0773] | no gain shown | 6 of 15 | 84% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of code | 0.8458 | 0.8494 | [0.7678, 0.9176] | - |
| cfa | ARC of process, code, churn_code, entropy_code | 0.8838 | 0.8638 | [0.7897, 0.9283] | [-0.0240, +0.0525] no gain shown |
| type:ASC | ASC of process, code, entropy_code | 0.8782 | 0.8507 | [0.7662, 0.9215] | [-0.0390, +0.0372] no gain shown |
| type:ARC | ARC of process, code, churn_code, entropy_code | 0.8838 | 0.8638 | [0.7897, 0.9283] | [-0.0240, +0.0525] no gain shown |
| type:WSCDS | WSCDS of process, code, entropy_changes, churn_code, entropy_code | 0.8794 | 0.8599 | [0.7818, 0.9240] | [-0.0364, +0.0562] no gain shown |
| type:WRCDS | WRCDS of process, code, churn_code, entropy_code | 0.8821 | 0.8644 | [0.7911, 0.9282] | [-0.0265, +0.0548] no gain shown |
| type:WSCP | WSCP of process, code, entropy_changes, churn_code, entropy_code | 0.8785 | 0.8603 | [0.7809, 0.9249] | [-0.0376, +0.0561] no gain shown |
| type:WRCP | WRCP of process, code, churn_code, entropy_code | 0.8837 | 0.8635 | [0.7881, 0.9282] | [-0.0249, +0.0527] no gain shown |
| k2 | ARC of code, entropy_code | 0.8772 | 0.8597 | [0.7805, 0.9297] | [-0.0177, +0.0408] no gain shown |
| k3 | ARC of process, code, entropy_code | 0.8825 | 0.8589 | [0.7777, 0.9302] | [-0.0252, +0.0413] no gain shown |
| k4 | ARC of process, code, churn_code, entropy_code | 0.8838 | 0.8638 | [0.7897, 0.9283] | [-0.0240, +0.0525] no gain shown |
| k5 | ARC of process, code, entropy_changes, churn_code, entropy_code | 0.8825 | 0.8550 | [0.7745, 0.9279] | [-0.0363, +0.0463] no gain shown |
| k6 | WSCDS of process, defects, code, entropy_changes, churn_code, entropy_code | 0.8763 | 0.8555 | [0.7745, 0.9239] | [-0.0440, +0.0543] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| process |  | 0.8256 | 0.8256 | 0.7994 | 0.7996 | yes | A | 3.3 |
| defects |  | 0.8015 | 0.8015 | 0.7967 | 0.7964 | yes | B | 2.7 |
| code |  | 0.8458 | 0.8458 | 0.8494 | 0.8500 | yes | C | 2.4 |
| entropy_changes |  | 0.8283 | 0.8283 | 0.8117 | 0.8107 | yes | D | 2.1 |
| churn_code |  | 0.8234 | 0.8234 | 0.8117 | 0.8069 | yes | E | 1.8 |
| entropy_code |  | 0.8453 | 0.8453 | 0.8216 | 0.8220 | yes | F | 3.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | process, defects, code, entropy_changes, churn_code, entropy_code | entropy_code (ASC): 0.6187 | ARC of process+code+entropy_changes+churn_code+entropy_code: 0.7061 | [+0.0265, +0.1513] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | process, code | 0.1149 | WRCP | -0.0035 |
| CE | code, churn_code | 0.1078 | WRCP | +0.0140 |
| BF | defects, entropy_code | 0.0973 | WSCP | -0.0020 |
| AF | process, entropy_code | 0.0903 | ARC | +0.0187 |
| BC | defects, code | 0.0900 | WSCDS | -0.0077 |
| EF | churn_code, entropy_code | 0.0823 | WSCDS | +0.0161 |
| AB | process, defects | 0.0800 | WSCP | +0.0036 |
| BE | defects, churn_code | 0.0790 | ASC | +0.0195 |
| CD | code, entropy_changes | 0.0760 | ARC | -0.0020 |
| CF | code, entropy_code | 0.0639 | ARC | +0.0104 |
| BD | defects, entropy_changes | 0.0591 | WRCDS | -0.0028 |
| AD | process, entropy_changes | 0.0583 | ARC | +0.0174 |
| DE | entropy_changes, churn_code | 0.0549 | ASC | +0.0234 |
| DF | entropy_changes, entropy_code | 0.0481 | WSCDS | +0.0033 |
| AE | process, churn_code | 0.0211 | ARC | +0.0311 |

## Notes

- The views: process (15 inputs: change log: versions, fixes, authors, lines added and removed), defects (5 inputs: past defects by severity and priority), code (17 inputs: size, coupling, inheritance and complexity of the last version), entropy_changes (5 inputs: how scattered the changes were), churn_code (17 inputs: how much the code metrics moved over the versions), entropy_code (17 inputs: how scattered those moves were). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

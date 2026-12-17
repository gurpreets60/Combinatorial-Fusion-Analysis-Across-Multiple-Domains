# SWE-03: Defect-prone classes, Mylyn, one model per view (6 views)

Run 2026-12-14 18:55 (8.41 min). 1,862 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 1,489 training items and 373 test items (76 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 14 of 15; 6 candidates; kept (the candidates): A = process, B = defects, C = code, D = entropy_changes, E = churn_code, F = entropy_code. The best single model (process) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **process** (score form): training 0.8033, test **0.7884**.
- CFA's choice (chosen on training): **ARC of ABCDF** (process, defects, code, entropy_changes, entropy_code): training 0.8416, test **0.8204**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0072, +0.0703]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7884 (process), best combination 0.8305 (ARC of ACF).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.0258** (sd 0.0233); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.89, p = 0.087: **no gain shown**.

On the test part, 211 of 342 combinations score better than the best single model, and 318 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 32 of 57 | 39 of 57 |
| Diversity strength | 33 of 57 | 37 of 57 |
| Performance | 32 of 57 | 38 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7884 (process (ASC)) | mean 0.7925, range 0.7565 to 0.8502 |
| CFA's choice, test | 0.8204 (ARC of process+defects+code+entropy_changes+entropy_code) | mean 0.8182, range 0.7724 to 0.8668 |
| CFA minus best single | +0.0321, 95% CI [-0.0072, +0.0703] | mean +0.0258, sd 0.0233, range -0.0036 to +0.0647 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.89, p = 0.087: no gain shown |

Between splits the best single model's test AUC moved over 0.0938 and the difference over 0.0683 (one split's 95% interval is 0.0836 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | process (ASC): 0.7884 | yes | ARC of process+defects+code+entropy_changes+entropy_code | 0.8204 | +0.0321 [-0.0072, +0.0703] | no gain shown | 14 of 15 | 62% |
| 1 | process (ASC): 0.7878 | yes | ARC of process+defects+code | 0.7949 | +0.0071 [-0.0374, +0.0509] | no gain shown | 5 of 15 | 37% |
| 2 | process (ASC): 0.8502 | yes | ARC of process+defects+code+entropy_changes | 0.8594 | +0.0092 [-0.0298, +0.0456] | no gain shown | 9 of 15 | 16% |
| 3 | process (ASC): 0.8021 | yes | WSCP of process+defects+code+entropy_changes+entropy_code | 0.8668 | +0.0647 [+0.0300, +0.1012] | beat the best single model | 4 of 15 | 82% |
| 4 | process (ASC): 0.7836 | yes | WRCDS of process+defects+code+entropy_changes+churn_code | 0.8030 | +0.0194 [-0.0389, +0.0793] | no gain shown | 3 of 15 | 43% |
| 5 | process (ASC): 0.7642 | yes | WRCDS of process+defects+code+entropy_changes | 0.7827 | +0.0185 [-0.0245, +0.0617] | no gain shown | 3 of 15 | 62% |
| 6 | process (ASC): 0.7916 | yes | WRCDS of process+defects+code+entropy_changes+entropy_code | 0.8542 | +0.0626 [+0.0243, +0.1039] | beat the best single model | 2 of 15 | 62% |
| 7 | process (ASC): 0.8048 | yes | ARC of process+defects+code+entropy_changes+churn_code | 0.8538 | +0.0491 [-0.0039, +0.1058] | no gain shown | 6 of 15 | 84% |
| 8 | process (ASC): 0.7565 | yes | ARC of process+defects+code+entropy_changes | 0.7724 | +0.0159 [-0.0176, +0.0476] | no gain shown | 8 of 15 | 33% |
| 9 | process (ASC): 0.7988 | yes | WSCP of process+defects+code+entropy_changes+entropy_code | 0.8075 | +0.0086 [-0.0300, +0.0465] | no gain shown | 4 of 15 | 25% |
| 10 | process (ASC): 0.7891 | yes | WRCDS of process+code+entropy_changes | 0.7855 | -0.0036 [-0.0383, +0.0336] | no gain shown | 7 of 15 | 37% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of process | 0.8033 | 0.7884 | [0.7271, 0.8480] | - |
| cfa | ARC of process, defects, code, entropy_changes, entropy_code | 0.8416 | 0.8204 | [0.7661, 0.8673] | [-0.0072, +0.0703] no gain shown |
| type:ASC | ASC of process, defects, code, entropy_changes, entropy_code | 0.8398 | 0.8084 | [0.7531, 0.8590] | [-0.0230, +0.0615] no gain shown |
| type:ARC | ARC of process, defects, code, entropy_changes, entropy_code | 0.8416 | 0.8204 | [0.7661, 0.8673] | [-0.0072, +0.0703] no gain shown |
| type:WSCDS | WSCDS of process, defects, code, entropy_changes, entropy_code | 0.8390 | 0.8086 | [0.7527, 0.8587] | [-0.0217, +0.0609] no gain shown |
| type:WRCDS | WRCDS of process, defects, code, entropy_changes, entropy_code | 0.8408 | 0.8197 | [0.7645, 0.8665] | [-0.0083, +0.0709] no gain shown |
| type:WSCP | WSCP of process, defects, code, entropy_changes, entropy_code | 0.8397 | 0.8091 | [0.7531, 0.8591] | [-0.0212, +0.0616] no gain shown |
| type:WRCP | WRCP of process, defects, code, entropy_changes, entropy_code | 0.8407 | 0.8193 | [0.7643, 0.8662] | [-0.0088, +0.0701] no gain shown |
| k2 | ARC of process, code | 0.8248 | 0.8227 | [0.7639, 0.8733] | [-0.0067, +0.0731] no gain shown |
| k3 | ARC of process, defects, code | 0.8364 | 0.8096 | [0.7472, 0.8660] | [-0.0246, +0.0685] no gain shown |
| k4 | ARC of process, defects, code, entropy_code | 0.8403 | 0.8243 | [0.7693, 0.8725] | [-0.0056, +0.0790] no gain shown |
| k5 | ARC of process, defects, code, entropy_changes, entropy_code | 0.8416 | 0.8204 | [0.7661, 0.8673] | [-0.0072, +0.0703] no gain shown |
| k6 | WSCDS of process, defects, code, entropy_changes, churn_code, entropy_code | 0.8364 | 0.8110 | [0.7533, 0.8605] | [-0.0273, +0.0687] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| process |  | 0.8033 | 0.8033 | 0.7884 | 0.7882 | yes | A | 7.1 |
| defects |  | 0.7256 | 0.7256 | 0.7071 | 0.7072 | yes | B | 5.5 |
| code |  | 0.7559 | 0.7559 | 0.7508 | 0.7509 | yes | C | 6.2 |
| entropy_changes |  | 0.7456 | 0.7456 | 0.7448 | 0.7454 | yes | D | 9.4 |
| churn_code |  | 0.7192 | 0.7192 | 0.7233 | 0.7230 | yes | E | 4.5 |
| entropy_code |  | 0.7313 | 0.7313 | 0.7425 | 0.7428 | yes | F | 5.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | process, defects, code, entropy_changes, churn_code, entropy_code | process (ASC): 0.3518 | ARC of process+code+entropy_changes+churn_code: 0.3838 | [-0.0542, +0.1183] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | process, entropy_changes | 0.1005 | WRCDS | +0.0025 |
| AF | process, entropy_code | 0.0991 | WSCDS | +0.0107 |
| AB | process, defects | 0.0970 | WSCDS | -0.0124 |
| CD | code, entropy_changes | 0.0966 | ARC | +0.0394 |
| BC | defects, code | 0.0870 | ASC | +0.0041 |
| CF | code, entropy_code | 0.0865 | WRCP | +0.0501 |
| BD | defects, entropy_changes | 0.0667 | WSCP | +0.0125 |
| DE | entropy_changes, churn_code | 0.0651 | ARC | +0.0152 |
| AE | process, churn_code | 0.0642 | ARC | -0.0035 |
| DF | entropy_changes, entropy_code | 0.0640 | WRCP | +0.0326 |
| BE | defects, churn_code | 0.0612 | WRCP | +0.0199 |
| EF | churn_code, entropy_code | 0.0558 | ASC | +0.0029 |
| CE | code, churn_code | 0.0502 | ARC | +0.0279 |
| AC | process, code | 0.0276 | ARC | +0.0343 |
| BF | defects, entropy_code | 0.0260 | WSCP | +0.0326 |

## Notes

- The views: process (15 inputs: change log: versions, fixes, authors, lines added and removed), defects (5 inputs: past defects by severity and priority), code (17 inputs: size, coupling, inheritance and complexity of the last version), entropy_changes (5 inputs: how scattered the changes were), churn_code (17 inputs: how much the code metrics moved over the versions), entropy_code (17 inputs: how scattered those moves were). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# CYB-14: Two face matchers (3,000 people)

Run 2026-12-14 18:14 (6.44 min). 1,006,000 rows. Measure: genuine accept rate at a false accept rate of 0.01% (higher is better). 2 ready-made scoring systems.

Paper to compare with: Nandakumar K., Chen Y., Dass S.C., Jain A.K. (2008). Likelihood ratio-based biometric score fusion. IEEE Transactions on Pattern Analysis and Machine Intelligence 30(2), 342-347; numbers read in Nandakumar's open thesis (2008), Table 3.1

## What was done, in order

1. **Split.** One random split (seed 0): 503,000 training items and 503,000 test items.
2. **Score.** The similarity scores of 2 matchers, as NIST released them. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of genuine accept rate at a false accept rate of 0.01%: 0.0000; 2 of 2 models beat it. Cognitive diversity of the 1 pairs, sorted: the knee is at pair 1 of 1; 2 candidates; kept (the candidates and the best of the rest): A = face C, B = face G. The best single model (face C) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 6,000 groups of items that belong together).
6. **Extra splits** (the paper's set-up: 20 random halves). Steps 1-5 repeated on 19 more random splits (seeds 1-19). The one-split result and the 20-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **face C** (score form): training 0.7070, test **0.6947**.
- CFA's choice (chosen on training): **WSCP of AB** (face C, face G): training 0.7533, test **0.7580**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0340, +0.0803]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6947 (face C), best combination 0.7580 (WSCP of AB).
- Over all 20 splits: CFA's choice ahead in **20**, tied in 0, behind in 0; mean difference **+0.0534** (sd 0.0076); corrected resampled t-test (Nadeau & Bengio 2003): t = 6.86, p < 0.001: **beat the best single model**.

On the test part, 6 of 6 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 1 | 1 of 1 |
| Diversity strength | 1 of 1 | 1 of 1 |
| Performance | 1 of 1 | 1 of 1 |

## One split or 20

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 20 splits |
|---|---|---|
| Best single model, test | 0.6947 (face C (ASC)) | mean 0.7022, range 0.6853 to 0.7213 |
| CFA's choice, test | 0.7580 (WSCP of face C+face G) | mean 0.7556, range 0.7450 to 0.7670 |
| CFA minus best single | +0.0633, 95% CI [+0.0340, +0.0803] | mean +0.0534, sd 0.0076, range +0.0390 to +0.0657 |
| Verdict | beat the best single model | CFA ahead in 20, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 20, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 6.86, p < 0.001: beat the best single model |

Between splits the best single model's test genuine accept rate at a false accept rate of 0.01% moved over 0.0360 and the difference over 0.0267 (one split's 95% interval is 0.0465 wide on average). The best single model was among the selected models in 20 of 20 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | face C (ASC): 0.6947 | yes | WSCP of face C+face G | 0.7580 | +0.0633 [+0.0340, +0.0803] | beat the best single model | 1 of 1 | 100% |
| 1 | face C (ASC): 0.6923 | yes | WSCP of face C+face G | 0.7500 | +0.0577 [+0.0260, +0.0764] | beat the best single model | 1 of 1 | 100% |
| 2 | face C (ASC): 0.6920 | yes | WSCP of face C+face G | 0.7550 | +0.0630 [+0.0375, +0.0814] | beat the best single model | 1 of 1 | 100% |
| 3 | face C (ASC): 0.6900 | yes | ASC of face C+face G | 0.7450 | +0.0550 [+0.0299, +0.0741] | beat the best single model | 1 of 1 | 100% |
| 4 | face C (ASC): 0.6947 | yes | WSCP of face C+face G | 0.7587 | +0.0640 [+0.0312, +0.0798] | beat the best single model | 1 of 1 | 100% |
| 5 | face C (ASC): 0.6853 | yes | WSCP of face C+face G | 0.7510 | +0.0657 [+0.0262, +0.0838] | beat the best single model | 1 of 1 | 100% |
| 6 | face C (ASC): 0.7043 | yes | WSCP of face C+face G | 0.7617 | +0.0573 [+0.0309, +0.0719] | beat the best single model | 1 of 1 | 100% |
| 7 | face C (ASC): 0.7057 | yes | ASC of face C+face G | 0.7487 | +0.0430 [+0.0245, +0.0700] | beat the best single model | 1 of 1 | 100% |
| 8 | face C (ASC): 0.7207 | yes | WSCP of face C+face G | 0.7597 | +0.0390 [+0.0201, +0.0623] | beat the best single model | 1 of 1 | 100% |
| 9 | face C (ASC): 0.7123 | yes | WSCP of face C+face G | 0.7637 | +0.0513 [+0.0311, +0.0710] | beat the best single model | 1 of 1 | 100% |
| 10 | face C (ASC): 0.6980 | yes | WSCP of face C+face G | 0.7517 | +0.0537 [+0.0254, +0.0736] | beat the best single model | 1 of 1 | 100% |
| 11 | face C (ASC): 0.7067 | yes | WSCP of face C+face G | 0.7540 | +0.0473 [+0.0319, +0.0741] | beat the best single model | 1 of 1 | 100% |
| 12 | face C (ASC): 0.7087 | yes | WSCP of face C+face G | 0.7630 | +0.0543 [+0.0338, +0.0793] | beat the best single model | 1 of 1 | 100% |
| 13 | face C (ASC): 0.7093 | yes | WSCP of face C+face G | 0.7593 | +0.0500 [+0.0263, +0.0745] | beat the best single model | 1 of 1 | 100% |
| 14 | face C (ASC): 0.6940 | yes | WSCP of face C+face G | 0.7497 | +0.0557 [+0.0246, +0.0735] | beat the best single model | 1 of 1 | 100% |
| 15 | face C (ASC): 0.6973 | yes | WSCP of face C+face G | 0.7513 | +0.0540 [+0.0365, +0.0796] | beat the best single model | 1 of 1 | 100% |
| 16 | face C (ASC): 0.7213 | yes | WSCP of face C+face G | 0.7670 | +0.0457 [+0.0242, +0.0717] | beat the best single model | 1 of 1 | 100% |
| 17 | face C (ASC): 0.6987 | yes | WSCP of face C+face G | 0.7490 | +0.0503 [+0.0317, +0.0777] | beat the best single model | 1 of 1 | 100% |
| 18 | face C (ASC): 0.7157 | yes | WSCP of face C+face G | 0.7567 | +0.0410 [+0.0152, +0.0666] | beat the best single model | 1 of 1 | 100% |
| 19 | face C (ASC): 0.7027 | yes | WSCP of face C+face G | 0.7587 | +0.0560 [+0.0351, +0.0853] | beat the best single model | 1 of 1 | 100% |

## Beside the paper's numbers

| | Value |
|---|---|
| Nandakumar et al. 2008, best single matcher (mean of 20 random halves) | 0.712 |
| ... their likelihood-ratio fusion | 0.772 |
| Ours: best single, chosen on training (test part) | 0.6947 |
| Ours: CFA's choice, chosen on training (test part) | 0.7580 |
| Ours over 20 splits: best single, mean | 0.7022 |
| Ours over 20 splits: CFA's choice, mean | 0.7556 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of face C | 0.7070 | 0.6947 | [0.6771, 0.7266] | - |
| cfa | WSCP of face C, face G | 0.7533 | 0.7580 | [0.7357, 0.7763] | [+0.0340, +0.0803] beat the best single model |
| type:ASC | ASC of face C, face G | 0.7523 | 0.7553 | [0.7298, 0.7725] | [+0.0293, +0.0778] beat the best single model |
| type:ARC | ARC of face C, face G | 0.7330 | 0.7527 | [0.7238, 0.7700] | [+0.0244, +0.0752] beat the best single model |
| type:WSCDS | WSCDS of face C, face G | 0.7523 | 0.7553 | [0.7298, 0.7725] | [+0.0293, +0.0778] beat the best single model |
| type:WRCDS | WRCDS of face C, face G | 0.7330 | 0.7527 | [0.7238, 0.7700] | [+0.0244, +0.0752] beat the best single model |
| type:WSCP | WSCP of face C, face G | 0.7533 | 0.7580 | [0.7357, 0.7763] | [+0.0340, +0.0803] beat the best single model |
| type:WRCP | WRCP of face C, face G | 0.7330 | 0.7500 | [0.7227, 0.7682] | [+0.0228, +0.0728] beat the best single model |
| k2 | WSCP of face C, face G | 0.7533 | 0.7580 | [0.7357, 0.7763] | [+0.0340, +0.0803] beat the best single model |

## Every model

The genuine accept rate at a false accept rate of 0.01% of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| face C |  | 0.7070 | 0.7070 | 0.6947 | 0.6940 | yes | A | 0.0 |
| face G |  | 0.6410 | 0.6410 | 0.6250 | 0.6247 | yes | B | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | face C, face G | face C (ASC): 0.9849 | ARC of face C+face G: 0.9867 | [-0.0003, +0.0039] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | face C, face G | 0.2730 | WSCP | +0.0633 |

## Notes

- The bootstrap draws whole user samples, since one sample takes part in many comparisons.
- All genuine pairs, and 1 million of the impostor pairs drawn at random.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

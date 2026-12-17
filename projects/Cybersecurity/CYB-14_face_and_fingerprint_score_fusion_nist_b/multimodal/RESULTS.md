# CYB-14: Face and fingerprint (517 people, four matchers)

Run 2026-12-14 18:01 (4.19 min). 267,289 rows. Measure: genuine accept rate at a false accept rate of 0.01% (higher is better). 4 ready-made scoring systems.

Paper to compare with: Nandakumar K., Chen Y., Dass S.C., Jain A.K. (2008). Likelihood ratio-based biometric score fusion. IEEE Transactions on Pattern Analysis and Machine Intelligence 30(2), 342-347; numbers read in Nandakumar's open thesis (2008), Table 3.1

## What was done, in order

1. **Split.** One random split (seed 0): 133,644 training items and 133,645 test items.
2. **Score.** The similarity scores of 4 matchers, as NIST released them. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of genuine accept rate at a false accept rate of 0.01%: 0.0000; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 3 of 6; 4 candidates; kept (the candidates and the best of the rest): A = face C, B = face G, C = left index, D = right index. The best single model (right index) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 517 groups of items that belong together).
6. **Extra splits** (the paper's set-up: 20 random halves). Steps 1-5 repeated on 19 more random splits (seeds 1-19). The one-split result and the 20-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **right index** (score form): training 0.8450, test **0.8610**.
- CFA's choice (chosen on training): **ASC of ABCD** (face C, face G, left index, right index): training 0.9884, test **1.0000**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0969, +0.1868]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8610 (right index), best combination 1.0000 (ASC of ABCD).
- Over all 20 splits: CFA's choice ahead in **20**, tied in 0, behind in 0; mean difference **+0.1376** (sd 0.0160); corrected resampled t-test (Nadeau & Bengio 2003): t = 8.39, p < 0.001: **beat the best single model**.

On the test part, 30 of 66 combinations score better than the best single model, and 45 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 10 of 11 | 0 of 11 |
| Diversity strength | 10 of 11 | 0 of 11 |
| Performance | 10 of 11 | 0 of 11 |

## One split or 20

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 20 splits |
|---|---|---|
| Best single model, test | 0.8610 (right index (ASC)) | mean 0.8529, range 0.8263 to 0.8842 |
| CFA's choice, test | 1.0000 (ASC of face C+face G+left index+right index) | mean 0.9905, range 0.9768 to 1.0000 |
| CFA minus best single | +0.1390, 95% CI [+0.0969, +0.1868] | mean +0.1376, sd 0.0160, range +0.1120 to +0.1622 |
| Verdict | beat the best single model | CFA ahead in 20, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 20, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 8.39, p < 0.001: beat the best single model |

Between splits the best single model's test genuine accept rate at a false accept rate of 0.01% moved over 0.0579 and the difference over 0.0502 (one split's 95% interval is 0.0868 wide on average). The best single model was among the selected models in 20 of 20 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | right index (ASC): 0.8610 | yes | ASC of face C+face G+left index+right index | 1.0000 | +0.1390 [+0.0969, +0.1868] | beat the best single model | 3 of 6 | 45% |
| 1 | right index (ASC): 0.8456 | yes | WSCP of face C+face G+left index+right index | 0.9961 | +0.1506 [+0.1111, +0.1992] | beat the best single model | 3 of 6 | 47% |
| 2 | right index (ASC): 0.8803 | yes | WSCP of face C+face G+left index+right index | 0.9923 | +0.1120 [+0.0758, +0.1581] | beat the best single model | 3 of 6 | 45% |
| 3 | right index (ASC): 0.8533 | yes | ASC of face G+left index+right index | 0.9768 | +0.1236 [+0.0821, +0.1634] | beat the best single model | 3 of 6 | 45% |
| 4 | right index (ASC): 0.8842 | yes | WSCP of face C+face G+left index+right index | 0.9961 | +0.1120 [+0.0720, +0.1520] | beat the best single model | 3 of 6 | 45% |
| 5 | right index (ASC): 0.8571 | yes | WSCP of face C+face G+left index+right index | 0.9884 | +0.1313 [+0.0866, +0.1712] | beat the best single model | 3 of 6 | 45% |
| 6 | right index (ASC): 0.8340 | yes | ASC of face G+left index+right index | 0.9807 | +0.1467 [+0.0974, +0.1907] | beat the best single model | 3 of 6 | 65% |
| 7 | right index (ASC): 0.8726 | yes | ASC of face C+face G+left index+right index | 0.9961 | +0.1236 [+0.0811, +0.1660] | beat the best single model | 3 of 6 | 45% |
| 8 | right index (ASC): 0.8378 | yes | WSCP of face C+face G+left index+right index | 0.9961 | +0.1583 [+0.1106, +0.2033] | beat the best single model | 3 of 6 | 50% |
| 9 | right index (ASC): 0.8571 | yes | ASC of face C+face G+left index+right index | 0.9807 | +0.1236 [+0.0803, +0.1699] | beat the best single model | 3 of 6 | 50% |
| 10 | right index (ASC): 0.8533 | yes | WSCP of face C+face G+left index+right index | 0.9884 | +0.1351 [+0.0929, +0.1784] | beat the best single model | 3 of 6 | 47% |
| 11 | right index (ASC): 0.8263 | yes | WSCP of face C+face G+left index+right index | 0.9884 | +0.1622 [+0.1221, +0.2078] | beat the best single model | 3 of 6 | 89% |
| 12 | right index (ASC): 0.8494 | yes | ASC of face C+face G+left index+right index | 0.9846 | +0.1351 [+0.0936, +0.1832] | beat the best single model | 3 of 6 | 45% |
| 13 | right index (ASC): 0.8417 | yes | WSCP of face C+face G+left index+right index | 0.9923 | +0.1506 [+0.1063, +0.1921] | beat the best single model | 3 of 6 | 47% |
| 14 | right index (ASC): 0.8301 | yes | ASC of face C+face G+left index+right index | 0.9923 | +0.1622 [+0.1161, +0.2040] | beat the best single model | 3 of 6 | 53% |
| 15 | right index (ASC): 0.8687 | yes | WSCP of face C+face G+left index+right index | 1.0000 | +0.1313 [+0.0923, +0.1744] | beat the best single model | 3 of 6 | 45% |
| 16 | right index (ASC): 0.8687 | yes | ASC of face C+face G+left index+right index | 0.9846 | +0.1158 [+0.0726, +0.1583] | beat the best single model | 3 of 6 | 45% |
| 17 | right index (ASC): 0.8571 | yes | WSCP of face C+face G+left index+right index | 0.9961 | +0.1390 [+0.0960, +0.1793] | beat the best single model | 3 of 6 | 53% |
| 18 | right index (ASC): 0.8417 | yes | WSCP of face C+face G+left index+right index | 0.9923 | +0.1506 [+0.1058, +0.1923] | beat the best single model | 3 of 6 | 50% |
| 19 | right index (ASC): 0.8378 | yes | ASC of face C+face G+left index+right index | 0.9884 | +0.1506 [+0.1038, +0.2000] | beat the best single model | 3 of 6 | 50% |

## Beside the paper's numbers

| | Value |
|---|---|
| Nandakumar et al. 2008, best single matcher (mean of 20 random halves) | 0.853 |
| ... their likelihood-ratio fusion | 0.991 |
| Ours: best single, chosen on training (test part) | 0.8610 |
| Ours: CFA's choice, chosen on training (test part) | 1.0000 |
| Ours over 20 splits: best single, mean | 0.8529 |
| Ours over 20 splits: CFA's choice, mean | 0.9905 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of right index | 0.8450 | 0.8610 | [0.8109, 0.9015] | - |
| cfa | ASC of face C, face G, left index, right index | 0.9884 | 1.0000 | [0.9891, 1.0000] | [+0.0969, +0.1868] beat the best single model |
| type:ASC | ASC of face C, face G, left index, right index | 0.9884 | 1.0000 | [0.9891, 1.0000] | [+0.0969, +0.1868] beat the best single model |
| type:ARC | ARC of face C, right index | 0.8643 | 0.8378 | [0.7905, 0.8862] | [-0.0681, +0.0269] no gain shown |
| type:WSCDS | WSCDS of face C, face G, left index, right index | 0.9845 | 0.9923 | [0.9779, 1.0000] | [+0.0891, +0.1822] beat the best single model |
| type:WRCDS | WRCDS of face C, right index | 0.8682 | 0.8301 | [0.7873, 0.8819] | [-0.0674, +0.0195] no gain shown |
| type:WSCP | WSCP of face C, face G, left index, right index | 0.9884 | 1.0000 | [0.9961, 1.0000] | [+0.0985, +0.1878] beat the best single model |
| type:WRCP | WRCP of face C, right index | 0.8643 | 0.8340 | [0.7905, 0.8872] | [-0.0672, +0.0274] no gain shown |
| k2 | WSCDS of face C, right index | 0.9767 | 0.9653 | [0.9457, 0.9923] | [+0.0709, +0.1550] beat the best single model |
| k3 | ASC of face G, left index, right index | 0.9806 | 0.9961 | [0.9808, 1.0000] | [+0.0925, +0.1818] beat the best single model |
| k4 | ASC of face C, face G, left index, right index | 0.9884 | 1.0000 | [0.9891, 1.0000] | [+0.0969, +0.1868] beat the best single model |

## Every model

The genuine accept rate at a false accept rate of 0.01% of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| face C |  | 0.7519 | 0.7519 | 0.6602 | 0.6602 | yes | A | 0.0 |
| face G |  | 0.6667 | 0.6667 | 0.6950 | 0.6950 | yes | B | 0.0 |
| left index |  | 0.7829 | 0.7829 | 0.7568 | 0.7568 | yes | C | 0.0 |
| right index |  | 0.8450 | 0.8450 | 0.8610 | 0.8610 | yes | D | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | face C, face G, left index, right index | face C (ASC): 0.9927 | ASC of face C+left index+right index: 0.9999 | [+0.0038, +0.0114] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | face C, right index | 0.7746 | WSCDS | +0.1042 |
| AC | face C, left index | 0.7744 | WSCDS | +0.1969 |
| BD | face G, right index | 0.3999 | ASC | +0.1120 |
| BC | face G, left index | 0.3998 | WSCP | +0.1969 |
| AB | face C, face G | 0.3966 | WSCDS | +0.0695 |
| CD | left index, right index | 0.0037 | ASC | +0.0579 |

## Notes

- The bootstrap draws whole user samples, since one sample takes part in many comparisons.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

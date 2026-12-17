# CYB-14: Two index fingers (6,000 people, one matcher)

Run 2026-12-14 18:07 (5.57 min). 1,006,000 rows. Measure: genuine accept rate at a false accept rate of 0.01% (higher is better). 2 ready-made scoring systems.

Paper to compare with: Nandakumar K., Chen Y., Dass S.C., Jain A.K. (2008). Likelihood ratio-based biometric score fusion. IEEE Transactions on Pattern Analysis and Machine Intelligence 30(2), 342-347; numbers read in Nandakumar's open thesis (2008), Table 3.1

## What was done, in order

1. **Split.** One random split (seed 0): 503,000 training items and 503,000 test items.
2. **Score.** The similarity scores of 2 matchers, as NIST released them. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of genuine accept rate at a false accept rate of 0.01%: 0.0000; 2 of 2 models beat it. Cognitive diversity of the 1 pairs, sorted: the knee is at pair 1 of 1; 2 candidates; kept (the candidates and the best of the rest): A = left index, B = right index. The best single model (right index) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 6,000 groups of items that belong together).
6. **Extra splits** (the paper's set-up: 20 random halves). Steps 1-5 repeated on 19 more random splits (seeds 1-19). The one-split result and the 20-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **right index** (score form): training 0.8303, test **0.8270**.
- CFA's choice (chosen on training): **ASC of AB** (left index, right index): training 0.9127, test **0.9083**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0701, +0.0945]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8270 (right index), best combination 0.9083 (ASC of AB).
- Over all 20 splits: CFA's choice ahead in **20**, tied in 0, behind in 0; mean difference **+0.0829** (sd 0.0047); corrected resampled t-test (Nadeau & Bengio 2003): t = 17.19, p < 0.001: **beat the best single model**.

On the test part, 3 of 6 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 1 | 0 of 1 |
| Diversity strength | 1 of 1 | 0 of 1 |
| Performance | 1 of 1 | 0 of 1 |

## One split or 20

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 20 splits |
|---|---|---|
| Best single model, test | 0.8270 (right index (ASC)) | mean 0.8271, range 0.8203 to 0.8353 |
| CFA's choice, test | 0.9083 (ASC of left index+right index) | mean 0.9100, range 0.9040 to 0.9160 |
| CFA minus best single | +0.0813, 95% CI [+0.0701, +0.0945] | mean +0.0829, sd 0.0047, range +0.0747 to +0.0890 |
| Verdict | beat the best single model | CFA ahead in 20, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 20, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 17.19, p < 0.001: beat the best single model |

Between splits the best single model's test genuine accept rate at a false accept rate of 0.01% moved over 0.0150 and the difference over 0.0143 (one split's 95% interval is 0.0255 wide on average). The best single model was among the selected models in 20 of 20 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | right index (ASC): 0.8270 | yes | ASC of left index+right index | 0.9083 | +0.0813 [+0.0701, +0.0945] | beat the best single model | 1 of 1 | 50% |
| 1 | right index (ASC): 0.8353 | yes | ASC of left index+right index | 0.9127 | +0.0773 [+0.0642, +0.0884] | beat the best single model | 1 of 1 | 50% |
| 2 | right index (ASC): 0.8283 | yes | ASC of left index+right index | 0.9083 | +0.0800 [+0.0695, +0.0943] | beat the best single model | 1 of 1 | 50% |
| 3 | right index (ASC): 0.8283 | yes | WSCP of left index+right index | 0.9100 | +0.0817 [+0.0664, +0.0920] | beat the best single model | 1 of 1 | 50% |
| 4 | right index (ASC): 0.8217 | yes | WSCP of left index+right index | 0.9057 | +0.0840 [+0.0697, +0.0946] | beat the best single model | 1 of 1 | 50% |
| 5 | right index (ASC): 0.8240 | yes | WSCP of left index+right index | 0.9117 | +0.0877 [+0.0760, +0.1013] | beat the best single model | 1 of 1 | 50% |
| 6 | right index (ASC): 0.8300 | yes | ASC of left index+right index | 0.9110 | +0.0810 [+0.0698, +0.0954] | beat the best single model | 1 of 1 | 50% |
| 7 | right index (ASC): 0.8273 | yes | ASC of left index+right index | 0.9120 | +0.0847 [+0.0726, +0.1007] | beat the best single model | 1 of 1 | 50% |
| 8 | right index (ASC): 0.8203 | yes | ASC of left index+right index | 0.9087 | +0.0883 [+0.0783, +0.1052] | beat the best single model | 1 of 1 | 50% |
| 9 | right index (ASC): 0.8220 | yes | WSCP of left index+right index | 0.9100 | +0.0880 [+0.0714, +0.0974] | beat the best single model | 1 of 1 | 50% |
| 10 | right index (ASC): 0.8210 | yes | WSCP of left index+right index | 0.9090 | +0.0880 [+0.0728, +0.0975] | beat the best single model | 1 of 1 | 50% |
| 11 | right index (ASC): 0.8257 | yes | WSCP of left index+right index | 0.9147 | +0.0890 [+0.0778, +0.1019] | beat the best single model | 1 of 1 | 50% |
| 12 | right index (ASC): 0.8263 | yes | WSCP of left index+right index | 0.9063 | +0.0800 [+0.0662, +0.0942] | beat the best single model | 1 of 1 | 50% |
| 13 | right index (ASC): 0.8293 | yes | WSCP of left index+right index | 0.9040 | +0.0747 [+0.0648, +0.0882] | beat the best single model | 1 of 1 | 50% |
| 14 | right index (ASC): 0.8310 | yes | WSCP of left index+right index | 0.9160 | +0.0850 [+0.0708, +0.0975] | beat the best single model | 1 of 1 | 50% |
| 15 | right index (ASC): 0.8343 | yes | ASC of left index+right index | 0.9097 | +0.0753 [+0.0639, +0.0868] | beat the best single model | 1 of 1 | 50% |
| 16 | right index (ASC): 0.8277 | yes | WSCP of left index+right index | 0.9130 | +0.0853 [+0.0703, +0.0954] | beat the best single model | 1 of 1 | 50% |
| 17 | right index (ASC): 0.8330 | yes | WSCP of left index+right index | 0.9083 | +0.0753 [+0.0637, +0.0887] | beat the best single model | 1 of 1 | 50% |
| 18 | right index (ASC): 0.8257 | yes | ASC of left index+right index | 0.9137 | +0.0880 [+0.0725, +0.0978] | beat the best single model | 1 of 1 | 50% |
| 19 | right index (ASC): 0.8243 | yes | WSCP of left index+right index | 0.9067 | +0.0823 [+0.0701, +0.0988] | beat the best single model | 1 of 1 | 50% |

## Beside the paper's numbers

| | Value |
|---|---|
| Nandakumar et al. 2008, best single matcher (mean of 20 random halves) | 0.835 |
| ... their likelihood-ratio fusion | 0.914 |
| Ours: best single, chosen on training (test part) | 0.8270 |
| Ours: CFA's choice, chosen on training (test part) | 0.9083 |
| Ours over 20 splits: best single, mean | 0.8271 |
| Ours over 20 splits: CFA's choice, mean | 0.9100 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of right index | 0.8303 | 0.8270 | [0.8102, 0.8391] | - |
| cfa | ASC of left index, right index | 0.9127 | 0.9083 | [0.8955, 0.9172] | [+0.0701, +0.0945] beat the best single model |
| type:ASC | ASC of left index, right index | 0.9127 | 0.9083 | [0.8955, 0.9172] | [+0.0701, +0.0945] beat the best single model |
| type:ARC | ARC of left index, right index | 0.8177 | 0.8160 | [0.8015, 0.8302] | [-0.0229, +0.0066] no gain shown |
| type:WSCDS | WSCDS of left index, right index | 0.9127 | 0.9083 | [0.8955, 0.9172] | [+0.0701, +0.0945] beat the best single model |
| type:WRCDS | WRCDS of left index, right index | 0.8177 | 0.8160 | [0.8015, 0.8302] | [-0.0229, +0.0066] no gain shown |
| type:WSCP | WSCP of left index, right index | 0.9123 | 0.9063 | [0.8955, 0.9163] | [+0.0701, +0.0934] beat the best single model |
| type:WRCP | WRCP of left index, right index | 0.8167 | 0.8150 | [0.8004, 0.8288] | [-0.0243, +0.0050] no gain shown |
| k2 | ASC of left index, right index | 0.9127 | 0.9083 | [0.8955, 0.9172] | [+0.0701, +0.0945] beat the best single model |

## Every model

The genuine accept rate at a false accept rate of 0.01% of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| left index |  | 0.7443 | 0.7443 | 0.7513 | 0.7513 | yes | A | 0.0 |
| right index |  | 0.8303 | 0.8303 | 0.8270 | 0.8270 | yes | B | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | left index, right index | right index (ASC): 0.9814 | ASC of left index+right index: 0.9933 | [+0.0091, +0.0150] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | left index, right index | 0.0043 | ASC | +0.0813 |

## Notes

- The bootstrap draws whole user samples, since one sample takes part in many comparisons.
- All genuine pairs, and 1 million of the impostor pairs drawn at random.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

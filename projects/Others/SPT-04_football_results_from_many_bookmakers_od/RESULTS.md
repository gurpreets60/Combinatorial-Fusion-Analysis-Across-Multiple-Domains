# SPT-04: Football results from six bookmakers' odds

Run 2026-12-14 18:30 (1.41 min). 81,220 rows. Measure: ranked probability score (lower is better). 6 ready-made scoring systems.

Paper to compare with: Strumbelj E. (2014). On determining probability forecasts from betting odds. International Journal of Forecasting 30(4), 934-943

## What was done, in order

1. **Split.** Time order (2012/13 to 2020/21 to choose, 2021/22 and 2022/23 to test): 66,818 training items and 14,402 test items.
2. **Score.** The probabilities in six bookmakers' odds (inverse odds, scaled to sum to one). Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of ranked probability score: 0.2276; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 6 of 15; 6 candidates; kept (the candidates): A = Bet365, B = Bet&Win, C = Interwetten, D = Pinnacle, E = VC Bet, F = William Hill. The best single model (Pinnacle) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **Pinnacle** (score form): training 0.2054, test **0.2031**.
- CFA's choice (chosen on training): **WSCDS of DE** (Pinnacle, VC Bet): training 0.2054, test **0.2031**.
- No skill on the test part (the training class shares): 0.2293.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.2031 (Pinnacle), best combination 0.2031 (WSCDS of DE).

On the test part, 1 of 342 combinations score better than the best single model, and 24 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 1 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: Bet365, its own probabilities as they are (test seasons; margin 5.7%) | 0.20348 |
| Reproduced here: Bet&Win, its own probabilities as they are (test seasons; margin 7.5%) | 0.20377 |
| Reproduced here: Interwetten, its own probabilities as they are (test seasons; margin 8.9%) | 0.20373 |
| Reproduced here: Pinnacle, its own probabilities as they are (test seasons; margin 3.0%) | 0.20325 |
| Reproduced here: VC Bet, its own probabilities as they are (test seasons; margin 5.1%) | 0.20339 |
| Reproduced here: William Hill, its own probabilities as they are (test seasons; margin 7.1%) | 0.20363 |
| Reproduced here: the plain average of the six (the market's usual consensus) | 0.20348 |
| Ours: best single, chosen on training (test part) | 0.2031 |
| Ours: CFA's choice, chosen on training (test part) | 0.2031 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of Pinnacle | 0.2054 | 0.2031 | [0.2012, 0.2051] | - |
| cfa | WSCDS of Pinnacle, VC Bet | 0.2054 | 0.2031 | [0.2012, 0.2051] | [-0.0000, +0.0000] no gain shown |
| type:ASC | ASC of Pinnacle, VC Bet | 0.2054 | 0.2031 | [0.2012, 0.2051] | [-0.0001, +0.0001] no gain shown |
| type:ARC | ARC of Bet365, Bet&Win, Interwetten, Pinnacle, VC Bet, William Hill | 0.2159 | 0.2157 | [0.2143, 0.2171] | [-0.0137, -0.0114] worse than the best single model |
| type:WSCDS | WSCDS of Pinnacle, VC Bet | 0.2054 | 0.2031 | [0.2012, 0.2051] | [-0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of Bet365, Bet&Win, Interwetten, Pinnacle, VC Bet, William Hill | 0.2159 | 0.2157 | [0.2143, 0.2171] | [-0.0136, -0.0114] worse than the best single model |
| type:WSCP | WSCP of Pinnacle, VC Bet | 0.2054 | 0.2031 | [0.2012, 0.2051] | [-0.0001, +0.0001] no gain shown |
| type:WRCP | WRCP of Bet365, Bet&Win, Interwetten, Pinnacle, VC Bet, William Hill | 0.2159 | 0.2157 | [0.2143, 0.2171] | [-0.0137, -0.0114] worse than the best single model |
| k2 | WSCDS of Pinnacle, VC Bet | 0.2054 | 0.2031 | [0.2012, 0.2051] | [-0.0000, +0.0000] no gain shown |
| k3 | WSCP of Bet365, Pinnacle, VC Bet | 0.2055 | 0.2032 | [0.2012, 0.2051] | [-0.0001, +0.0000] no gain shown |
| k4 | WSCP of Bet365, Bet&Win, Pinnacle, VC Bet | 0.2055 | 0.2032 | [0.2013, 0.2052] | [-0.0001, +0.0000] no gain shown |
| k5 | WSCP of Bet365, Bet&Win, Pinnacle, VC Bet, William Hill | 0.2055 | 0.2032 | [0.2012, 0.2052] | [-0.0002, +0.0000] no gain shown |
| k6 | WSCP of Bet365, Bet&Win, Interwetten, Pinnacle, VC Bet, William Hill | 0.2055 | 0.2032 | [0.2012, 0.2051] | [-0.0002, +0.0000] no gain shown |

## Every model

The ranked probability score of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| Bet365 |  | 0.2056 | 0.2171 | 0.2033 | 0.2173 | yes | A | 0.0 |
| Bet&Win |  | 0.2057 | 0.2172 | 0.2034 | 0.2174 | yes | B | 0.0 |
| Interwetten |  | 0.2059 | 0.2178 | 0.2033 | 0.2176 | yes | C | 0.0 |
| Pinnacle |  | 0.2054 | 0.2169 | 0.2031 | 0.2169 | yes | D | 0.0 |
| VC Bet |  | 0.2055 | 0.2172 | 0.2032 | 0.2171 | yes | E | 0.0 |
| William Hill |  | 0.2057 | 0.2172 | 0.2033 | 0.2167 | yes | F | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| log loss | Bet365, Bet&Win, Interwetten, Pinnacle, VC Bet, William Hill | Pinnacle (ASC): 0.9970 | WSCDS of Pinnacle+VC Bet: 0.9970 | [-0.0002, +0.0002] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | Bet365, Interwetten | 0.0227 | WSCDS | +0.0000 |
| AF | Bet365, William Hill | 0.0187 | WSCDS | +0.0000 |
| AB | Bet365, Bet&Win | 0.0177 | WSCDS | -0.0000 |
| CD | Interwetten, Pinnacle | 0.0148 | WSCP | -0.0000 |
| AE | Bet365, VC Bet | 0.0138 | WSCP | -0.0000 |
| DF | Pinnacle, William Hill | 0.0108 | WSCDS | -0.0000 |
| BD | Bet&Win, Pinnacle | 0.0102 | WSCDS | -0.0001 |
| CE | Interwetten, VC Bet | 0.0093 | WSCP | +0.0000 |
| AD | Bet365, Pinnacle | 0.0085 | WSCP | -0.0000 |
| CF | Interwetten, William Hill | 0.0060 | WSCP | +0.0000 |
| DE | Pinnacle, VC Bet | 0.0059 | WSCDS | +0.0000 |
| BC | Bet&Win, Interwetten | 0.0057 | WSCP | -0.0000 |
| EF | VC Bet, William Hill | 0.0056 | WSCP | -0.0000 |
| BE | Bet&Win, VC Bet | 0.0050 | WSCP | -0.0001 |
| BF | Bet&Win, William Hill | 0.0047 | WSCP | -0.0000 |

## Notes

- Every candidate, single or fused, gets the same last step: one exponent and one factor per class, fitted on the training seasons, that turn its scores into probabilities.
- The six bookmakers are close to copies of one another, so this is a case where CFA has little to work with.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

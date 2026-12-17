# TXT-11: Search: citations (SCIDOCS)

Run 2026-12-14 19:30 (0.91 min). 286,300 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 800 training and 200 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.0153; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 15 of 21; 7 candidates; kept (the best performers of the candidates): A = query likelihood, B = MiniLM, C = BGE, D = E5, E = GTE, F = re-ranker. The best single model (MiniLM) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **MiniLM** (score form): training 0.2219, test **0.1952**.
- CFA's choice (chosen on training): **WSCP of BCE** (MiniLM, BGE, GTE): training 0.2350, test **0.2029**.
- No skill on the test part (random scores): 0.0145.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0061, +0.0210]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.1952 (MiniLM), best combination 0.2149 (WSCP of BCEF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0125** (sd 0.0063); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.38, p = 0.007: **beat the best single model**.

On the test part, 116 of 342 combinations score better than the best single model, and 166 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 57 | 13 of 57 |
| Diversity strength | 12 of 57 | 18 of 57 |
| Performance | 34 of 57 | 13 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.1952 (MiniLM (ASC)) | mean 0.2123, range 0.1810 to 0.2457 |
| CFA's choice, test | 0.2029 (WSCP of MiniLM+BGE+GTE) | mean 0.2248, range 0.2029 to 0.2613 |
| CFA minus best single | +0.0077, 95% CI [-0.0061, +0.0210] | mean +0.0125, sd 0.0063, range +0.0031 to +0.0229 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.38, p = 0.007: beat the best single model |

Between splits the best single model's test mean NDCG@10 per group moved over 0.0647 and the difference over 0.0198 (one split's 95% interval is 0.0261 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | MiniLM (ASC): 0.1952 | yes | WSCP of MiniLM+BGE+GTE | 0.2029 | +0.0077 [-0.0061, +0.0210] | no gain shown | 15 of 21 | 34% |
| 1 | MiniLM (ASC): 0.2122 | yes | ASC of MiniLM+BGE+GTE | 0.2319 | +0.0197 [+0.0050, +0.0338] | beat the best single model | 15 of 21 | 33% |
| 2 | MiniLM (ASC): 0.2225 | yes | ASC of MiniLM+BGE+GTE | 0.2308 | +0.0083 [-0.0049, +0.0205] | no gain shown | 15 of 21 | 8% |
| 3 | MiniLM (ASC): 0.2457 | yes | ASC of MiniLM+BGE+GTE | 0.2613 | +0.0156 [+0.0019, +0.0305] | beat the best single model | 15 of 21 | 34% |
| 4 | MiniLM (ASC): 0.2185 | yes | WSCP of MiniLM+BGE+GTE | 0.2275 | +0.0090 [-0.0040, +0.0212] | no gain shown | 15 of 21 | 13% |
| 5 | MiniLM (ASC): 0.1974 | yes | WSCDS of MiniLM+GTE | 0.2110 | +0.0136 [+0.0019, +0.0250] | beat the best single model | 15 of 21 | 76% |
| 6 | MiniLM (ASC): 0.2098 | yes | WSCP of MiniLM+BGE+GTE | 0.2129 | +0.0031 [-0.0105, +0.0171] | no gain shown | 15 of 21 | 15% |
| 7 | MiniLM (ASC): 0.2105 | yes | WSCDS of MiniLM+GTE | 0.2301 | +0.0196 [+0.0085, +0.0309] | beat the best single model | 15 of 21 | 58% |
| 8 | GTE (ASC): 0.1810 | yes | WSCP of MiniLM+BGE+GTE | 0.2039 | +0.0229 [+0.0103, +0.0355] | beat the best single model | 15 of 21 | 70% |
| 9 | MiniLM (ASC): 0.2181 | yes | WSCP of MiniLM+BGE+GTE | 0.2290 | +0.0110 [-0.0020, +0.0243] | no gain shown | 15 of 21 | 18% |
| 10 | MiniLM (ASC): 0.2244 | yes | ASC of MiniLM+BGE+GTE | 0.2311 | +0.0067 [-0.0069, +0.0199] | no gain shown | 15 of 21 | 6% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.158 |
| BEIR / model cards, BGE | 0.205 |
| BEIR / model cards, E5 | 0.178 |
| BEIR / model cards, GTE | 0.214 |
| Reproduced here: BM25, all test queries (published 0.158) | 0.15 |
| Reproduced here: BGE, all test queries (published 0.205) | 0.205 |
| Reproduced here: E5, all test queries (published 0.178) | 0.177 |
| Reproduced here: GTE, all test queries (published 0.214) | 0.214 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.2073 |
| Reproduced here: reciprocal rank fusion of all seven | 0.2107 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.1985 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.2184 |
| Reproduced here: best single system, chosen on the other queries | 0.2135 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.2275 |
| Ours: best single, chosen on training (test part) | 0.1952 |
| Ours: CFA's choice, chosen on training (test part) | 0.2029 |
| Ours over 11 splits: best single, mean | 0.2123 |
| Ours over 11 splits: CFA's choice, mean | 0.2248 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of MiniLM | 0.2219 | 0.1952 | [0.1676, 0.2257] | - |
| cfa | WSCP of MiniLM, BGE, GTE | 0.2350 | 0.2029 | [0.1745, 0.2355] | [-0.0061, +0.0210] no gain shown |
| type:ASC | ASC of MiniLM, BGE, GTE | 0.2347 | 0.2043 | [0.1761, 0.2367] | [-0.0049, +0.0229] no gain shown |
| type:ARC | ARC of MiniLM, GTE | 0.2329 | 0.2010 | [0.1723, 0.2325] | [-0.0067, +0.0176] no gain shown |
| type:WSCDS | WSCDS of MiniLM, GTE | 0.2339 | 0.2043 | [0.1748, 0.2361] | [-0.0008, +0.0187] no gain shown |
| type:WRCDS | WRCDS of MiniLM, BGE, GTE | 0.2316 | 0.2014 | [0.1735, 0.2339] | [-0.0078, +0.0205] no gain shown |
| type:WSCP | WSCP of MiniLM, BGE, GTE | 0.2350 | 0.2029 | [0.1745, 0.2355] | [-0.0061, +0.0210] no gain shown |
| type:WRCP | WRCP of MiniLM, BGE, GTE | 0.2321 | 0.2010 | [0.1729, 0.2336] | [-0.0089, +0.0202] no gain shown |
| k2 | WSCP of MiniLM, GTE | 0.2340 | 0.2031 | [0.1742, 0.2350] | [-0.0020, +0.0177] no gain shown |
| k3 | WSCP of MiniLM, BGE, GTE | 0.2350 | 0.2029 | [0.1745, 0.2355] | [-0.0061, +0.0210] no gain shown |
| k4 | WSCP of query likelihood, MiniLM, BGE, GTE | 0.2303 | 0.2022 | [0.1748, 0.2336] | [-0.0072, +0.0208] no gain shown |
| k5 | WSCP of query likelihood, MiniLM, BGE, E5, GTE | 0.2279 | 0.2062 | [0.1788, 0.2380] | [-0.0043, +0.0252] no gain shown |
| k6 | WSCP of query likelihood, MiniLM, BGE, E5, GTE, re-ranker | 0.2220 | 0.2088 | [0.1808, 0.2411] | [-0.0034, +0.0306] no gain shown |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.1537 | 0.1537 | 0.1358 | 0.1358 | yes |  | 0.0 |
| query likelihood |  | 0.1546 | 0.1546 | 0.1296 | 0.1296 | yes | A | 0.0 |
| MiniLM |  | 0.2219 | 0.2219 | 0.1952 | 0.1952 | yes | B | 0.0 |
| BGE |  | 0.2109 | 0.2109 | 0.1822 | 0.1822 | yes | C | 0.0 |
| E5 |  | 0.1808 | 0.1808 | 0.1637 | 0.1637 | yes | D | 0.0 |
| GTE |  | 0.2204 | 0.2204 | 0.1874 | 0.1874 | yes | E | 0.0 |
| re-ranker |  | 0.1705 | 0.1705 | 0.1560 | 0.1560 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | BGE, re-ranker | 0.3779 | WRCDS | -0.0009 |
| EF | GTE, re-ranker | 0.3493 | WRCDS | +0.0089 |
| BF | MiniLM, re-ranker | 0.3220 | WRCDS | +0.0039 |
| DF | E5, re-ranker | 0.3156 | WSCP | +0.0072 |
| AC | query likelihood, BGE | 0.2517 | WSCP | -0.0075 |
| AE | query likelihood, GTE | 0.2232 | WSCP | -0.0087 |
| AB | query likelihood, MiniLM | 0.2017 | WSCP | -0.0105 |
| AD | query likelihood, E5 | 0.1942 | WSCP | -0.0040 |
| AF | query likelihood, re-ranker | 0.1929 | WSCP | -0.0064 |
| CD | BGE, E5 | 0.0957 | WSCDS | +0.0052 |
| BC | MiniLM, BGE | 0.0906 | WSCP | +0.0055 |
| DE | E5, GTE | 0.0827 | WSCP | +0.0091 |
| BD | MiniLM, E5 | 0.0800 | WSCP | +0.0061 |
| BE | MiniLM, GTE | 0.0729 | WSCP | +0.0079 |
| CE | BGE, GTE | 0.0647 | ASC | +0.0055 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.1501 | 0.158 |
| query likelihood | 0.1496 | - |
| MiniLM | 0.2166 | - |
| BGE | 0.2052 | 0.205 |
| E5 | 0.1774 | 0.178 |
| GTE | 0.2138 | 0.214 |
| re-ranker | 0.1676 | - |
| the plain sum of scaled scores of all seven | 0.2073 | - |
| reciprocal rank fusion of all seven | 0.2107 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.1985 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.2184 | - |
| best single system, chosen on the other queries | 0.2135 | - |
| **CFA's choice, chosen on the other queries** | **0.2275** | - |

CFA minus the best single: +0.0140, 95% interval [+0.0081, +0.0198]. CFA's choices: WSCP of MiniLM+BGE+GTE; WSCDS of MiniLM+GTE; WSCP of MiniLM+BGE+GTE; ASC of MiniLM+BGE+GTE; WSCP of MiniLM+BGE+GTE.

## Notes

- 1,000 test queries with 4.9 relevant documents on average, 25,657 documents; 286 documents scored per query (the 100 best of each system but the re-ranker). The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

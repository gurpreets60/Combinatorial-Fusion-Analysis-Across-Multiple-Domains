# TXT-11: Search: COVID-19 questions (TREC-COVID)

Run 2026-12-14 19:53 (0.02 min). 17,134 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 40 training and 10 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.3617; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 15 of 21; 7 candidates; kept (the best performers of the candidates): A = BM25, B = query likelihood, C = BGE, D = E5, E = GTE, F = re-ranker. The best single model (BGE) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **BGE** (score form): training 0.7697, test **0.7067**.
- CFA's choice (chosen on training): **ARC of ACEF** (BM25, BGE, GTE, re-ranker): training 0.8542, test **0.8544**.
- No skill on the test part (random scores): 0.3754.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0641, +0.2536]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7127 (E5), best combination 0.8803 (WRCP of BCEF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.1135** (sd 0.0576); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.37, p = 0.007: **beat the best single model**.

On the test part, 328 of 342 combinations score better than the best single model, and 337 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 53 of 57 | 56 of 57 |
| Diversity strength | 51 of 57 | 56 of 57 |
| Performance | 56 of 57 | 56 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7067 (BGE (ASC)) | mean 0.7312, range 0.5611 to 0.8224 |
| CFA's choice, test | 0.8544 (ARC of BM25+BGE+GTE+re-ranker) | mean 0.8447, range 0.7818 to 0.9197 |
| CFA minus best single | +0.1477, 95% CI [+0.0641, +0.2536] | mean +0.1135, sd 0.0576, range +0.0238 to +0.2382 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 8, no gain shown: 3, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.37, p = 0.007: beat the best single model |

Between splits the best single model's test mean NDCG@10 per group moved over 0.2612 and the difference over 0.2144 (one split's 95% interval is 0.1916 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | BGE (ASC): 0.7067 | yes | ARC of BM25+BGE+GTE+re-ranker | 0.8544 | +0.1477 [+0.0641, +0.2536] | beat the best single model | 15 of 21 | 96% |
| 1 | BGE (ASC): 0.7770 | yes | WRCDS of query likelihood+GTE+re-ranker | 0.8869 | +0.1099 [-0.0063, +0.2368] | no gain shown | 15 of 21 | 92% |
| 2 | BGE (ASC): 0.8224 | yes | WRCDS of BM25+query likelihood+BGE+GTE+re-ranker | 0.8906 | +0.0683 [+0.0171, +0.1191] | beat the best single model | 15 of 21 | 88% |
| 3 | E5 (ASC): 0.7972 | yes | WRCDS of BM25+query likelihood+BGE+GTE+re-ranker | 0.9197 | +0.1226 [+0.0419, +0.2305] | beat the best single model | 15 of 21 | 95% |
| 4 | E5 (ASC): 0.5611 | yes | ARC of BM25+BGE+GTE+re-ranker | 0.7993 | +0.2382 [+0.1570, +0.3390] | beat the best single model | 12 of 21 | 98% |
| 5 | BGE (ASC): 0.8029 | yes | WRCDS of BM25+query likelihood+BGE+GTE+re-ranker | 0.8931 | +0.0903 [+0.0389, +0.1566] | beat the best single model | 15 of 21 | 91% |
| 6 | BGE (ASC): 0.7236 | yes | WRCDS of query likelihood+BGE+GTE+re-ranker | 0.8030 | +0.0795 [-0.0130, +0.1969] | no gain shown | 15 of 21 | 88% |
| 7 | re-ranker (ASC): 0.6403 | yes | WRCP of query likelihood+BGE+GTE+re-ranker | 0.8159 | +0.1756 [+0.0180, +0.3207] | beat the best single model | 15 of 21 | 98% |
| 8 | BGE (ASC): 0.6931 | yes | WRCDS of BM25+query likelihood+BGE+GTE+re-ranker | 0.7818 | +0.0886 [+0.0301, +0.1497] | beat the best single model | 15 of 21 | 90% |
| 9 | BGE (ASC): 0.7504 | yes | WRCP of BM25+BGE+GTE+re-ranker | 0.8545 | +0.1041 [+0.0023, +0.2189] | beat the best single model | 11 of 21 | 94% |
| 10 | BGE (ASC): 0.7687 | yes | ARC of query likelihood+GTE+re-ranker | 0.7925 | +0.0238 [-0.0937, +0.1422] | no gain shown | 15 of 21 | 78% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.656 |
| BEIR / model cards, BGE | 0.759 |
| BEIR / model cards, E5 | 0.745 |
| BEIR / model cards, GTE | 0.665 |
| Reproduced here: BM25, all test queries (published 0.656) | 0.594 |
| Reproduced here: BGE, all test queries (published 0.759) | 0.757 |
| Reproduced here: E5, all test queries (published 0.745) | 0.745 |
| Reproduced here: GTE, all test queries (published 0.665) | 0.665 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.8415 |
| Reproduced here: reciprocal rank fusion of all seven | 0.8379 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.7084 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.6512 |
| Reproduced here: best single system, chosen on the other queries | 0.7197 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.8434 |
| Ours: best single, chosen on training (test part) | 0.7067 |
| Ours: CFA's choice, chosen on training (test part) | 0.8544 |
| Ours over 11 splits: best single, mean | 0.7312 |
| Ours over 11 splits: CFA's choice, mean | 0.8447 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of BGE | 0.7697 | 0.7067 | [0.5730, 0.8251] | - |
| cfa | ARC of BM25, BGE, GTE, re-ranker | 0.8542 | 0.8544 | [0.7445, 0.9520] | [+0.0641, +0.2536] beat the best single model |
| type:ASC | ASC of query likelihood, BGE, E5, GTE, re-ranker | 0.8480 | 0.8232 | [0.6990, 0.9375] | [+0.0367, +0.2159] beat the best single model |
| type:ARC | ARC of BM25, BGE, GTE, re-ranker | 0.8542 | 0.8544 | [0.7445, 0.9520] | [+0.0641, +0.2536] beat the best single model |
| type:WSCDS | WSCDS of BM25, BGE, GTE, re-ranker | 0.8439 | 0.8122 | [0.6595, 0.9313] | [+0.0226, +0.2064] beat the best single model |
| type:WRCDS | WRCDS of BM25, query likelihood, BGE, GTE | 0.8503 | 0.8352 | [0.7286, 0.9367] | [+0.0306, +0.2422] beat the best single model |
| type:WSCP | WSCP of BM25, BGE, E5, GTE, re-ranker | 0.8471 | 0.8071 | [0.6631, 0.9363] | [+0.0207, +0.2122] beat the best single model |
| type:WRCP | WRCP of BM25, BGE, GTE, re-ranker | 0.8517 | 0.8575 | [0.7513, 0.9525] | [+0.0664, +0.2555] beat the best single model |
| k2 | WRCDS of query likelihood, GTE | 0.8293 | 0.7681 | [0.6474, 0.8922] | [-0.0503, +0.1889] no gain shown |
| k3 | WRCDS of query likelihood, GTE, re-ranker | 0.8495 | 0.8602 | [0.7539, 0.9542] | [+0.0497, +0.2658] beat the best single model |
| k4 | ARC of BM25, BGE, GTE, re-ranker | 0.8542 | 0.8544 | [0.7445, 0.9520] | [+0.0641, +0.2536] beat the best single model |
| k5 | WRCDS of BM25, query likelihood, BGE, GTE, re-ranker | 0.8501 | 0.8725 | [0.7853, 0.9570] | [+0.0735, +0.2734] beat the best single model |
| k6 | WRCDS of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.8444 | 0.8579 | [0.7682, 0.9478] | [+0.0510, +0.2652] beat the best single model |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.6115 | 0.6115 | 0.5239 | 0.5239 | yes | A | 0.0 |
| query likelihood |  | 0.5796 | 0.5796 | 0.4613 | 0.4613 | yes | B | 0.0 |
| MiniLM |  | 0.4616 | 0.4616 | 0.5138 | 0.5138 | yes |  | 0.0 |
| BGE |  | 0.7697 | 0.7697 | 0.7067 | 0.7067 | yes | C | 0.0 |
| E5 |  | 0.7530 | 0.7530 | 0.7127 | 0.7127 | yes | D | 0.0 |
| GTE |  | 0.6626 | 0.6626 | 0.6741 | 0.6741 | yes | E | 0.0 |
| re-ranker |  | 0.7530 | 0.7530 | 0.6787 | 0.6787 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | query likelihood, BGE | 0.2823 | WRCDS | +0.0787 |
| BD | query likelihood, E5 | 0.2749 | WRCDS | +0.0690 |
| BF | query likelihood, re-ranker | 0.2690 | WRCDS | +0.0750 |
| BE | query likelihood, GTE | 0.2314 | WRCDS | +0.0939 |
| AC | BM25, BGE | 0.2280 | WRCDS | +0.0715 |
| AD | BM25, E5 | 0.2211 | ARC | +0.0811 |
| AF | BM25, re-ranker | 0.2059 | WSCP | +0.0710 |
| AE | BM25, GTE | 0.1865 | ARC | +0.1309 |
| EF | GTE, re-ranker | 0.1448 | WSCDS | +0.1083 |
| DF | E5, re-ranker | 0.1270 | ARC | +0.0702 |
| CF | BGE, re-ranker | 0.1204 | WSCDS | +0.0392 |
| CE | BGE, GTE | 0.0947 | WSCP | +0.0001 |
| AB | BM25, query likelihood | 0.0915 | ASC | +0.0034 |
| DE | E5, GTE | 0.0804 | ARC | +0.0369 |
| CD | BGE, E5 | 0.0598 | WSCDS | +0.0802 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.5940 | 0.656 |
| query likelihood | 0.5559 | - |
| MiniLM | 0.4720 | - |
| BGE | 0.7571 | 0.759 |
| E5 | 0.7449 | 0.745 |
| GTE | 0.6649 | 0.665 |
| re-ranker | 0.7382 | - |
| the plain sum of scaled scores of all seven | 0.8415 | - |
| reciprocal rank fusion of all seven | 0.8379 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.7084 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.6512 | - |
| best single system, chosen on the other queries | 0.7197 | - |
| **CFA's choice, chosen on the other queries** | **0.8434** | - |

CFA minus the best single: +0.1237, 95% interval [+0.0776, +0.1697]. CFA's choices: WRCDS of BM25+query likelihood+BGE+GTE+re-ranker; ARC of BM25+BGE+GTE+re-ranker; WRCDS of query likelihood+GTE+re-ranker; ARC of BM25+BGE+GTE+re-ranker; WRCDS of BM25+query likelihood+BGE+GTE+re-ranker.

## Notes

- 50 test queries with 493.5 relevant documents on average, 171,332 documents; 343 documents scored per query (the 100 best of each system but the re-ranker). The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

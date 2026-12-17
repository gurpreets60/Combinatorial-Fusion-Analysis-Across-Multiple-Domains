# TXT-11: Search: nutrition questions (NFCorpus)

Run 2026-12-14 19:53 (0.22 min). 105,806 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 258 training and 65 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.0362; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 15 of 21; 7 candidates; kept (the best performers of the candidates): A = BM25, B = MiniLM, C = BGE, D = E5, E = GTE, F = re-ranker. The best single model (GTE) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **GTE** (score form): training 0.3530, test **0.3289**.
- CFA's choice (chosen on training): **ASC of ABCEF** (BM25, MiniLM, BGE, GTE, re-ranker): training 0.3788, test **0.3840**.
- No skill on the test part (random scores): 0.0431.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0205, +0.0969]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.3484 (re-ranker), best combination 0.3881 (WSCP of ABCE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0324** (sd 0.0142); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.90, p = 0.003: **beat the best single model**.

On the test part, 326 of 342 combinations score better than the best single model, and 262 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 56 of 57 | 53 of 57 |
| Diversity strength | 56 of 57 | 53 of 57 |
| Performance | 56 of 57 | 52 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.3289 (GTE (ASC)) | mean 0.3688, range 0.3128 to 0.4690 |
| CFA's choice, test | 0.3840 (ASC of BM25+MiniLM+BGE+GTE+re-ranker) | mean 0.4012, range 0.3397 to 0.4927 |
| CFA minus best single | +0.0551, 95% CI [+0.0205, +0.0969] | mean +0.0324, sd 0.0142, range +0.0181 to +0.0585 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 8, no gain shown: 3, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.90, p = 0.003: beat the best single model |

Between splits the best single model's test mean NDCG@10 per group moved over 0.1562 and the difference over 0.0403 (one split's 95% interval is 0.0546 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | GTE (ASC): 0.3289 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.3840 | +0.0551 [+0.0205, +0.0969] | beat the best single model | 15 of 21 | 95% |
| 1 | re-ranker (ASC): 0.3788 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.4052 | +0.0264 [+0.0072, +0.0464] | beat the best single model | 15 of 21 | 70% |
| 2 | re-ranker (ASC): 0.3683 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.3864 | +0.0181 [-0.0049, +0.0474] | no gain shown | 15 of 21 | 66% |
| 3 | re-ranker (ASC): 0.4081 | yes | ASC of BM25+BGE+E5+GTE | 0.4546 | +0.0465 [+0.0111, +0.0897] | beat the best single model | 15 of 21 | 95% |
| 4 | re-ranker (ASC): 0.3771 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.4085 | +0.0314 [+0.0070, +0.0595] | beat the best single model | 15 of 21 | 93% |
| 5 | GTE (ASC): 0.3933 | yes | WSCP of BM25+BGE+E5+GTE | 0.4518 | +0.0585 [+0.0233, +0.0989] | beat the best single model | 15 of 21 | 99% |
| 6 | re-ranker (ASC): 0.3128 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.3397 | +0.0269 [+0.0089, +0.0477] | beat the best single model | 15 of 21 | 97% |
| 7 | re-ranker (ASC): 0.4690 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.4927 | +0.0237 [+0.0031, +0.0491] | beat the best single model | 15 of 21 | 50% |
| 8 | re-ranker (ASC): 0.3574 | yes | ASC of BM25+MiniLM+BGE+GTE+re-ranker | 0.3791 | +0.0217 [-0.0011, +0.0471] | no gain shown | 15 of 21 | 44% |
| 9 | re-ranker (ASC): 0.3222 | yes | WSCP of BM25+MiniLM+BGE+GTE+re-ranker | 0.3485 | +0.0263 [+0.0074, +0.0498] | beat the best single model | 15 of 21 | 93% |
| 10 | re-ranker (ASC): 0.3409 | yes | WSCDS of BM25+BGE+E5+GTE | 0.3625 | +0.0215 [-0.0036, +0.0475] | no gain shown | 15 of 21 | 59% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.325 |
| BEIR / model cards, BGE | 0.343 |
| BEIR / model cards, E5 | 0.324 |
| BEIR / model cards, GTE | 0.348 |
| Bruch et al., BM25, NDCG@100 | 0.268 |
| Bruch et al., MiniLM, NDCG@100 | 0.296 |
| Bruch et al., their weighted sum (0.8 on the encoder), NDCG@100 | 0.327 |
| Bruch et al., reciprocal rank fusion, NDCG@100 | 0.312 |
| Reproduced here: BM25, all test queries (published 0.325) | 0.321 |
| Reproduced here: BGE, all test queries (published 0.343) | 0.344 |
| Reproduced here: E5, all test queries (published 0.324) | 0.325 |
| Reproduced here: GTE, all test queries (published 0.348) | 0.348 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.3759 |
| Reproduced here: reciprocal rank fusion of all seven | 0.3695 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.3558 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.3499 |
| Reproduced here: best single system, chosen on the other queries | 0.346 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.3785 |
| Reproduced here: BM25, NDCG@100 (published 0.268) | 0.276 |
| Reproduced here: MiniLM, NDCG@100 (published 0.296) | 0.295 |
| Reproduced here: their weighted sum (0.8 on the encoder), NDCG@100 (published 0.327) | 0.33 |
| Reproduced here: reciprocal rank fusion, NDCG@100 (published 0.312) | 0.318 |
| Ours: best single, chosen on training (test part) | 0.3289 |
| Ours: CFA's choice, chosen on training (test part) | 0.3840 |
| Ours over 11 splits: best single, mean | 0.3688 |
| Ours over 11 splits: CFA's choice, mean | 0.4012 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of GTE | 0.3530 | 0.3289 | [0.2552, 0.4036] | - |
| cfa | ASC of BM25, MiniLM, BGE, GTE, re-ranker | 0.3788 | 0.3840 | [0.3034, 0.4658] | [+0.0205, +0.0969] beat the best single model |
| type:ASC | ASC of BM25, MiniLM, BGE, GTE, re-ranker | 0.3788 | 0.3840 | [0.3034, 0.4658] | [+0.0205, +0.0969] beat the best single model |
| type:ARC | ARC of BM25, BGE | 0.3637 | 0.3580 | [0.2765, 0.4377] | [-0.0146, +0.0770] no gain shown |
| type:WSCDS | WSCDS of BM25, MiniLM, BGE, GTE | 0.3775 | 0.3785 | [0.2981, 0.4595] | [+0.0114, +0.0929] beat the best single model |
| type:WRCDS | WRCDS of BM25, MiniLM, GTE | 0.3623 | 0.3496 | [0.2704, 0.4275] | [-0.0081, +0.0483] no gain shown |
| type:WSCP | WSCP of BM25, MiniLM, BGE, GTE, re-ranker | 0.3775 | 0.3840 | [0.3033, 0.4654] | [+0.0202, +0.0971] beat the best single model |
| type:WRCP | WRCP of BM25, BGE | 0.3641 | 0.3578 | [0.2766, 0.4349] | [-0.0168, +0.0764] no gain shown |
| k2 | WSCP of BM25, GTE | 0.3690 | 0.3653 | [0.2877, 0.4457] | [-0.0024, +0.0805] no gain shown |
| k3 | ASC of BM25, MiniLM, GTE | 0.3759 | 0.3768 | [0.2955, 0.4602] | [+0.0129, +0.0882] beat the best single model |
| k4 | WSCDS of BM25, MiniLM, BGE, GTE | 0.3775 | 0.3785 | [0.2981, 0.4595] | [+0.0114, +0.0929] beat the best single model |
| k5 | ASC of BM25, MiniLM, BGE, GTE, re-ranker | 0.3788 | 0.3840 | [0.3034, 0.4658] | [+0.0205, +0.0969] beat the best single model |
| k6 | WSCDS of BM25, MiniLM, BGE, E5, GTE, re-ranker | 0.3728 | 0.3734 | [0.2937, 0.4542] | [+0.0079, +0.0861] beat the best single model |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.3223 | 0.3223 | 0.3159 | 0.3159 | yes | A | 0.0 |
| query likelihood |  | 0.3141 | 0.3141 | 0.3135 | 0.3135 | yes |  | 0.0 |
| MiniLM |  | 0.3224 | 0.3224 | 0.2941 | 0.2941 | yes | B | 0.0 |
| BGE |  | 0.3432 | 0.3432 | 0.3463 | 0.3463 | yes | C | 0.0 |
| E5 |  | 0.3275 | 0.3275 | 0.3132 | 0.3132 | yes | D | 0.0 |
| GTE |  | 0.3530 | 0.3530 | 0.3289 | 0.3289 | yes | E | 0.0 |
| re-ranker |  | 0.3522 | 0.3522 | 0.3484 | 0.3484 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | BM25, BGE | 0.4148 | WSCP | +0.0215 |
| CF | BGE, re-ranker | 0.3839 | WSCP | +0.0184 |
| AD | BM25, E5 | 0.3777 | ASC | +0.0411 |
| AE | BM25, GTE | 0.3713 | WSCP | +0.0363 |
| AB | BM25, MiniLM | 0.3665 | ASC | +0.0494 |
| DF | E5, re-ranker | 0.3456 | WSCDS | +0.0056 |
| BF | MiniLM, re-ranker | 0.3388 | WSCP | +0.0070 |
| EF | GTE, re-ranker | 0.3381 | WSCP | +0.0160 |
| AF | BM25, re-ranker | 0.1645 | ASC | -0.0034 |
| BC | MiniLM, BGE | 0.0869 | WSCDS | -0.0060 |
| CE | BGE, GTE | 0.0785 | WSCP | +0.0062 |
| CD | BGE, E5 | 0.0770 | WSCDS | +0.0042 |
| BD | MiniLM, E5 | 0.0723 | WSCP | +0.0128 |
| BE | MiniLM, GTE | 0.0715 | WSCP | +0.0023 |
| DE | E5, GTE | 0.0650 | WSCP | +0.0189 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.3210 | 0.325 |
| query likelihood | 0.3140 | - |
| MiniLM | 0.3167 | - |
| BGE | 0.3438 | 0.343 |
| E5 | 0.3247 | 0.324 |
| GTE | 0.3481 | 0.348 |
| re-ranker | 0.3514 | - |
| the plain sum of scaled scores of all seven | 0.3759 | - |
| reciprocal rank fusion of all seven | 0.3695 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.3558 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.3499 | - |
| best single system, chosen on the other queries | 0.3460 | - |
| **CFA's choice, chosen on the other queries** | **0.3785** | - |

CFA minus the best single: +0.0324, 95% interval [+0.0211, +0.0448]. CFA's choices: ASC of BM25+MiniLM+BGE+GTE+re-ranker; ASC of BM25+MiniLM+BGE+GTE+re-ranker; ASC of BM25+MiniLM+BGE+GTE+re-ranker; WSCP of query likelihood+BGE+GTE; ASC of BM25+MiniLM+BGE+GTE+re-ranker.

## Notes

- 323 test queries with 38.2 relevant documents on average, 3,633 documents; 328 documents scored per query (the 100 best of each system but the re-ranker). The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

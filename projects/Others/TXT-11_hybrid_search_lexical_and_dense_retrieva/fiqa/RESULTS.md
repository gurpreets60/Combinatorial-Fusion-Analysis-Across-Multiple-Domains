# TXT-11: Search: financial questions (FiQA)

Run 2026-12-14 19:19 (0.66 min). 209,727 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 518 training and 130 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.0120; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 5 of 21; 6 candidates; kept (the candidates): A = query likelihood, B = MiniLM, C = BGE, D = E5, E = GTE, F = re-ranker. The best single model (BGE) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **BGE** (score form): training 0.3963, test **0.4267**.
- CFA's choice (chosen on training): **WSCP of ABCD** (query likelihood, MiniLM, BGE, E5): training 0.4514, test **0.4713**.
- No skill on the test part (random scores): 0.0177.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0165, +0.0717]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.4267 (BGE), best combination 0.4808 (WSCP of BDEF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0500** (sd 0.0150); corrected resampled t-test (Nadeau & Bengio 2003): t = 5.72, p < 0.001: **beat the best single model**.

On the test part, 251 of 342 combinations score better than the best single model, and 271 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 52 of 57 | 35 of 57 |
| Diversity strength | 48 of 57 | 36 of 57 |
| Performance | 53 of 57 | 27 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.4267 (BGE (ASC)) | mean 0.3968, range 0.3548 to 0.4267 |
| CFA's choice, test | 0.4713 (WSCP of query likelihood+MiniLM+BGE+E5) | mean 0.4468, range 0.4015 to 0.4745 |
| CFA minus best single | +0.0446, 95% CI [+0.0165, +0.0717] | mean +0.0500, sd 0.0150, range +0.0251 to +0.0687 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 10, no gain shown: 1, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 5.72, p < 0.001: beat the best single model |

Between splits the best single model's test mean NDCG@10 per group moved over 0.0719 and the difference over 0.0436 (one split's 95% interval is 0.0580 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | BGE (ASC): 0.4267 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4713 | +0.0446 [+0.0165, +0.0717] | beat the best single model | 5 of 21 | 73% |
| 1 | BGE (ASC): 0.3883 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4447 | +0.0564 [+0.0264, +0.0904] | beat the best single model | 5 of 21 | 75% |
| 2 | BGE (ASC): 0.4144 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4451 | +0.0307 [+0.0047, +0.0576] | beat the best single model | 5 of 21 | 32% |
| 3 | BGE (ASC): 0.4093 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4745 | +0.0651 [+0.0393, +0.0925] | beat the best single model | 5 of 21 | 79% |
| 4 | BGE (ASC): 0.3841 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4436 | +0.0595 [+0.0306, +0.0922] | beat the best single model | 5 of 21 | 70% |
| 5 | BGE (ASC): 0.3864 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4115 | +0.0251 [-0.0003, +0.0509] | no gain shown | 5 of 21 | 55% |
| 6 | BGE (ASC): 0.3936 | yes | WSCP of query likelihood+MiniLM+BGE+E5+GTE | 0.4623 | +0.0687 [+0.0380, +0.1009] | beat the best single model | 5 of 21 | 86% |
| 7 | BGE (ASC): 0.4067 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4452 | +0.0385 [+0.0125, +0.0654] | beat the best single model | 5 of 21 | 58% |
| 8 | BGE (ASC): 0.4095 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4557 | +0.0462 [+0.0178, +0.0799] | beat the best single model | 5 of 21 | 68% |
| 9 | BGE (ASC): 0.3907 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4595 | +0.0687 [+0.0383, +0.1000] | beat the best single model | 5 of 21 | 80% |
| 10 | BGE (ASC): 0.3548 | yes | WSCP of query likelihood+MiniLM+BGE+E5 | 0.4015 | +0.0467 [+0.0171, +0.0773] | beat the best single model | 5 of 21 | 61% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.236 |
| BEIR / model cards, BGE | 0.403 |
| BEIR / model cards, E5 | 0.374 |
| BEIR / model cards, GTE | 0.394 |
| Bruch et al., BM25, NDCG@1000 | 0.315 |
| Bruch et al., MiniLM, NDCG@1000 | 0.467 |
| Bruch et al., their weighted sum (0.8 on the encoder), NDCG@1000 | 0.496 |
| Bruch et al., reciprocal rank fusion, NDCG@1000 | 0.464 |
| Reproduced here: BM25, all test queries (published 0.236) | 0.237 |
| Reproduced here: BGE, all test queries (published 0.403) | 0.402 |
| Reproduced here: E5, all test queries (published 0.374) | 0.374 |
| Reproduced here: GTE, all test queries (published 0.394) | 0.394 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.4371 |
| Reproduced here: reciprocal rank fusion of all seven | 0.4277 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.3781 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.4107 |
| Reproduced here: best single system, chosen on the other queries | 0.4024 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.455 |
| Reproduced here: BM25, NDCG@1000 (published 0.315) | 0.332 |
| Reproduced here: MiniLM, NDCG@1000 (published 0.467) | 0.473 |
| Reproduced here: their weighted sum (0.8 on the encoder), NDCG@1000 (published 0.496) | 0.502 |
| Reproduced here: reciprocal rank fusion, NDCG@1000 (published 0.464) | 0.475 |
| Ours: best single, chosen on training (test part) | 0.4267 |
| Ours: CFA's choice, chosen on training (test part) | 0.4713 |
| Ours over 11 splits: best single, mean | 0.3968 |
| Ours over 11 splits: CFA's choice, mean | 0.4468 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of BGE | 0.3963 | 0.4267 | [0.3645, 0.4891] | - |
| cfa | WSCP of query likelihood, MiniLM, BGE, E5 | 0.4514 | 0.4713 | [0.4081, 0.5354] | [+0.0165, +0.0717] beat the best single model |
| type:ASC | ASC of query likelihood, MiniLM, BGE, E5, GTE | 0.4473 | 0.4757 | [0.4130, 0.5376] | [+0.0214, +0.0770] beat the best single model |
| type:ARC | ARC of MiniLM, BGE, E5, GTE, re-ranker | 0.4222 | 0.4565 | [0.3924, 0.5203] | [+0.0014, +0.0603] beat the best single model |
| type:WSCDS | WSCDS of query likelihood, MiniLM, BGE, E5, GTE | 0.4384 | 0.4629 | [0.3997, 0.5239] | [+0.0062, +0.0649] beat the best single model |
| type:WRCDS | WRCDS of MiniLM, BGE, E5, re-ranker | 0.4230 | 0.4496 | [0.3827, 0.5135] | [-0.0076, +0.0519] no gain shown |
| type:WSCP | WSCP of query likelihood, MiniLM, BGE, E5 | 0.4514 | 0.4713 | [0.4081, 0.5354] | [+0.0165, +0.0717] beat the best single model |
| type:WRCP | WRCP of MiniLM, BGE, E5, GTE, re-ranker | 0.4208 | 0.4568 | [0.3927, 0.5205] | [+0.0019, +0.0610] beat the best single model |
| k2 | ASC of MiniLM, E5 | 0.4209 | 0.4458 | [0.3836, 0.5125] | [-0.0188, +0.0565] no gain shown |
| k3 | WSCP of query likelihood, MiniLM, E5 | 0.4393 | 0.4635 | [0.4010, 0.5244] | [+0.0020, +0.0676] beat the best single model |
| k4 | WSCP of query likelihood, MiniLM, BGE, E5 | 0.4514 | 0.4713 | [0.4081, 0.5354] | [+0.0165, +0.0717] beat the best single model |
| k5 | WSCP of query likelihood, MiniLM, BGE, E5, GTE | 0.4475 | 0.4779 | [0.4149, 0.5420] | [+0.0243, +0.0784] beat the best single model |
| k6 | WSCP of query likelihood, MiniLM, BGE, E5, GTE, re-ranker | 0.4419 | 0.4752 | [0.4128, 0.5370] | [+0.0192, +0.0747] beat the best single model |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.2306 | 0.2306 | 0.2621 | 0.2621 | yes |  | 0.0 |
| query likelihood |  | 0.2244 | 0.2244 | 0.2379 | 0.2379 | yes | A | 0.0 |
| MiniLM |  | 0.3627 | 0.3627 | 0.3924 | 0.3924 | yes | B | 0.0 |
| BGE |  | 0.3963 | 0.3963 | 0.4267 | 0.4267 | yes | C | 0.0 |
| E5 |  | 0.3698 | 0.3698 | 0.3929 | 0.3929 | yes | D | 0.0 |
| GTE |  | 0.3867 | 0.3867 | 0.4237 | 0.4237 | yes | E | 0.0 |
| re-ranker |  | 0.3582 | 0.3582 | 0.3927 | 0.3927 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | BGE, re-ranker | 0.3401 | WSCP | +0.0199 |
| EF | GTE, re-ranker | 0.3274 | WSCP | +0.0209 |
| DF | E5, re-ranker | 0.3266 | WSCP | +0.0569 |
| BF | MiniLM, re-ranker | 0.2920 | WSCP | +0.0415 |
| AC | query likelihood, BGE | 0.2298 | WSCP | -0.0078 |
| AE | query likelihood, GTE | 0.2191 | WSCP | -0.0084 |
| AD | query likelihood, E5 | 0.2132 | WSCP | +0.0409 |
| AB | query likelihood, MiniLM | 0.1901 | WSCP | +0.0192 |
| AF | query likelihood, re-ranker | 0.1877 | WSCP | -0.0014 |
| BC | MiniLM, BGE | 0.0920 | WSCDS | +0.0183 |
| BD | MiniLM, E5 | 0.0892 | ASC | +0.0529 |
| CD | BGE, E5 | 0.0792 | WSCP | +0.0233 |
| BE | MiniLM, GTE | 0.0779 | WSCP | +0.0143 |
| DE | E5, GTE | 0.0716 | WSCP | +0.0382 |
| CE | BGE, GTE | 0.0550 | WSCDS | +0.0160 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.2369 | 0.236 |
| query likelihood | 0.2271 | - |
| MiniLM | 0.3687 | - |
| BGE | 0.4024 | 0.403 |
| E5 | 0.3745 | 0.374 |
| GTE | 0.3941 | 0.394 |
| re-ranker | 0.3652 | - |
| the plain sum of scaled scores of all seven | 0.4371 | - |
| reciprocal rank fusion of all seven | 0.4277 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.3781 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.4107 | - |
| best single system, chosen on the other queries | 0.4024 | - |
| **CFA's choice, chosen on the other queries** | **0.4550** | - |

CFA minus the best single: +0.0526, 95% interval [+0.0391, +0.0675]. CFA's choices: WSCP of query likelihood+MiniLM+BGE+E5; WSCP of query likelihood+MiniLM+BGE+E5; WSCP of query likelihood+MiniLM+BGE+E5; WSCP of query likelihood+MiniLM+BGE+E5; WSCP of query likelihood+MiniLM+BGE+E5.

## Notes

- 648 test queries with 2.6 relevant documents on average, 57,638 documents; 324 documents scored per query (the 100 best of each system but the re-ranker). The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

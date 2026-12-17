# TXT-11: Search: scientific claims (SciFact)

Run 2026-12-14 19:53 (0.12 min). 87,196 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 240 training and 60 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.0123; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 15 of 21; 7 candidates; kept (the best performers of the candidates): A = BM25, B = query likelihood, C = BGE, D = E5, E = GTE, F = re-ranker. The best single model (GTE) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **GTE** (score form): training 0.7207, test **0.7514**.
- CFA's choice (chosen on training): **WSCP of ABCDEF** (BM25, query likelihood, BGE, E5, GTE, re-ranker): training 0.7489, test **0.7948**.
- No skill on the test part (random scores): 0.0263.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0035, +0.1024]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7706 (BGE), best combination 0.8093 (WSCP of ACE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0241** (sd 0.0283); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.46, p = 0.175: **no gain shown**.

On the test part, 331 of 342 combinations score better than the best single model, and 324 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 56 of 57 | 55 of 57 |
| Diversity strength | 56 of 57 | 54 of 57 |
| Performance | 56 of 57 | 54 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7514 (GTE (ASC)) | mean 0.7179, range 0.6549 to 0.8070 |
| CFA's choice, test | 0.7948 (WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker) | mean 0.7420, range 0.6992 to 0.7948 |
| CFA minus best single | +0.0434, 95% CI [-0.0035, +0.1024] | mean +0.0241, sd 0.0283, range -0.0331 to +0.0558 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.46, p = 0.175: no gain shown |

Between splits the best single model's test mean NDCG@10 per group moved over 0.1521 and the difference over 0.0889 (one split's 95% interval is 0.1104 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | GTE (ASC): 0.7514 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7948 | +0.0434 [-0.0035, +0.1024] | no gain shown | 15 of 21 | 97% |
| 1 | GTE (ASC): 0.7028 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.6992 | -0.0037 [-0.0511, +0.0399] | no gain shown | 15 of 21 | 6% |
| 2 | GTE (ASC): 0.8070 | yes | WSCDS of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7739 | -0.0331 [-0.0907, +0.0259] | no gain shown | 15 of 21 | 2% |
| 3 | GTE (ASC): 0.6802 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7360 | +0.0558 [-0.0051, +0.1185] | no gain shown | 15 of 21 | 88% |
| 4 | GTE (ASC): 0.7156 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7665 | +0.0509 [-0.0123, +0.1153] | no gain shown | 15 of 21 | 82% |
| 5 | GTE (ASC): 0.7107 | yes | ARC of BM25+BGE+E5+GTE | 0.7598 | +0.0491 [-0.0084, +0.1101] | no gain shown | 15 of 21 | 99% |
| 6 | GTE (ASC): 0.7627 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7797 | +0.0170 [-0.0293, +0.0694] | no gain shown | 15 of 21 | 77% |
| 7 | GTE (ASC): 0.7118 | yes | WSCDS of query likelihood+BGE+E5+GTE | 0.7262 | +0.0144 [-0.0276, +0.0563] | no gain shown | 15 of 21 | 63% |
| 8 | GTE (ASC): 0.6549 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7018 | +0.0468 [-0.0114, +0.1157] | no gain shown | 15 of 21 | 89% |
| 9 | GTE (ASC): 0.7074 | yes | ASC of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7071 | -0.0002 [-0.0486, +0.0489] | no gain shown | 15 of 21 | 10% |
| 10 | GTE (ASC): 0.6921 | yes | WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker | 0.7173 | +0.0252 [-0.0357, +0.0884] | no gain shown | 15 of 21 | 80% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.665 |
| BEIR / model cards, BGE | 0.713 |
| BEIR / model cards, E5 | 0.689 |
| BEIR / model cards, GTE | 0.727 |
| Bruch et al., BM25, NDCG@100 | 0.698 |
| Bruch et al., MiniLM, NDCG@100 | 0.681 |
| Bruch et al., their weighted sum (0.8 on the encoder), NDCG@100 | 0.753 |
| Bruch et al., reciprocal rank fusion, NDCG@100 | 0.73 |
| Reproduced here: BM25, all test queries (published 0.665) | 0.677 |
| Reproduced here: BGE, all test queries (published 0.713) | 0.713 |
| Reproduced here: E5, all test queries (published 0.689) | 0.687 |
| Reproduced here: GTE, all test queries (published 0.727) | 0.727 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.7565 |
| Reproduced here: reciprocal rank fusion of all seven | 0.7428 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.7186 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.7057 |
| Reproduced here: best single system, chosen on the other queries | 0.7269 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.7444 |
| Reproduced here: BM25, NDCG@100 (published 0.698) | 0.705 |
| Reproduced here: MiniLM, NDCG@100 (published 0.681) | 0.678 |
| Reproduced here: their weighted sum (0.8 on the encoder), NDCG@100 (published 0.753) | 0.754 |
| Reproduced here: reciprocal rank fusion, NDCG@100 (published 0.73) | 0.738 |
| Ours: best single, chosen on training (test part) | 0.7514 |
| Ours: CFA's choice, chosen on training (test part) | 0.7948 |
| Ours over 11 splits: best single, mean | 0.7179 |
| Ours over 11 splits: CFA's choice, mean | 0.7420 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of GTE | 0.7207 | 0.7514 | [0.6664, 0.8306] | - |
| cfa | WSCP of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.7489 | 0.7948 | [0.7130, 0.8676] | [-0.0035, +0.1024] no gain shown |
| type:ASC | ASC of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.7488 | 0.7943 | [0.7119, 0.8673] | [-0.0046, +0.1017] no gain shown |
| type:ARC | ARC of BM25, BGE, E5, GTE | 0.7397 | 0.7944 | [0.7123, 0.8707] | [+0.0039, +0.0856] beat the best single model |
| type:WSCDS | WSCDS of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.7465 | 0.7943 | [0.7119, 0.8673] | [-0.0046, +0.1017] no gain shown |
| type:WRCDS | WRCDS of BM25, BGE, E5, GTE | 0.7373 | 0.7922 | [0.7082, 0.8685] | [+0.0003, +0.0831] beat the best single model |
| type:WSCP | WSCP of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.7489 | 0.7948 | [0.7130, 0.8676] | [-0.0035, +0.1024] no gain shown |
| type:WRCP | WRCP of BM25, BGE, E5, GTE | 0.7378 | 0.7953 | [0.7132, 0.8717] | [+0.0050, +0.0869] beat the best single model |
| k2 | WSCP of query likelihood, GTE | 0.7420 | 0.7895 | [0.7057, 0.8673] | [-0.0113, +0.0991] no gain shown |
| k3 | WSCP of BM25, E5, GTE | 0.7457 | 0.7803 | [0.6944, 0.8532] | [-0.0123, +0.0808] no gain shown |
| k4 | WSCP of query likelihood, BGE, GTE, re-ranker | 0.7457 | 0.8021 | [0.7215, 0.8731] | [+0.0051, +0.1083] beat the best single model |
| k5 | ASC of query likelihood, BGE, E5, GTE, re-ranker | 0.7434 | 0.7970 | [0.7119, 0.8699] | [-0.0002, +0.1027] no gain shown |
| k6 | WSCP of BM25, query likelihood, BGE, E5, GTE, re-ranker | 0.7489 | 0.7948 | [0.7130, 0.8676] | [-0.0035, +0.1024] no gain shown |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.6676 | 0.6676 | 0.7129 | 0.7129 | yes | A | 0.0 |
| query likelihood |  | 0.6657 | 0.6657 | 0.7078 | 0.7078 | yes | B | 0.0 |
| MiniLM |  | 0.6415 | 0.6415 | 0.6655 | 0.6655 | yes |  | 0.0 |
| BGE |  | 0.6984 | 0.6984 | 0.7706 | 0.7706 | yes | C | 0.0 |
| E5 |  | 0.6855 | 0.6855 | 0.6954 | 0.6954 | yes | D | 0.0 |
| GTE |  | 0.7207 | 0.7207 | 0.7514 | 0.7514 | yes | E | 0.0 |
| re-ranker |  | 0.6709 | 0.6709 | 0.7532 | 0.7532 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | BGE, re-ranker | 0.3098 | WSCP | +0.0161 |
| DF | E5, re-ranker | 0.3038 | WRCDS | +0.0078 |
| EF | GTE, re-ranker | 0.2905 | ASC | +0.0439 |
| AC | BM25, BGE | 0.2840 | ASC | +0.0173 |
| AD | BM25, E5 | 0.2787 | WSCP | +0.0412 |
| AE | BM25, GTE | 0.2663 | WSCP | +0.0369 |
| BC | query likelihood, BGE | 0.2649 | WSCDS | +0.0001 |
| BD | query likelihood, E5 | 0.2611 | WSCDS | +0.0505 |
| BE | query likelihood, GTE | 0.2476 | WSCP | +0.0381 |
| BF | query likelihood, re-ranker | 0.1245 | WSCDS | +0.0105 |
| AF | BM25, re-ranker | 0.1115 | WSCDS | +0.0178 |
| DE | E5, GTE | 0.0800 | WSCP | +0.0249 |
| CD | BGE, E5 | 0.0676 | WRCDS | -0.0267 |
| CE | BGE, GTE | 0.0657 | ASC | +0.0105 |
| AB | BM25, query likelihood | 0.0555 | WSCDS | +0.0049 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.6767 | 0.665 |
| query likelihood | 0.6741 | - |
| MiniLM | 0.6463 | - |
| BGE | 0.7129 | 0.713 |
| E5 | 0.6875 | 0.689 |
| GTE | 0.7269 | 0.727 |
| re-ranker | 0.6874 | - |
| the plain sum of scaled scores of all seven | 0.7565 | - |
| reciprocal rank fusion of all seven | 0.7428 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.7186 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.7057 | - |
| best single system, chosen on the other queries | 0.7269 | - |
| **CFA's choice, chosen on the other queries** | **0.7444** | - |

CFA minus the best single: +0.0176, 95% interval [-0.0049, +0.0421]. CFA's choices: WSCP of query likelihood+GTE; WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker; WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker; WSCP of BM25+BGE+GTE+re-ranker; WSCP of BM25+query likelihood+BGE+E5+GTE+re-ranker.

## Notes

- 300 test queries with 1.1 relevant documents on average, 5,183 documents; 291 documents scored per query (the 100 best of each system but the re-ranker). The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

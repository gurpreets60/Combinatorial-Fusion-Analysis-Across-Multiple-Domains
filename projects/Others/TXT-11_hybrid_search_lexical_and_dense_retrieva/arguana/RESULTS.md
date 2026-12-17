# TXT-11: Search: counter-arguments (ArguAna)

Run 2026-12-14 19:08 (1.02 min). 389,100 rows. Measure: mean NDCG@10 per group (higher is better). 7 ready-made scoring systems.

Paper to compare with: Bruch S., Gai S., Ingber A. (2023). An analysis of fusion functions for hybrid retrieval. ACM Transactions on Information Systems 42(1); Thakur N. et al. (2021). BEIR: a heterogeneous benchmark for zero-shot evaluation of information retrieval models. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 1,124 training and 282 test queries; none is divided.
2. **Score.** Two word-count scorers, four small text encoders and a re-ranker, all ready-made. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the queries, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.0221; 7 of 7 models beat it. Cognitive diversity of the 21 pairs, sorted: the knee is at pair 15 of 21; 7 candidates; kept (the best performers of the candidates): A = BM25, B = query likelihood, C = MiniLM, D = BGE, E = E5, F = GTE. The best single model (BGE) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the queries). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **BGE** (score form): training 0.6087, test **0.5962**.
- CFA's choice (chosen on training): **WSCP of CD** (MiniLM, BGE): training 0.6057, test **0.5883**.
- No skill on the test part (random scores): 0.0112.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0278, +0.0124]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5962 (BGE), best combination 0.5883 (WSCP of CD).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0026** (sd 0.0080); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.54, p = 0.599: **no gain shown**.

On the test part, 0 of 342 combinations score better than the best single model, and 64 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5962 (BGE (ASC)) | mean 0.6102, range 0.5708 to 0.6369 |
| CFA's choice, test | 0.5883 (WSCP of MiniLM+BGE) | mean 0.6076, range 0.5700 to 0.6331 |
| CFA minus best single | -0.0079, 95% CI [-0.0278, +0.0124] | mean -0.0026, sd 0.0080, range -0.0171 to +0.0111 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.54, p = 0.599: no gain shown |

Between splits the best single model's test mean NDCG@10 per group moved over 0.0661 and the difference over 0.0282 (one split's 95% interval is 0.0446 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | BGE (ASC): 0.5962 | yes | WSCP of MiniLM+BGE | 0.5883 | -0.0079 [-0.0278, +0.0124] | no gain shown | 15 of 21 | 0% |
| 1 | BGE (ASC): 0.5708 | yes | WSCP of MiniLM+BGE | 0.5700 | -0.0007 [-0.0218, +0.0218] | no gain shown | 15 of 21 | 3% |
| 2 | BGE (ASC): 0.6280 | yes | WSCP of MiniLM+BGE | 0.6220 | -0.0061 [-0.0301, +0.0184] | no gain shown | 15 of 21 | 0% |
| 3 | BGE (ASC): 0.6229 | yes | WSCP of MiniLM+BGE | 0.6142 | -0.0086 [-0.0311, +0.0147] | no gain shown | 15 of 21 | 0% |
| 4 | BGE (ASC): 0.6051 | yes | WSCP of MiniLM+BGE | 0.6026 | -0.0025 [-0.0276, +0.0240] | no gain shown | 15 of 21 | 0% |
| 5 | BGE (ASC): 0.6220 | yes | WSCP of MiniLM+BGE | 0.6331 | +0.0111 [-0.0101, +0.0312] | no gain shown | 15 of 21 | 3% |
| 6 | BGE (ASC): 0.6065 | yes | WSCP of MiniLM+BGE | 0.6117 | +0.0052 [-0.0171, +0.0262] | no gain shown | 15 of 21 | 4% |
| 7 | BGE (ASC): 0.5911 | yes | WSCP of MiniLM+BGE | 0.5962 | +0.0051 [-0.0172, +0.0286] | no gain shown | 15 of 21 | 2% |
| 8 | BGE (ASC): 0.6244 | yes | WSCP of MiniLM+BGE | 0.6260 | +0.0016 [-0.0203, +0.0228] | no gain shown | 15 of 21 | 1% |
| 9 | BGE (ASC): 0.6369 | yes | WSCP of MiniLM+BGE | 0.6198 | -0.0171 [-0.0390, +0.0068] | no gain shown | 15 of 21 | 0% |
| 10 | BGE (ASC): 0.6082 | yes | WSCP of MiniLM+BGE | 0.6001 | -0.0081 [-0.0301, +0.0113] | no gain shown | 15 of 21 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| BEIR / model cards, BM25 | 0.315 |
| BEIR / model cards, BGE | 0.596 |
| BEIR / model cards, E5 | 0.417 |
| BEIR / model cards, GTE | 0.554 |
| Reproduced here: BM25, all test queries (published 0.315) | 0.403 |
| Reproduced here: BGE, all test queries (published 0.596) | 0.606 |
| Reproduced here: E5, all test queries (published 0.417) | 0.419 |
| Reproduced here: GTE, all test queries (published 0.554) | 0.557 |
| Reproduced here: the plain sum of scaled scores of all seven | 0.5594 |
| Reproduced here: reciprocal rank fusion of all seven | 0.557 |
| Reproduced here: BM25 + MiniLM, reciprocal rank fusion | 0.4996 |
| Reproduced here: BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.5193 |
| Reproduced here: best single system, chosen on the other queries | 0.6062 |
| Reproduced here: CFA's choice, chosen on the other queries | 0.6022 |
| Ours: best single, chosen on training (test part) | 0.5962 |
| Ours: CFA's choice, chosen on training (test part) | 0.5883 |
| Ours over 11 splits: best single, mean | 0.6102 |
| Ours over 11 splits: CFA's choice, mean | 0.6076 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of BGE | 0.6087 | 0.5962 | [0.5525, 0.6349] | - |
| cfa | WSCP of MiniLM, BGE | 0.6057 | 0.5883 | [0.5466, 0.6262] | [-0.0278, +0.0124] no gain shown |
| type:ASC | ASC of MiniLM, BGE | 0.6030 | 0.5824 | [0.5402, 0.6218] | [-0.0364, +0.0076] no gain shown |
| type:ARC | ARC of BGE, GTE | 0.6012 | 0.5781 | [0.5364, 0.6157] | [-0.0349, +0.0004] no gain shown |
| type:WSCDS | WSCDS of MiniLM, BGE | 0.6035 | 0.5853 | [0.5433, 0.6236] | [-0.0328, +0.0100] no gain shown |
| type:WRCDS | WRCDS of query likelihood, MiniLM, BGE, GTE | 0.5959 | 0.5728 | [0.5336, 0.6067] | [-0.0509, +0.0035] no gain shown |
| type:WSCP | WSCP of MiniLM, BGE | 0.6057 | 0.5883 | [0.5466, 0.6262] | [-0.0278, +0.0124] no gain shown |
| type:WRCP | WRCP of MiniLM, BGE, GTE | 0.5894 | 0.5566 | [0.5162, 0.5917] | [-0.0647, -0.0156] worse than the best single model |
| k2 | WSCP of MiniLM, BGE | 0.6057 | 0.5883 | [0.5466, 0.6262] | [-0.0278, +0.0124] no gain shown |
| k3 | WSCP of MiniLM, BGE, GTE | 0.6017 | 0.5798 | [0.5380, 0.6154] | [-0.0365, +0.0040] no gain shown |
| k4 | WSCP of query likelihood, MiniLM, BGE, GTE | 0.5996 | 0.5840 | [0.5428, 0.6217] | [-0.0410, +0.0142] no gain shown |
| k5 | WSCP of query likelihood, MiniLM, BGE, E5, GTE | 0.6003 | 0.5748 | [0.5348, 0.6118] | [-0.0468, +0.0046] no gain shown |
| k6 | WSCP of BM25, query likelihood, MiniLM, BGE, E5, GTE | 0.5803 | 0.5650 | [0.5277, 0.6025] | [-0.0606, +0.0008] no gain shown |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BM25 |  | 0.4072 | 0.4072 | 0.3884 | 0.3884 | yes | A | 0.0 |
| query likelihood |  | 0.4684 | 0.4684 | 0.4510 | 0.4510 | yes | B | 0.0 |
| MiniLM |  | 0.5074 | 0.5074 | 0.4909 | 0.4909 | yes | C | 0.0 |
| BGE |  | 0.6087 | 0.6087 | 0.5962 | 0.5962 | yes | D | 0.0 |
| E5 |  | 0.4248 | 0.4248 | 0.3974 | 0.3974 | yes | E | 0.0 |
| GTE |  | 0.5636 | 0.5636 | 0.5323 | 0.5323 | yes | F | 0.0 |
| re-ranker |  | 0.3957 | 0.3957 | 0.4120 | 0.4120 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | BM25, E5 | 0.2132 | ASC | +0.0583 |
| AD | BM25, BGE | 0.2082 | WSCP | -0.0373 |
| BE | query likelihood, E5 | 0.2000 | WSCP | +0.0431 |
| BD | query likelihood, BGE | 0.1942 | WRCDS | -0.0236 |
| AC | BM25, MiniLM | 0.1893 | WRCDS | +0.0111 |
| BC | query likelihood, MiniLM | 0.1838 | ARC | +0.0261 |
| AF | BM25, GTE | 0.1755 | WRCDS | -0.0198 |
| BF | query likelihood, GTE | 0.1647 | WRCDS | -0.0012 |
| CE | MiniLM, E5 | 0.0893 | WSCP | +0.0065 |
| EF | E5, GTE | 0.0857 | WSCP | -0.0188 |
| DE | BGE, E5 | 0.0796 | WSCP | -0.0358 |
| CD | MiniLM, BGE | 0.0788 | WSCP | -0.0079 |
| AB | BM25, query likelihood | 0.0770 | WRCDS | -0.0180 |
| DF | BGE, GTE | 0.0690 | WSCDS | -0.0157 |
| CF | MiniLM, GTE | 0.0651 | WSCP | +0.0034 |

## All test queries (comparable with published numbers)

For each fifth of the queries, the choices were made on the other four fifths; the mean is over every test query.

| | NDCG@10 | Published |
|---|---|---|
| BM25 | 0.4034 | 0.315 |
| query likelihood | 0.4649 | - |
| MiniLM | 0.5041 | - |
| BGE | 0.6062 | 0.596 |
| E5 | 0.4193 | 0.417 |
| GTE | 0.5573 | 0.554 |
| re-ranker | 0.3989 | - |
| the plain sum of scaled scores of all seven | 0.5594 | - |
| reciprocal rank fusion of all seven | 0.5570 | - |
| BM25 + MiniLM, reciprocal rank fusion | 0.4996 | - |
| BM25 + MiniLM, 0.2 and 0.8 of the scaled scores | 0.5193 | - |
| best single system, chosen on the other queries | 0.6062 | - |
| **CFA's choice, chosen on the other queries** | **0.6022** | - |

CFA minus the best single: -0.0040, 95% interval [-0.0132, +0.0063]. CFA's choices: WSCP of MiniLM+BGE; WSCP of MiniLM+BGE; WSCP of MiniLM+BGE; WSCP of MiniLM+BGE; WSCP of MiniLM+BGE.

## Notes

- 1,406 test queries with 1.0 relevant documents on average, 8,674 documents; 277 documents scored per query (the 100 best of each system but the re-ranker). 5 relevant documents of the judgements are not in the collection; their queries count with what can be found, as in BEIR's own scoring. The perfect list that NDCG compares with uses every relevant document, also those outside the list.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

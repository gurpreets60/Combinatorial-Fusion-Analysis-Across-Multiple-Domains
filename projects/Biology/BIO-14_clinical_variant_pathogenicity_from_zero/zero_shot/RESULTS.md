# BIO-14: Variant pathogenicity, 13 predictors without clinical labels

Run 2026-12-14 18:08 (0.27 min). 62,727 rows. Measure: mean AUC per group (higher is better). 13 ready-made scoring systems.

Paper to compare with: Notin P. et al. (2023). ProteinGym: large-scale benchmarks for protein design and fitness prediction. NeurIPS Datasets and Benchmarks; leaderboard v1.3

## What was done, in order

1. **Split.** One random split (seed 0): 2,020 training and 505 test genes; none is divided.
2. **Score.** The scores of 13 published predictors, as ProteinGym collected them. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the genes, then averaged.
3. **Choose (training part only).** Chance level of mean AUC per group: 0.5083; 13 of 13 models beat it. Cognitive diversity of the 78 pairs, sorted: the knee is at pair 6 of 78; 7 candidates; kept (the best performers of the candidates): A = TranceptEVE_L, B = GEMME, C = Provean, D = MutationAssessor, E = LIST-S2, F = LRT. The best single model (PoET) is **not** among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the genes). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **PoET** (score form): training 0.9193, test **0.9230**.
- CFA's choice (chosen on training): **WSCDS of AB** (TranceptEVE_L, GEMME): training 0.9260, test **0.9306**.
- No skill on the test part (the training class shares): 0.5075.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0019, +0.0178]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9247 (GEMME), best combination 0.9346 (WRCDS of ABF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0116** (sd 0.0035); corrected resampled t-test (Nadeau & Bengio 2003): t = 5.66, p < 0.001: **beat the best single model**.

On the test part, 91 of 342 combinations score better than the best single model, and 149 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 16 of 57 | 15 of 57 |
| Diversity strength | 10 of 57 | 18 of 57 |
| Performance | 17 of 57 | 15 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9230 (PoET (ASC)) | mean 0.9184, range 0.9071 to 0.9299 |
| CFA's choice, test | 0.9306 (WSCDS of TranceptEVE_L+GEMME) | mean 0.9300, range 0.9208 to 0.9422 |
| CFA minus best single | +0.0076, 95% CI [-0.0019, +0.0178] | mean +0.0116, sd 0.0035, range +0.0074 to +0.0177 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 7, no gain shown: 4, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 5.66, p < 0.001: beat the best single model |

Between splits the best single model's test mean AUC per group moved over 0.0228 and the difference over 0.0103 (one split's 95% interval is 0.0181 wide on average). The best single model was among the selected models in 5 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | PoET (ASC): 0.9230 | no | WSCDS of TranceptEVE_L+GEMME | 0.9306 | +0.0076 [-0.0019, +0.0178] | no gain shown | 6 of 78 | 27% |
| 1 | PoET (ASC): 0.9176 | no | WSCP of TranceptEVE_L+GEMME+ESM1b+LRT | 0.9250 | +0.0074 [-0.0039, +0.0183] | no gain shown | 6 of 78 | 45% |
| 2 | PoET (ASC): 0.9199 | yes | ASC of PoET+TranceptEVE_L+GEMME | 0.9303 | +0.0104 [+0.0046, +0.0168] | beat the best single model | 14 of 78 | 78% |
| 3 | PoET (ASC): 0.9221 | no | WRCDS of TranceptEVE_L+GEMME+MutPred+LRT | 0.9301 | +0.0080 [-0.0018, +0.0190] | no gain shown | 5 of 78 | 29% |
| 4 | PoET (ASC): 0.9173 | no | WSCP of TranceptEVE_L+GEMME+ESM1b+LIST-S2+LRT | 0.9261 | +0.0088 [-0.0005, +0.0181] | no gain shown | 6 of 78 | 50% |
| 5 | PoET (ASC): 0.9201 | yes | WSCP of PoET+TranceptEVE_L+GEMME | 0.9330 | +0.0129 [+0.0044, +0.0213] | beat the best single model | 14 of 78 | 86% |
| 6 | PoET (ASC): 0.9071 | no | WSCP of TranceptEVE_L+GEMME+ESM1b+LIST-S2+LRT | 0.9234 | +0.0163 [+0.0057, +0.0280] | beat the best single model | 6 of 78 | 62% |
| 7 | PoET (ASC): 0.9229 | yes | ASC of PoET+TranceptEVE_L+GEMME+PrimateAI | 0.9406 | +0.0177 [+0.0088, +0.0268] | beat the best single model | 14 of 78 | 76% |
| 8 | PoET (ASC): 0.9138 | yes | ASC of PoET+TranceptEVE_L+GEMME | 0.9277 | +0.0139 [+0.0070, +0.0217] | beat the best single model | 14 of 78 | 63% |
| 9 | PoET (ASC): 0.9089 | no | WRCDS of TranceptEVE_L+GEMME+MutPred+LRT | 0.9208 | +0.0119 [+0.0015, +0.0224] | beat the best single model | 5 of 78 | 38% |
| 10 | PoET (ASC): 0.9299 | yes | WSCP of PoET+TranceptEVE_L+GEMME | 0.9422 | +0.0124 [+0.0062, +0.0187] | beat the best single model | 14 of 78 | 69% |

## Beside the paper's numbers

| | Value |
|---|---|
| leaderboard, PoET | 0.92 |
| leaderboard, TranceptEVE_L | 0.92 |
| leaderboard, GEMME | 0.919 |
| leaderboard, EVE | 0.914 |
| leaderboard, ESM1b | 0.892 |
| Reproduced here: PoET, over every gene with both classes | 0.92 |
| Reproduced here: TranceptEVE_L, over every gene with both classes | 0.92 |
| Reproduced here: GEMME, over every gene with both classes | 0.919 |
| Reproduced here: EVE, over every gene with both classes | 0.914 |
| Reproduced here: ESM1b, over every gene with both classes | 0.892 |
| Ours: best single, chosen on training (test part) | 0.9230 |
| Ours: CFA's choice, chosen on training (test part) | 0.9306 |
| Ours over 11 splits: best single, mean | 0.9184 |
| Ours over 11 splits: CFA's choice, mean | 0.9300 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of PoET | 0.9193 | 0.9230 | [0.9101, 0.9352] | - |
| cfa | WSCDS of TranceptEVE_L, GEMME | 0.9260 | 0.9306 | [0.9185, 0.9418] | [-0.0019, +0.0178] no gain shown |
| type:ASC | ASC of TranceptEVE_L, GEMME | 0.9259 | 0.9306 | [0.9184, 0.9416] | [-0.0019, +0.0177] no gain shown |
| type:ARC | ARC of TranceptEVE_L, GEMME | 0.9244 | 0.9303 | [0.9187, 0.9406] | [-0.0011, +0.0162] no gain shown |
| type:WSCDS | WSCDS of TranceptEVE_L, GEMME | 0.9260 | 0.9306 | [0.9185, 0.9418] | [-0.0019, +0.0178] no gain shown |
| type:WRCDS | WRCDS of TranceptEVE_L, GEMME, LRT | 0.9251 | 0.9346 | [0.9231, 0.9448] | [+0.0032, +0.0209] beat the best single model |
| type:WSCP | WSCP of TranceptEVE_L, GEMME | 0.9254 | 0.9306 | [0.9184, 0.9416] | [-0.0019, +0.0177] no gain shown |
| type:WRCP | WRCP of TranceptEVE_L, GEMME | 0.9247 | 0.9318 | [0.9206, 0.9423] | [-0.0002, +0.0185] no gain shown |
| k2 | WSCDS of TranceptEVE_L, GEMME | 0.9260 | 0.9306 | [0.9185, 0.9418] | [-0.0019, +0.0178] no gain shown |
| k3 | WRCDS of TranceptEVE_L, GEMME, LRT | 0.9251 | 0.9346 | [0.9231, 0.9448] | [+0.0032, +0.0209] beat the best single model |
| k4 | WRCDS of TranceptEVE_L, GEMME, LIST-S2, LRT | 0.9243 | 0.9312 | [0.9196, 0.9414] | [-0.0008, +0.0182] no gain shown |
| k5 | WRCDS of TranceptEVE_L, GEMME, MutationAssessor, LIST-S2, LRT | 0.9241 | 0.9318 | [0.9202, 0.9424] | [+0.0000, +0.0181] beat the best single model |
| k6 | WSCP of TranceptEVE_L, GEMME, Provean, MutationAssessor, LIST-S2, LRT | 0.9232 | 0.9271 | [0.9155, 0.9383] | [-0.0053, +0.0138] no gain shown |

## Every model

The mean AUC per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| PoET |  | 0.9193 | 0.9193 | 0.9230 | 0.9230 | yes |  | 0.0 |
| TranceptEVE_L |  | 0.9188 | 0.9188 | 0.9237 | 0.9237 | yes | A | 0.0 |
| GEMME |  | 0.9176 | 0.9176 | 0.9247 | 0.9247 | yes | B | 0.0 |
| EVE |  | 0.9141 | 0.9141 | 0.9155 | 0.9155 | yes |  | 0.0 |
| ESM1b |  | 0.8937 | 0.8937 | 0.8854 | 0.8854 | yes |  | 0.0 |
| Provean |  | 0.8366 | 0.8366 | 0.8418 | 0.8418 | yes | C | 0.0 |
| SIFT |  | 0.8261 | 0.8261 | 0.8397 | 0.8397 | yes |  | 0.0 |
| SIFT4G |  | 0.8468 | 0.8468 | 0.8619 | 0.8619 | yes |  | 0.0 |
| MutationAssessor |  | 0.8074 | 0.8074 | 0.8161 | 0.8161 | yes | D | 0.0 |
| MutPred |  | 0.6973 | 0.6973 | 0.6935 | 0.6935 | yes |  | 0.0 |
| PrimateAI |  | 0.8446 | 0.8446 | 0.8369 | 0.8369 | yes |  | 0.0 |
| LIST-S2 |  | 0.7509 | 0.7509 | 0.7578 | 0.7578 | yes | E | 0.0 |
| LRT |  | 0.7868 | 0.7868 | 0.7809 | 0.7809 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CF | Provean, LRT | 0.5435 | WRCDS | +0.0308 |
| BF | GEMME, LRT | 0.5310 | WSCP | -0.0101 |
| EF | LIST-S2, LRT | 0.4924 | ARC | +0.0534 |
| AF | TranceptEVE_L, LRT | 0.4739 | WRCDS | -0.0014 |
| DF | MutationAssessor, LRT | 0.4667 | WRCDS | +0.0384 |
| DE | MutationAssessor, LIST-S2 | 0.4263 | WSCP | +0.0376 |
| BE | GEMME, LIST-S2 | 0.4183 | WSCP | -0.0077 |
| CE | Provean, LIST-S2 | 0.4050 | WSCP | +0.0252 |
| AE | TranceptEVE_L, LIST-S2 | 0.3872 | WSCP | -0.0072 |
| CD | Provean, MutationAssessor | 0.3242 | WSCDS | +0.0235 |
| BD | GEMME, MutationAssessor | 0.3186 | WSCP | -0.0046 |
| AD | TranceptEVE_L, MutationAssessor | 0.2897 | WSCP | -0.0068 |
| BC | GEMME, Provean | 0.2508 | WSCP | -0.0010 |
| AC | TranceptEVE_L, Provean | 0.2368 | WSCP | -0.0019 |
| AB | TranceptEVE_L, GEMME | 0.1835 | WSCDS | +0.0059 |

## Notes

- A variant that a predictor did not score gets that predictor's middle score in the gene (its median), so every combination is tested on the same variants. Share of variants scored: PoET 100%, TranceptEVE_L 100%, GEMME 100%, EVE 100%, ESM1b 100%, Provean 87%, SIFT 86%, SIFT4G 92%, MutationAssessor 82%, MutPred 63%, PrimateAI 98%, LIST-S2 76%, LRT 94%.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# BIO-13: Protein fitness, 95 published predictors

Run 2026-12-14 18:54 (3.78 min). 616,844 rows. Measure: mean Spearman correlation per group (higher is better). 95 ready-made scoring systems.

Paper to compare with: Notin P. et al. (2023). ProteinGym: large-scale benchmarks for protein design and fitness prediction. NeurIPS Datasets and Benchmarks; leaderboard v1.3

## What was done, in order

1. **Split.** One random split (seed 0): 170 training and 47 test experiments; none is divided.
2. **Score.** The scores of 95 published predictors, as ProteinGym collected them. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the experiments, then averaged.
3. **Choose (training part only).** Chance level of mean Spearman correlation per group: -0.0009; 95 of 95 models beat it. Cognitive diversity of the 4465 pairs, sorted: the knee is at pair 467 of 4465; 95 candidates; kept (the best performers of the candidates): A = ProSST-1024, B = ProSST-2048, C = ProSST-4096, D = VenusREM, E = S2F_MSA, F = S3F_MSA. The best single model (VenusREM) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 38 groups of items that belong together).
6. **Extra splits** (ten more random splits of the proteins). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **VenusREM** (score form): training 0.5444, test **0.5068**.
- CFA's choice (chosen on training): **WSCP of ACDF** (ProSST-1024, ProSST-4096, VenusREM, S3F_MSA): training 0.5868, test **0.5476**.
- No skill on the test part (random scores): -0.0021.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0259, +0.0577]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5068 (VenusREM), best combination 0.5522 (WSCP of ACDEF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0416** (sd 0.0064); corrected resampled t-test (Nadeau & Bengio 2003): t = 10.69, p < 0.001: **beat the best single model**.

On the test part, 311 of 342 combinations score better than the best single model, and 330 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 53 of 57 | 51 of 57 |
| Diversity strength | 52 of 57 | 51 of 57 |
| Performance | 53 of 57 | 51 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5068 (VenusREM (ASC)) | mean 0.5408, range 0.5068 to 0.5882 |
| CFA's choice, test | 0.5476 (WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA) | mean 0.5824, range 0.5476 to 0.6410 |
| CFA minus best single | +0.0408, 95% CI [+0.0259, +0.0577] | mean +0.0416, sd 0.0064, range +0.0316 to +0.0528 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 11, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 10.69, p < 0.001: beat the best single model |

Between splits the best single model's test mean Spearman correlation per group moved over 0.0814 and the difference over 0.0212 (one split's 95% interval is 0.0334 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | VenusREM (ASC): 0.5068 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5476 | +0.0408 [+0.0259, +0.0577] | beat the best single model | 467 of 4465 | 91% |
| 1 | VenusREM (ASC): 0.5370 | yes | WSCDS of ProSST-2048+ProSST-4096+ESCOTT+VenusREM+S3F_MSA | 0.5796 | +0.0426 [+0.0217, +0.0639] | beat the best single model | 469 of 4465 | 91% |
| 2 | VenusREM (ASC): 0.5383 | yes | WSCDS of ProSST-2048+ProSST-4096+ESCOTT+VenusREM+S3F_MSA | 0.5699 | +0.0316 [+0.0154, +0.0474] | beat the best single model | 455 of 4465 | 82% |
| 3 | VenusREM (ASC): 0.5364 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5834 | +0.0470 [+0.0313, +0.0636] | beat the best single model | 471 of 4465 | 96% |
| 4 | VenusREM (ASC): 0.5441 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5899 | +0.0458 [+0.0294, +0.0670] | beat the best single model | 464 of 4465 | 95% |
| 5 | VenusREM (ASC): 0.5326 | yes | WSCP of ProSST-1024+ProSST-2048+ProSST-4096+S2F_MSA+S3F_MSA | 0.5666 | +0.0340 [+0.0190, +0.0468] | beat the best single model | 454 of 4465 | 93% |
| 6 | VenusREM (ASC): 0.5882 | yes | WSCDS of ProSST-2048+ProSST-4096+ESCOTT+VenusREM+S3F_MSA | 0.6410 | +0.0528 [+0.0335, +0.0724] | beat the best single model | 461 of 4465 | 91% |
| 7 | VenusREM (ASC): 0.5405 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5852 | +0.0448 [+0.0334, +0.0570] | beat the best single model | 470 of 4465 | 94% |
| 8 | VenusREM (ASC): 0.5416 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5750 | +0.0334 [+0.0194, +0.0481] | beat the best single model | 477 of 4465 | 94% |
| 9 | VenusREM (ASC): 0.5503 | yes | WSCDS of ProSST-1024+ProSST-2048+ProSST-4096+VenusREM+S2F_MSA+S3F_MSA | 0.5937 | +0.0434 [+0.0280, +0.0617] | beat the best single model | 453 of 4465 | 96% |
| 10 | VenusREM (ASC): 0.5328 | yes | WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA | 0.5747 | +0.0419 [+0.0228, +0.0615] | beat the best single model | 452 of 4465 | 94% |

## Beside the paper's numbers

| | Value |
|---|---|
| leaderboard, AIDO Protein-RAG, 16 billion parameters (not in the score files) | 0.518 |
| leaderboard, VenusREM | 0.518 |
| leaderboard, ProSST (K = 2048) | 0.507 |
| leaderboard, S3F-MSA | 0.496 |
| leaderboard, GEMME | 0.455 |
| Reproduced here: VenusREM, every variant, the leaderboard's average | 0.518 |
| Reproduced here: ProSST-2048, every variant, the leaderboard's average | 0.507 |
| Reproduced here: ProSST-4096, every variant, the leaderboard's average | 0.498 |
| Reproduced here: S3F_MSA, every variant, the leaderboard's average | 0.496 |
| Reproduced here: S2F_MSA, every variant, the leaderboard's average | 0.488 |
| Reproduced here: ProSST-1024, every variant, the leaderboard's average | 0.485 |
| Reproduced here: ESCOTT, every variant, the leaderboard's average | 0.476 |
| Reproduced here: ProSST-512, every variant, the leaderboard's average | 0.471 |
| Reproduced here: best single predictor, chosen on other proteins, the leaderboard's average | 0.5182 |
| Reproduced here: CFA's choice, chosen on other proteins, the leaderboard's average | 0.5568 |
| Ours: best single, chosen on training (test part) | 0.5068 |
| Ours: CFA's choice, chosen on training (test part) | 0.5476 |
| Ours over 11 splits: best single, mean | 0.5408 |
| Ours over 11 splits: CFA's choice, mean | 0.5824 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of VenusREM | 0.5444 | 0.5068 | [0.4617, 0.5579] | - |
| cfa | WSCP of ProSST-1024, ProSST-4096, VenusREM, S3F_MSA | 0.5868 | 0.5476 | [0.5018, 0.5986] | [+0.0259, +0.0577] beat the best single model |
| type:ASC | ASC of ProSST-1024, ProSST-4096, VenusREM, S3F_MSA | 0.5868 | 0.5477 | [0.5018, 0.5987] | [+0.0258, +0.0580] beat the best single model |
| type:ARC | ARC of ProSST-1024, ProSST-2048, ProSST-4096, VenusREM, S2F_MSA, S3F_MSA | 0.5815 | 0.5424 | [0.4962, 0.5930] | [+0.0223, +0.0502] beat the best single model |
| type:WSCDS | WSCDS of ProSST-1024, ProSST-4096, VenusREM, S3F_MSA | 0.5863 | 0.5470 | [0.5005, 0.5984] | [+0.0245, +0.0582] beat the best single model |
| type:WRCDS | WRCDS of ProSST-1024, ProSST-4096, VenusREM, S2F_MSA, S3F_MSA | 0.5817 | 0.5445 | [0.4986, 0.5944] | [+0.0231, +0.0543] beat the best single model |
| type:WSCP | WSCP of ProSST-1024, ProSST-4096, VenusREM, S3F_MSA | 0.5868 | 0.5476 | [0.5018, 0.5986] | [+0.0259, +0.0577] beat the best single model |
| type:WRCP | WRCP of ProSST-1024, ProSST-2048, ProSST-4096, VenusREM, S2F_MSA, S3F_MSA | 0.5816 | 0.5427 | [0.4964, 0.5934] | [+0.0223, +0.0507] beat the best single model |
| k2 | WSCDS of ProSST-4096, S3F_MSA | 0.5752 | 0.5406 | [0.4969, 0.5882] | [+0.0157, +0.0545] beat the best single model |
| k3 | WSCDS of ProSST-2048, ProSST-4096, S3F_MSA | 0.5849 | 0.5457 | [0.5009, 0.5940] | [+0.0248, +0.0546] beat the best single model |
| k4 | WSCP of ProSST-1024, ProSST-4096, VenusREM, S3F_MSA | 0.5868 | 0.5476 | [0.5018, 0.5986] | [+0.0259, +0.0577] beat the best single model |
| k5 | WSCP of ProSST-1024, ProSST-2048, ProSST-4096, S2F_MSA, S3F_MSA | 0.5860 | 0.5506 | [0.5052, 0.5992] | [+0.0288, +0.0605] beat the best single model |
| k6 | ASC of ProSST-1024, ProSST-2048, ProSST-4096, VenusREM, S2F_MSA, S3F_MSA | 0.5861 | 0.5501 | [0.5053, 0.5995] | [+0.0302, +0.0575] beat the best single model |

## Every model

The mean Spearman correlation per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| Site_Independent |  | 0.3632 | 0.3632 | 0.3910 | 0.3910 | yes |  | 0.0 |
| EVmutation |  | 0.4167 | 0.4167 | 0.4238 | 0.4238 | yes |  | 0.0 |
| DeepSequence_single |  | 0.4290 | 0.4290 | 0.4235 | 0.4235 | yes |  | 0.0 |
| DeepSequence_ensemble |  | 0.4395 | 0.4395 | 0.4336 | 0.4336 | yes |  | 0.0 |
| EVE_single |  | 0.4541 | 0.4541 | 0.4551 | 0.4551 | yes |  | 0.0 |
| EVE_ensemble |  | 0.4599 | 0.4599 | 0.4604 | 0.4604 | yes |  | 0.0 |
| Unirep |  | 0.1729 | 0.1729 | 0.1935 | 0.1935 | yes |  | 0.0 |
| Unirep_evotune |  | 0.3599 | 0.3599 | 0.3305 | 0.3305 | yes |  | 0.0 |
| MSA_Transformer_single |  | 0.4400 | 0.4400 | 0.4321 | 0.4321 | yes |  | 0.0 |
| MSA_Transformer_ensemble |  | 0.4548 | 0.4548 | 0.4458 | 0.4458 | yes |  | 0.0 |
| ESM1b |  | 0.4247 | 0.4247 | 0.4012 | 0.4012 | yes |  | 0.0 |
| ESM1v_single |  | 0.3917 | 0.3917 | 0.4140 | 0.4140 | yes |  | 0.0 |
| ESM1v_ensemble |  | 0.4244 | 0.4244 | 0.4408 | 0.4408 | yes |  | 0.0 |
| ESM2_8M |  | 0.2046 | 0.2046 | 0.2100 | 0.2100 | yes |  | 0.0 |
| ESM2_35M |  | 0.3154 | 0.3154 | 0.3324 | 0.3324 | yes |  | 0.0 |
| ESM2_150M |  | 0.4018 | 0.4018 | 0.3967 | 0.3967 | yes |  | 0.0 |
| ESM2_650M |  | 0.4352 | 0.4352 | 0.4503 | 0.4503 | yes |  | 0.0 |
| ESM2_3B |  | 0.4302 | 0.4302 | 0.4398 | 0.4398 | yes |  | 0.0 |
| ESM2_15B |  | 0.4258 | 0.4258 | 0.4230 | 0.4230 | yes |  | 0.0 |
| Wavenet |  | 0.3877 | 0.3877 | 0.3984 | 0.3984 | yes |  | 0.0 |
| RITA_s |  | 0.3073 | 0.3073 | 0.3194 | 0.3194 | yes |  | 0.0 |
| RITA_m |  | 0.3577 | 0.3577 | 0.3780 | 0.3780 | yes |  | 0.0 |
| RITA_l |  | 0.3790 | 0.3790 | 0.3689 | 0.3689 | yes |  | 0.0 |
| RITA_xl |  | 0.3840 | 0.3840 | 0.3838 | 0.3838 | yes |  | 0.0 |
| Progen2_small |  | 0.3430 | 0.3430 | 0.3480 | 0.3480 | yes |  | 0.0 |
| Progen2_medium |  | 0.3916 | 0.3916 | 0.3948 | 0.3948 | yes |  | 0.0 |
| Progen2_base |  | 0.3928 | 0.3928 | 0.3763 | 0.3763 | yes |  | 0.0 |
| Progen2_large |  | 0.3947 | 0.3947 | 0.3848 | 0.3848 | yes |  | 0.0 |
| Progen2_xlarge |  | 0.4066 | 0.4066 | 0.4033 | 0.4033 | yes |  | 0.0 |
| GEMME |  | 0.4709 | 0.4709 | 0.4884 | 0.4884 | yes |  | 0.0 |
| VESPA |  | 0.4636 | 0.4636 | 0.4617 | 0.4617 | yes |  | 0.0 |
| VESPAl |  | 0.4223 | 0.4223 | 0.4268 | 0.4268 | yes |  | 0.0 |
| VespaG |  | 0.4831 | 0.4831 | 0.4781 | 0.4781 | yes |  | 0.0 |
| ProtGPT2 |  | 0.1878 | 0.1878 | 0.2335 | 0.2335 | yes |  | 0.0 |
| Tranception_S_no_retrieval |  | 0.2979 | 0.2979 | 0.3103 | 0.3103 | yes |  | 0.0 |
| Tranception_M_no_retrieval |  | 0.3522 | 0.3522 | 0.3695 | 0.3695 | yes |  | 0.0 |
| Tranception_L_no_retrieval |  | 0.3858 | 0.3858 | 0.3858 | 0.3858 | yes |  | 0.0 |
| Tranception_S |  | 0.4272 | 0.4272 | 0.4289 | 0.4385 | yes |  | 0.0 |
| Tranception_M |  | 0.4382 | 0.4382 | 0.4537 | 0.4537 | yes |  | 0.0 |
| Tranception_L |  | 0.4494 | 0.4494 | 0.4557 | 0.4557 | yes |  | 0.0 |
| TranceptEVE_S |  | 0.4697 | 0.4697 | 0.4624 | 0.4624 | yes |  | 0.0 |
| TranceptEVE_M |  | 0.4728 | 0.4728 | 0.4734 | 0.4734 | yes |  | 0.0 |
| TranceptEVE_L |  | 0.4742 | 0.4742 | 0.4766 | 0.4766 | yes |  | 0.0 |
| CARP_38M |  | 0.2650 | 0.2650 | 0.2880 | 0.2880 | yes |  | 0.0 |
| CARP_600K |  | 0.0918 | 0.0918 | 0.0890 | 0.0890 | yes |  | 0.0 |
| CARP_640M |  | 0.3847 | 0.3847 | 0.4079 | 0.4079 | yes |  | 0.0 |
| CARP_76M |  | 0.3230 | 0.3230 | 0.3380 | 0.3380 | yes |  | 0.0 |
| MIF |  | 0.3951 | 0.3951 | 0.3617 | 0.3617 | yes |  | 0.0 |
| MIFST |  | 0.4170 | 0.4170 | 0.4060 | 0.4060 | yes |  | 0.0 |
| ESM-IF1 |  | 0.4459 | 0.4459 | 0.4040 | 0.4040 | yes |  | 0.0 |
| ProteinMPNN |  | 0.3000 | 0.3000 | 0.2782 | 0.2782 | yes |  | 0.0 |
| ProtSSN_k10_h512 |  | 0.4600 | 0.4600 | 0.4418 | 0.4418 | yes |  | 0.0 |
| ProtSSN_k10_h768 |  | 0.4522 | 0.4522 | 0.4316 | 0.4316 | yes |  | 0.0 |
| ProtSSN_k10_h1280 |  | 0.4607 | 0.4607 | 0.4363 | 0.4363 | yes |  | 0.0 |
| ProtSSN_k20_h512 |  | 0.4706 | 0.4706 | 0.4486 | 0.4486 | yes |  | 0.0 |
| ProtSSN_k20_h768 |  | 0.4696 | 0.4696 | 0.4503 | 0.4503 | yes |  | 0.0 |
| ProtSSN_k20_h1280 |  | 0.4707 | 0.4707 | 0.4485 | 0.4485 | yes |  | 0.0 |
| ProtSSN_k30_h512 |  | 0.4666 | 0.4666 | 0.4466 | 0.4466 | yes |  | 0.0 |
| ProtSSN_k30_h768 |  | 0.4681 | 0.4681 | 0.4472 | 0.4472 | yes |  | 0.0 |
| ProtSSN_k30_h1280 |  | 0.4662 | 0.4662 | 0.4502 | 0.4502 | yes |  | 0.0 |
| ProtSSN_ensemble |  | 0.4778 | 0.4778 | 0.4568 | 0.4568 | yes |  | 0.0 |
| SaProt_650M_AF2 |  | 0.4813 | 0.4813 | 0.4418 | 0.4418 | yes |  | 0.0 |
| SaProt_35M_AF2 |  | 0.4166 | 0.4166 | 0.4016 | 0.4016 | yes |  | 0.0 |
| PoET |  | 0.4907 | 0.4907 | 0.4881 | 0.4881 | yes |  | 0.0 |
| MULAN_small |  | 0.3063 | 0.3063 | 0.2970 | 0.2970 | yes |  | 0.0 |
| ProSST-20 |  | 0.4649 | 0.4649 | 0.4055 | 0.4055 | yes |  | 0.0 |
| ProSST-128 |  | 0.4986 | 0.4986 | 0.4369 | 0.4369 | yes |  | 0.0 |
| ProSST-512 |  | 0.5011 | 0.5011 | 0.4455 | 0.4455 | yes |  | 0.0 |
| ProSST-1024 |  | 0.5144 | 0.5144 | 0.4657 | 0.4657 | yes | A | 0.0 |
| ProSST-2048 |  | 0.5331 | 0.5331 | 0.4858 | 0.4858 | yes | B | 0.0 |
| ProSST-4096 |  | 0.5254 | 0.5254 | 0.4657 | 0.4657 | yes | C | 0.0 |
| ESCOTT |  | 0.4974 | 0.4974 | 0.5033 | 0.5033 | yes |  | 0.0 |
| VenusREM |  | 0.5444 | 0.5444 | 0.5068 | 0.5068 | yes | D | 0.0 |
| RSALOR |  | 0.4876 | 0.4876 | 0.4771 | 0.4771 | yes |  | 0.0 |
| S2F |  | 0.4785 | 0.4785 | 0.4602 | 0.4602 | yes |  | 0.0 |
| S2F_MSA |  | 0.5109 | 0.5109 | 0.4983 | 0.4983 | yes | E | 0.0 |
| S3F |  | 0.4934 | 0.4934 | 0.4723 | 0.4723 | yes |  | 0.0 |
| S3F_MSA |  | 0.5185 | 0.5185 | 0.5053 | 0.5053 | yes | F | 0.0 |
| SiteRM |  | 0.4344 | 0.4344 | 0.4599 | 0.4599 | yes |  | 0.0 |
| ESM3 |  | 0.4874 | 0.4874 | 0.4665 | 0.4665 | yes |  | 0.0 |
| ESMC-300M |  | 0.4380 | 0.4380 | 0.4128 | 0.4128 | yes |  | 0.0 |
| ESMC-600M |  | 0.4377 | 0.4377 | 0.4204 | 0.4204 | yes |  | 0.0 |
| xTrimoPGLM-1B-MLM |  | 0.3987 | 0.3987 | 0.3920 | 0.3920 | yes |  | 0.0 |
| xTrimoPGLM-3B-MLM |  | 0.4260 | 0.4260 | 0.4294 | 0.4294 | yes |  | 0.0 |
| xTrimoPGLM-10B-MLM |  | 0.4205 | 0.4205 | 0.4267 | 0.4267 | yes |  | 0.0 |
| xTrimoPGLM-1B-CLM |  | 0.3462 | 0.3462 | 0.3403 | 0.3403 | yes |  | 0.0 |
| xTrimoPGLM-3B-CLM |  | 0.2229 | 0.2229 | 0.2299 | 0.2299 | yes |  | 0.0 |
| xTrimoPGLM-7B-CLM |  | 0.0917 | 0.0917 | 0.0727 | 0.0727 | yes |  | 0.0 |
| xTrimoPGLM-100B-int4 |  | 0.3890 | 0.3890 | 0.3689 | 0.3689 | yes |  | 0.0 |
| Progen3_112m |  | 0.2690 | 0.2690 | 0.2836 | 0.2836 | yes |  | 0.0 |
| Progen3_219m |  | 0.3139 | 0.3139 | 0.3303 | 0.3303 | yes |  | 0.0 |
| Progen3_339m |  | 0.3444 | 0.3444 | 0.3645 | 0.3645 | yes |  | 0.0 |
| Progen3_762m |  | 0.3731 | 0.3731 | 0.3833 | 0.3833 | yes |  | 0.0 |
| Progen3_1b |  | 0.4012 | 0.4012 | 0.4072 | 0.4072 | yes |  | 0.0 |
| Progen3_3b |  | 0.4102 | 0.4102 | 0.4148 | 0.4148 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ProSST-1024, S2F_MSA | 0.1973 | WSCP | +0.0415 |
| CE | ProSST-4096, S2F_MSA | 0.1934 | WSCP | +0.0401 |
| AF | ProSST-1024, S3F_MSA | 0.1597 | WSCDS | +0.0362 |
| CF | ProSST-4096, S3F_MSA | 0.1568 | WSCDS | +0.0353 |
| BE | ProSST-2048, S2F_MSA | 0.1388 | WSCP | +0.0371 |
| DE | VenusREM, S2F_MSA | 0.1235 | WSCP | +0.0301 |
| BF | ProSST-2048, S3F_MSA | 0.1179 | WSCP | +0.0324 |
| AD | ProSST-1024, VenusREM | 0.1150 | WSCP | +0.0155 |
| CD | ProSST-4096, VenusREM | 0.1103 | WSCP | +0.0121 |
| AB | ProSST-1024, ProSST-2048 | 0.1095 | WSCP | +0.0218 |
| BC | ProSST-2048, ProSST-4096 | 0.1057 | WSCP | +0.0193 |
| DF | VenusREM, S3F_MSA | 0.1047 | WSCP | +0.0325 |
| EF | S2F_MSA, S3F_MSA | 0.0589 | WRCDS | -0.0012 |
| AC | ProSST-1024, ProSST-4096 | 0.0490 | WSCP | +0.0182 |
| BD | ProSST-2048, VenusREM | 0.0374 | WSCP | -0.0070 |

## In the leaderboard's own set-up

Every variant of all 217 experiments, averaged as the leaderboard does. For each fifth of the proteins, the choices were made on the other four fifths.

| | Average Spearman |
|---|---|
| VenusREM (ours; leaderboard file: 0.518) | 0.518 |
| ProSST-2048 (ours; leaderboard file: -) | 0.507 |
| ProSST-4096 (ours; leaderboard file: -) | 0.498 |
| S3F_MSA (ours; leaderboard file: -) | 0.496 |
| S2F_MSA (ours; leaderboard file: -) | 0.488 |
| ProSST-1024 (ours; leaderboard file: -) | 0.485 |
| ESCOTT (ours; leaderboard file: -) | 0.476 |
| ProSST-512 (ours; leaderboard file: -) | 0.471 |
| Best single predictor, chosen on the other proteins | 0.5182 |
| **CFA's choice, chosen on the other proteins** | **0.5568** |

CFA minus the best single: +0.0386, 95% interval [+0.0329, +0.0444] (1,000 resamples of the proteins); better in 176 of 217 experiments. CFA's choice per fifth: ASC of ProSST-1024+ProSST-2048+ProSST-4096+VenusREM+S2F_MSA+S3F_MSA; WSCP of ProSST-1024+ProSST-4096+VenusREM+S2F_MSA+S3F_MSA; WSCP of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA; WSCDS of ProSST-2048+ProSST-4096+ESCOTT+VenusREM+S3F_MSA; ASC of ProSST-1024+ProSST-4096+VenusREM+S3F_MSA.

## Notes

- At most 5,000 variants per experiment in this run.
- Left out because they leave more than 5% of the variants unscored: none.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

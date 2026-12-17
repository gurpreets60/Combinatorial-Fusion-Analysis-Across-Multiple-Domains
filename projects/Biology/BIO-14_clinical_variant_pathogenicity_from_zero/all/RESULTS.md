# BIO-14: Variant pathogenicity, all 30 predictors (17 trained on clinical labels)

Run 2026-12-14 18:08 (0.39 min). 62,727 rows. Measure: mean AUC per group (higher is better). 30 ready-made scoring systems.

Paper to compare with: Notin P. et al. (2023). ProteinGym: large-scale benchmarks for protein design and fitness prediction. NeurIPS Datasets and Benchmarks; leaderboard v1.3

## What was done, in order

1. **Split.** One random split (seed 0): 2,020 training and 505 test genes; none is divided.
2. **Score.** The scores of 30 published predictors, as ProteinGym collected them. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the genes, then averaged.
3. **Choose (training part only).** Chance level of mean AUC per group: 0.5083; 30 of 30 models beat it. Cognitive diversity of the 435 pairs, sorted: the knee is at pair 39 of 435; 21 candidates; kept (the best performers of the candidates): A = ClinPred, B = REVEL, C = VEST4, D = MetaRNN, E = TranceptEVE_L, F = GEMME. The best single model (ClinPred) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the genes). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **ClinPred** (score form): training 0.9728, test **0.9730**.
- CFA's choice (chosen on training): **WSCP of ADE** (ClinPred, MetaRNN, TranceptEVE_L): training 0.9786, test **0.9804**.
- No skill on the test part (the training class shares): 0.5075.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0004, +0.0145]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9730 (ClinPred), best combination 0.9804 (WSCP of ADE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0058** (sd 0.0030); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.32, p = 0.008: **beat the best single model**.

On the test part, 76 of 342 combinations score better than the best single model, and 160 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 19 of 57 | 6 of 57 |
| Diversity strength | 20 of 57 | 6 of 57 |
| Performance | 20 of 57 | 5 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9730 (ClinPred (ASC)) | mean 0.9731, range 0.9662 to 0.9769 |
| CFA's choice, test | 0.9804 (WSCP of ClinPred+MetaRNN+TranceptEVE_L) | mean 0.9789, range 0.9721 to 0.9840 |
| CFA minus best single | +0.0074, 95% CI [+0.0004, +0.0145] | mean +0.0058, sd 0.0030, range +0.0001 to +0.0112 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 5, no gain shown: 6, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.32, p = 0.008: beat the best single model |

Between splits the best single model's test mean AUC per group moved over 0.0107 and the difference over 0.0111 (one split's 95% interval is 0.0127 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | ClinPred (ASC): 0.9730 | yes | WSCP of ClinPred+MetaRNN+TranceptEVE_L | 0.9804 | +0.0074 [+0.0004, +0.0145] | beat the best single model | 39 of 435 | 22% |
| 1 | ClinPred (ASC): 0.9662 | yes | WSCDS of ClinPred+MetaRNN | 0.9721 | +0.0058 [+0.0010, +0.0117] | beat the best single model | 38 of 435 | 23% |
| 2 | ClinPred (ASC): 0.9731 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9786 | +0.0055 [-0.0002, +0.0118] | no gain shown | 36 of 435 | 8% |
| 3 | ClinPred (ASC): 0.9765 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9790 | +0.0025 [-0.0054, +0.0104] | no gain shown | 40 of 435 | 6% |
| 4 | ClinPred (ASC): 0.9728 | yes | WSCP of ClinPred+BayesDel (addAF)+MetaRNN+PoET | 0.9840 | +0.0112 [+0.0059, +0.0169] | beat the best single model | 69 of 435 | 45% |
| 5 | ClinPred (ASC): 0.9732 | yes | WSCP of ClinPred+MetaRNN+TranceptEVE_L | 0.9806 | +0.0074 [+0.0012, +0.0141] | beat the best single model | 40 of 435 | 18% |
| 6 | ClinPred (ASC): 0.9711 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9750 | +0.0039 [-0.0019, +0.0100] | no gain shown | 38 of 435 | 8% |
| 7 | ClinPred (ASC): 0.9753 | yes | WSCP of ClinPred+BayesDel (addAF)+MetaRNN+PoET | 0.9837 | +0.0084 [+0.0024, +0.0152] | beat the best single model | 68 of 435 | 35% |
| 8 | ClinPred (ASC): 0.9769 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9770 | +0.0001 [-0.0060, +0.0061] | no gain shown | 38 of 435 | 4% |
| 9 | ClinPred (ASC): 0.9693 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9761 | +0.0068 [-0.0011, +0.0151] | no gain shown | 36 of 435 | 8% |
| 10 | ClinPred (ASC): 0.9767 | yes | ASC of ClinPred+MetaRNN+GEMME | 0.9816 | +0.0049 [-0.0004, +0.0104] | no gain shown | 40 of 435 | 11% |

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
| Ours: best single, chosen on training (test part) | 0.9730 |
| Ours: CFA's choice, chosen on training (test part) | 0.9804 |
| Ours over 11 splits: best single, mean | 0.9731 |
| Ours over 11 splits: CFA's choice, mean | 0.9789 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of ClinPred | 0.9728 | 0.9730 | [0.9655, 0.9799] | - |
| cfa | WSCP of ClinPred, MetaRNN, TranceptEVE_L | 0.9786 | 0.9804 | [0.9736, 0.9860] | [+0.0004, +0.0145] beat the best single model |
| type:ASC | ASC of ClinPred, MetaRNN, TranceptEVE_L | 0.9784 | 0.9793 | [0.9726, 0.9851] | [-0.0010, +0.0132] no gain shown |
| type:ARC | ARC of ClinPred, MetaRNN | 0.9758 | 0.9749 | [0.9678, 0.9820] | [-0.0033, +0.0065] no gain shown |
| type:WSCDS | WSCDS of ClinPred, MetaRNN, TranceptEVE_L | 0.9783 | 0.9785 | [0.9720, 0.9844] | [-0.0015, +0.0127] no gain shown |
| type:WRCDS | WRCDS of ClinPred, MetaRNN | 0.9752 | 0.9732 | [0.9636, 0.9812] | [-0.0084, +0.0067] no gain shown |
| type:WSCP | WSCP of ClinPred, MetaRNN, TranceptEVE_L | 0.9786 | 0.9804 | [0.9736, 0.9860] | [+0.0004, +0.0145] beat the best single model |
| type:WRCP | WRCP of ClinPred, MetaRNN | 0.9752 | 0.9732 | [0.9637, 0.9813] | [-0.0084, +0.0069] no gain shown |
| k2 | WSCDS of ClinPred, MetaRNN | 0.9772 | 0.9776 | [0.9706, 0.9842] | [-0.0002, +0.0095] no gain shown |
| k3 | WSCP of ClinPred, MetaRNN, TranceptEVE_L | 0.9786 | 0.9804 | [0.9736, 0.9860] | [+0.0004, +0.0145] beat the best single model |
| k4 | WSCP of ClinPred, REVEL, MetaRNN, TranceptEVE_L | 0.9754 | 0.9786 | [0.9719, 0.9840] | [-0.0013, +0.0125] no gain shown |
| k5 | WSCP of ClinPred, REVEL, VEST4, MetaRNN, TranceptEVE_L | 0.9723 | 0.9758 | [0.9685, 0.9819] | [-0.0040, +0.0098] no gain shown |
| k6 | WSCP of ClinPred, REVEL, VEST4, MetaRNN, TranceptEVE_L, GEMME | 0.9704 | 0.9744 | [0.9668, 0.9808] | [-0.0064, +0.0089] no gain shown |

## Every model

The mean AUC per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ClinPred |  | 0.9728 | 0.9728 | 0.9730 | 0.9730 | yes | A | 0.0 |
| DANN |  | 0.8082 | 0.8082 | 0.8063 | 0.8063 | yes |  | 0.0 |
| MutationTaster |  | 0.8105 | 0.8104 | 0.8062 | 0.8062 | yes |  | 0.0 |
| CADD |  | 0.8988 | 0.8988 | 0.9068 | 0.9068 | yes |  | 0.0 |
| FATHMM |  | 0.6917 | 0.6917 | 0.6950 | 0.6950 | yes |  | 0.0 |
| LRT |  | 0.7868 | 0.7868 | 0.7809 | 0.7809 | yes |  | 0.0 |
| LIST-S2 |  | 0.7509 | 0.7509 | 0.7578 | 0.7578 | yes |  | 0.0 |
| PrimateAI |  | 0.8446 | 0.8446 | 0.8369 | 0.8369 | yes |  | 0.0 |
| MutPred |  | 0.6973 | 0.6973 | 0.6935 | 0.6935 | yes |  | 0.0 |
| MutationAssessor |  | 0.8074 | 0.8074 | 0.8161 | 0.8161 | yes |  | 0.0 |
| SIFT4G |  | 0.8468 | 0.8468 | 0.8619 | 0.8619 | yes |  | 0.0 |
| SIFT |  | 0.8261 | 0.8261 | 0.8397 | 0.8397 | yes |  | 0.0 |
| PolyPhen2 (HDIV) |  | 0.8220 | 0.8220 | 0.8343 | 0.8343 | yes |  | 0.0 |
| MPC |  | 0.7491 | 0.7491 | 0.7544 | 0.7544 | yes |  | 0.0 |
| Provean |  | 0.8366 | 0.8366 | 0.8418 | 0.8418 | yes |  | 0.0 |
| DEOGEN2 |  | 0.8172 | 0.8172 | 0.8258 | 0.8258 | yes |  | 0.0 |
| PolyPhen2 (HVAR) |  | 0.8358 | 0.8358 | 0.8530 | 0.8530 | yes |  | 0.0 |
| gMVP |  | 0.7807 | 0.7807 | 0.7909 | 0.7909 | yes |  | 0.0 |
| VARITY (R) |  | 0.8266 | 0.8266 | 0.8417 | 0.8417 | yes |  | 0.0 |
| VARITY (ER) |  | 0.8243 | 0.8243 | 0.8386 | 0.8386 | yes |  | 0.0 |
| BayesDel (addAF) |  | 0.9644 | 0.9644 | 0.9696 | 0.9696 | yes |  | 0.0 |
| BayesDel (noAF) |  | 0.9177 | 0.9177 | 0.9258 | 0.9258 | yes |  | 0.0 |
| REVEL |  | 0.8719 | 0.8719 | 0.8800 | 0.8800 | yes | B | 0.0 |
| VEST4 |  | 0.8926 | 0.8926 | 0.8973 | 0.8973 | yes | C | 0.0 |
| MetaRNN |  | 0.9721 | 0.9721 | 0.9696 | 0.9696 | yes | D | 0.0 |
| TranceptEVE_L |  | 0.9188 | 0.9188 | 0.9237 | 0.9237 | yes | E | 0.0 |
| GEMME |  | 0.9176 | 0.9176 | 0.9247 | 0.9247 | yes | F | 0.0 |
| EVE |  | 0.9141 | 0.9141 | 0.9155 | 0.9155 | yes |  | 0.0 |
| ESM1b |  | 0.8937 | 0.8937 | 0.8854 | 0.8854 | yes |  | 0.0 |
| PoET |  | 0.9193 | 0.9193 | 0.9230 | 0.9230 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | ClinPred, TranceptEVE_L | 0.3208 | WSCP | +0.0019 |
| DE | MetaRNN, TranceptEVE_L | 0.3068 | WSCP | +0.0021 |
| AB | ClinPred, REVEL | 0.2932 | WSCP | -0.0009 |
| AF | ClinPred, GEMME | 0.2788 | WSCP | +0.0030 |
| AC | ClinPred, VEST4 | 0.2765 | WSCP | -0.0005 |
| BE | REVEL, TranceptEVE_L | 0.2760 | ASC | +0.0154 |
| BD | REVEL, MetaRNN | 0.2742 | WSCP | -0.0045 |
| CD | VEST4, MetaRNN | 0.2664 | WSCP | -0.0036 |
| CE | VEST4, TranceptEVE_L | 0.2615 | ASC | +0.0167 |
| BF | REVEL, GEMME | 0.2607 | WSCP | +0.0125 |
| DF | MetaRNN, GEMME | 0.2562 | WSCP | +0.0040 |
| CF | VEST4, GEMME | 0.2514 | ASC | +0.0143 |
| BC | REVEL, VEST4 | 0.2117 | WSCP | +0.0165 |
| EF | TranceptEVE_L, GEMME | 0.1835 | ASC | +0.0058 |
| AD | ClinPred, MetaRNN | 0.1220 | WSCDS | +0.0046 |

## Notes

- A variant that a predictor did not score gets that predictor's middle score in the gene (its median), so every combination is tested on the same variants. Share of variants scored: ClinPred 99%, DANN 99%, MutationTaster 99%, CADD 99%, FATHMM 87%, LRT 94%, LIST-S2 76%, PrimateAI 98%, MutPred 63%, MutationAssessor 82%, SIFT4G 92%, SIFT 86%, PolyPhen2 (HDIV) 84%, MPC 64%, Provean 87%, DEOGEN2 79%, PolyPhen2 (HVAR) 84%, gMVP 67%, VARITY (R) 76%, VARITY (ER) 76%, BayesDel (addAF) 99%, BayesDel (noAF) 99%, REVEL 86%, VEST4 91%, MetaRNN 99%, TranceptEVE_L 100%, GEMME 100%, EVE 100%, ESM1b 100%, PoET 100%.
- The 17 predictors trained on clinical labels may have seen some of these variants, so this run is optimistic.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# TXT-17: COVID-19 topics answered by CORD-19 articles, 126 TREC-COVID runs

Run 2026-12-16 00:48 (0.17 min). 84,564 rows. Measure: mean NDCG@10 per group (higher is better). 126 ready-made scoring systems.

Paper to compare with: Voorhees E., Alam T., Bedrick S., Demner-Fushman D., Hersh W.R., Lo K., Roberts K., Soboroff I. and Wang L.L. (2020). TREC-COVID: Constructing a Pandemic Information Retrieval Test Collection. ACM SIGIR Forum 54(1) (doi 10.1145/3451964.3451965). The runs fused here are the teams' own submissions to round 5.

## What was done, in order

1. **Split.** One random split (seed 0): 40 training and 10 test topics; none is divided.
2. **Score.** The 126 ranked lists submitted to TREC-COVID round 5 by 28 teams; a run's score for an article is its place in that run's own top 100, and 0 for an article it did not return there. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the topics, then averaged.
3. **Choose (training part only).** Chance level of mean NDCG@10 per group: 0.1022; 125 of 126 models beat it. Cognitive diversity of the 7750 pairs, sorted: the knee is at pair 3014 of 7750; 125 candidates; kept (the best performers of the candidates): A = UPrrf102-wt-r5, B = UPrrf93-wt-r5, C = covidex.r5.2s.lr, D = covidex.r5.d2q.1s.lr, E = covidex.r5.d2q.2s.lr, F = elhuyar_prf_nof99p. The best single model (UPrrf102-wt-r5) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the topics). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **UPrrf102-wt-r5** (score form): training 0.9241, test **0.8630**.
- CFA's choice (chosen on training): **WSCDS of AB** (UPrrf102-wt-r5, UPrrf93-wt-r5): training 0.9238, test **0.8521**.
- No skill on the test part (random scores): 0.1111.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0264, +0.0006]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8718 (covidex.r5.d2q.1s.lr), best combination 0.8866 (WSCDS of BCDE).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 0, behind in 10; mean difference **-0.0219** (sd 0.0237); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.58, p = 0.144: **no gain shown**.

On the test part, 226 of 342 combinations score better than the best single model, and 157 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 42 of 57 | 33 of 57 |
| Diversity strength | 43 of 57 | 36 of 57 |
| Performance | 41 of 57 | 31 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8630 (UPrrf102-wt-r5 (ASC)) | mean 0.9183, range 0.8421 to 0.9506 |
| CFA's choice, test | 0.8521 (WSCDS of UPrrf102-wt-r5+UPrrf93-wt-r5) | mean 0.8963, range 0.8476 to 0.9409 |
| CFA minus best single | -0.0109, 95% CI [-0.0264, +0.0006] | mean -0.0219, sd 0.0237, range -0.0642 to +0.0055 |
| Verdict | no gain shown | CFA ahead in 1, tied in 0, behind in 10 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 6, worse: 4 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.58, p = 0.144: no gain shown |

Between splits the best single model's test mean NDCG@10 per group moved over 0.1084 and the difference over 0.0696 (one split's 95% interval is 0.0574 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | UPrrf102-wt-r5 (ASC): 0.8630 | yes | WSCDS of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.8521 | -0.0109 [-0.0264, +0.0006] | no gain shown | 3014 of 7750 | 66% |
| 1 | UPrrf102-wt-r5 (ASC): 0.9462 | yes | ARC of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.9409 | -0.0053 [-0.0162, +0.0046] | no gain shown | 3137 of 7875 | 8% |
| 2 | UPrrf93-wt-r5 (ASC): 0.9328 | yes | WSCP of UPrrf93-wt-r5+covidex.r5.d2q.1s.lr+covidex.r5.d2q.2s.lr | 0.9044 | -0.0284 [-0.0641, -0.0041] | worse than the best single model | 3009 of 7750 | 2% |
| 3 | UPrrf102-wt-r5 (ASC): 0.9373 | yes | WSCP of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.9263 | -0.0110 [-0.0285, +0.0050] | no gain shown | 3006 of 7750 | 46% |
| 4 | UPrrf102-wt-r5 (ASC): 0.8421 | yes | ARC of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.8476 | +0.0055 [+0.0003, +0.0124] | beat the best single model | 3004 of 7750 | 78% |
| 5 | UPrrf102-wt-r5 (ASC): 0.9370 | yes | WSCDS of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.9333 | -0.0037 [-0.0073, -0.0009] | worse than the best single model | 2998 of 7750 | 2% |
| 6 | UPrrf102-wt-r5 (ASC): 0.9506 | yes | WRCDS of UPrrf102-wt-r5+covidex.r5.d2q.1s.lr+covidex.r5.d2q.2s.lr | 0.8890 | -0.0615 [-0.1178, -0.0116] | worse than the best single model | 2997 of 7750 | 1% |
| 7 | UPrrf102-wt-r5 (ASC): 0.9242 | yes | WSCP of UPrrf102-wt-r5+UPrrf93-wt-r5+covidex.r5.2s.lr+covidex.r5.d2q.1s.lr+elhuyar_prf_nof99p | 0.8922 | -0.0319 [-0.0978, +0.0175] | no gain shown | 3013 of 7750 | 0% |
| 8 | UPrrf102-wt-r5 (ASC): 0.9295 | yes | ASC of UPrrf102-wt-r5+UPrrf93-wt-r5+covidex.r5.2s.lr+covidex.r5.d2q.1s.lr+covidex.r5.d2q.2s.lr+elhuyar_prf_nof99p | 0.9000 | -0.0295 [-0.0760, +0.0242] | no gain shown | 3012 of 7750 | 1% |
| 9 | UPrrf102-wt-r5 (ASC): 0.9196 | yes | WSCDS of UPrrf102-wt-r5+UPrrf93-wt-r5 | 0.9194 | -0.0002 [-0.0205, +0.0227] | no gain shown | 3012 of 7750 | 59% |
| 10 | UPrrf102-wt-r5 (ASC): 0.9185 | yes | WRCDS of UPrrf102-wt-r5+covidex.r5.d2q.1s.lr+covidex.r5.d2q.2s.lr | 0.8543 | -0.0642 [-0.1183, -0.0121] | worse than the best single model | 3000 of 7750 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: UPrrf102-wt-r5 alone, mean NDCG@10 over all 50 topics | 0.9119 |
| Reproduced here: UPrrf93-wt-r5 alone, mean NDCG@10 over all 50 topics | 0.9071 |
| Reproduced here: covidex.r5.d2q.2s.lr alone, mean NDCG@10 over all 50 topics | 0.8882 |
| Reproduced here: covidex.r5.2s.lr alone, mean NDCG@10 over all 50 topics | 0.8877 |
| Reproduced here: covidex.r5.d2q.1s.lr alone, mean NDCG@10 over all 50 topics | 0.8785 |
| Reproduced here: best single run, chosen on other topics (five folds), mean over all topics | 0.9119 |
| Reproduced here: CFA's choice, chosen on other topics (five folds), mean over all topics | 0.8996 |
| Ours: best single, chosen on training (test part) | 0.8630 |
| Ours: CFA's choice, chosen on training (test part) | 0.8521 |
| Ours over 11 splits: best single, mean | 0.9183 |
| Ours over 11 splits: CFA's choice, mean | 0.8963 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of UPrrf102-wt-r5 | 0.9241 | 0.8630 | [0.7438, 0.9527] | - |
| cfa | WSCDS of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9238 | 0.8521 | [0.7323, 0.9402] | [-0.0264, +0.0006] no gain shown |
| type:ASC | ASC of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9227 | 0.8585 | [0.7392, 0.9474] | [-0.0131, +0.0006] no gain shown |
| type:ARC | ARC of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9235 | 0.8585 | [0.7392, 0.9474] | [-0.0131, +0.0006] no gain shown |
| type:WSCDS | WSCDS of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9238 | 0.8521 | [0.7323, 0.9402] | [-0.0264, +0.0006] no gain shown |
| type:WRCDS | WRCDS of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9233 | 0.8628 | [0.7404, 0.9517] | [-0.0145, +0.0152] no gain shown |
| type:WSCP | WSCP of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9238 | 0.8521 | [0.7323, 0.9402] | [-0.0264, +0.0006] no gain shown |
| type:WRCP | WRCP of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9233 | 0.8628 | [0.7404, 0.9517] | [-0.0145, +0.0152] no gain shown |
| k2 | WSCDS of UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.9238 | 0.8521 | [0.7323, 0.9402] | [-0.0264, +0.0006] no gain shown |
| k3 | ASC of UPrrf93-wt-r5, covidex.r5.2s.lr, elhuyar_prf_nof99p | 0.9136 | 0.8595 | [0.7562, 0.9390] | [-0.0390, +0.0342] no gain shown |
| k4 | WSCDS of UPrrf93-wt-r5, covidex.r5.2s.lr, covidex.r5.d2q.2s.lr, elhuyar_prf_nof99p | 0.9140 | 0.8644 | [0.7566, 0.9439] | [-0.0411, +0.0513] no gain shown |
| k5 | WSCP of UPrrf102-wt-r5, UPrrf93-wt-r5, covidex.r5.2s.lr, covidex.r5.d2q.1s.lr, elhuyar_prf_nof99p | 0.9171 | 0.8665 | [0.7657, 0.9470] | [-0.0450, +0.0572] no gain shown |
| k6 | ASC of UPrrf102-wt-r5, UPrrf93-wt-r5, covidex.r5.2s.lr, covidex.r5.d2q.1s.lr, covidex.r5.d2q.2s.lr, elhuyar_prf_nof99p | 0.9159 | 0.8691 | [0.7712, 0.9480] | [-0.0368, +0.0517] no gain shown |

## Every model

The mean NDCG@10 per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BRPHJ_BM25 |  | 0.7360 | 0.7360 | 0.6518 | 0.6518 | yes |  | 0.0 |
| BRPHJ_bert |  | 0.7477 | 0.7477 | 0.6206 | 0.6206 | yes |  | 0.0 |
| BRPHJ_logistic |  | 0.7426 | 0.7426 | 0.6404 | 0.6404 | yes |  | 0.0 |
| BioInfo-run1 |  | 0.7882 | 0.7882 | 0.6503 | 0.6503 | yes |  | 0.0 |
| BioInfo-run2 |  | 0.7884 | 0.7884 | 0.7079 | 0.7079 | yes |  | 0.0 |
| BioInfo-run3 |  | 0.7874 | 0.7874 | 0.6616 | 0.6616 | yes |  | 0.0 |
| BioInfo-run4 |  | 0.5031 | 0.5031 | 0.4376 | 0.4376 | yes |  | 0.0 |
| BioInfo-run5 |  | 0.4695 | 0.4695 | 0.4508 | 0.4508 | yes |  | 0.0 |
| BioInfo-run6 |  | 0.4801 | 0.4801 | 0.4604 | 0.4604 | yes |  | 0.0 |
| CSIROmedFR |  | 0.7129 | 0.7129 | 0.7043 | 0.7043 | yes |  | 0.0 |
| CSIROmedNIP |  | 0.7167 | 0.7167 | 0.7043 | 0.7043 | yes |  | 0.0 |
| CSIROmedNIR |  | 0.7106 | 0.7106 | 0.6650 | 0.6650 | yes |  | 0.0 |
| CincyMedIR-0-2-3-4 |  | 0.6840 | 0.6840 | 0.6357 | 0.6357 | yes |  | 0.0 |
| CincyMedIR-0-4-1-3 |  | 0.6728 | 0.6728 | 0.6331 | 0.6331 | yes |  | 0.0 |
| CincyMedIR-1 |  | 0.5791 | 0.5791 | 0.5207 | 0.5207 | yes |  | 0.0 |
| CincyMedIR-1-2-1-3 |  | 0.6302 | 0.6302 | 0.6213 | 0.6213 | yes |  | 0.0 |
| CincyMedIR-1-4-1-3 |  | 0.6367 | 0.6367 | 0.6076 | 0.6076 | yes |  | 0.0 |
| CincyMedIR-1-6-4-3 |  | 0.6322 | 0.6322 | 0.6249 | 0.6249 | yes |  | 0.0 |
| CincyMedIR-20-5-4 |  | 0.6820 | 0.6820 | 0.6214 | 0.6214 | yes |  | 0.0 |
| CincyMedIR-s-20-5-4 |  | 0.6770 | 0.6770 | 0.6329 | 0.6329 | yes |  | 0.0 |
| DoRAWithJudgments_1k |  | 0.4343 | 0.4343 | 0.2619 | 0.2619 | yes |  | 0.0 |
| DoRAWithJudgments_6k |  | 0.4482 | 0.4482 | 0.3100 | 0.3100 | yes |  | 0.0 |
| DoRA_MSMARCO_1k |  | 0.3925 | 0.3925 | 0.3980 | 0.3980 | yes |  | 0.0 |
| DoRA_MSMARCO_1k_C |  | 0.3844 | 0.3844 | 0.2418 | 0.2418 | yes |  | 0.0 |
| DoRA_MSMARCO_6k |  | 0.4018 | 0.4018 | 0.2844 | 0.2844 | yes |  | 0.0 |
| DoRA_NO_Judgments_1k |  | 0.3925 | 0.3925 | 0.3980 | 0.3980 | yes |  | 0.0 |
| DoRA_NO_Judgments_6k |  | 0.3640 | 0.3640 | 0.3736 | 0.3736 | yes |  | 0.0 |
| HKPU-BM25-dPRF |  | 0.6792 | 0.6792 | 0.5692 | 0.5692 | yes |  | 0.0 |
| HKPU-Gos1-dPRF |  | 0.6850 | 0.6850 | 0.6494 | 0.6494 | yes |  | 0.0 |
| HKPU-LGD-dPRF |  | 0.6991 | 0.6991 | 0.6360 | 0.6360 | yes |  | 0.0 |
| HKPU-MATF-dPRF |  | 0.7072 | 0.7072 | 0.5647 | 0.5647 | yes |  | 0.0 |
| HKPU-MVD-dPRF |  | 0.6485 | 0.6485 | 0.5601 | 0.5601 | yes |  | 0.0 |
| HKPU-PL2-dPRF |  | 0.6934 | 0.6934 | 0.5673 | 0.5673 | yes |  | 0.0 |
| HKPU-RM3-dPRF |  | 0.7036 | 0.7036 | 0.6282 | 0.6282 | yes |  | 0.0 |
| HKPU-SPUD-dPRF |  | 0.7059 | 0.7059 | 0.5826 | 0.5826 | yes |  | 0.0 |
| MacEwan-base |  | 0.0953 | 0.0953 | 0.0808 | 0.0808 | no |  | 0.0 |
| SFDC-enc45-refus12 |  | 0.7671 | 0.7671 | 0.6754 | 0.6754 | yes |  | 0.0 |
| UIowaS_Run1 |  | 0.8277 | 0.8277 | 0.7280 | 0.7280 | yes |  | 0.0 |
| UIowaS_Run2 |  | 0.8276 | 0.8276 | 0.7282 | 0.7282 | yes |  | 0.0 |
| UIowaS_Run3 |  | 0.8282 | 0.8282 | 0.7299 | 0.7299 | yes |  | 0.0 |
| UPrrf102-r5 |  | 0.8722 | 0.8722 | 0.8057 | 0.8057 | yes |  | 0.0 |
| UPrrf102-wt-r5 |  | 0.9241 | 0.9241 | 0.8630 | 0.8630 | yes | A | 0.0 |
| UPrrf80-r5 |  | 0.7619 | 0.7619 | 0.6664 | 0.6664 | yes |  | 0.0 |
| UPrrf89-r5 |  | 0.7909 | 0.7909 | 0.6960 | 0.6960 | yes |  | 0.0 |
| UPrrf93-r5 |  | 0.8688 | 0.8688 | 0.7943 | 0.7943 | yes |  | 0.0 |
| UPrrf93-wt-r5 |  | 0.9190 | 0.9190 | 0.8595 | 0.8595 | yes | B | 0.0 |
| bm25L1_bilstm_run |  | 0.7630 | 0.7630 | 0.5907 | 0.5907 | yes |  | 0.0 |
| bm25L1_linear_run |  | 0.3702 | 0.3702 | 0.2984 | 0.2984 | yes |  | 0.0 |
| bm25L2_bilstm_run |  | 0.7896 | 0.7896 | 0.6137 | 0.6137 | yes |  | 0.0 |
| bm25L2_linear_run |  | 0.3833 | 0.3833 | 0.3921 | 0.3921 | yes |  | 0.0 |
| bm25L_bilstm_run |  | 0.6868 | 0.6868 | 0.5918 | 0.5918 | yes |  | 0.0 |
| bm25L_bl_run5 |  | 0.5638 | 0.5638 | 0.5141 | 0.5141 | yes |  | 0.0 |
| bm25_bl_run5 |  | 0.5582 | 0.5582 | 0.5260 | 0.5260 | yes |  | 0.0 |
| covidex.r5.1s |  | 0.7843 | 0.7843 | 0.6943 | 0.6943 | yes |  | 0.0 |
| covidex.r5.1s.lr |  | 0.8669 | 0.8669 | 0.8599 | 0.8599 | yes |  | 0.0 |
| covidex.r5.2s |  | 0.8259 | 0.8259 | 0.7580 | 0.7580 | yes |  | 0.0 |
| covidex.r5.2s.lr |  | 0.8961 | 0.8961 | 0.8540 | 0.8540 | yes | C | 0.0 |
| covidex.r5.d2q.1s |  | 0.7970 | 0.7970 | 0.6979 | 0.6979 | yes |  | 0.0 |
| covidex.r5.d2q.1s.lr |  | 0.8802 | 0.8802 | 0.8718 | 0.8718 | yes | D | 0.0 |
| covidex.r5.d2q.2s |  | 0.8442 | 0.8442 | 0.7346 | 0.7346 | yes |  | 0.0 |
| covidex.r5.d2q.2s.lr |  | 0.8938 | 0.8938 | 0.8657 | 0.8657 | yes | E | 0.0 |
| elhuyar_prf_nof99d |  | 0.8717 | 0.8717 | 0.8489 | 0.8489 | yes |  | 0.0 |
| elhuyar_prf_nof99p |  | 0.8791 | 0.8791 | 0.8534 | 0.8534 | yes | F | 0.0 |
| elhuyar_prf_nof9p |  | 0.8421 | 0.8421 | 0.7892 | 0.7892 | yes |  | 0.0 |
| elhuyar_rrf_nof09p |  | 0.8330 | 0.8330 | 0.7695 | 0.7695 | yes |  | 0.0 |
| elhuyar_rrf_nof99p |  | 0.8666 | 0.8666 | 0.8499 | 0.8499 | yes |  | 0.0 |
| fc3-qrel-hidden |  | 0.5758 | 0.5758 | 0.5241 | 0.5241 | yes |  | 0.0 |
| final.qruir.f.txt |  | 0.3469 | 0.3469 | 0.3674 | 0.3674 | yes |  | 0.0 |
| final.qruir.txt |  | 0.6144 | 0.6144 | 0.5137 | 0.5137 | yes |  | 0.0 |
| final.qruir33.txt |  | 0.6018 | 0.6018 | 0.4989 | 0.4989 | yes |  | 0.0 |
| jlbasernd5-jlQErnd5 |  | 0.6856 | 0.6856 | 0.5761 | 0.5761 | yes |  | 0.0 |
| mpiid5_run1 |  | 0.8445 | 0.8445 | 0.8046 | 0.8046 | yes |  | 0.0 |
| mpiid5_run2 |  | 0.8427 | 0.8427 | 0.7895 | 0.7895 | yes |  | 0.0 |
| poznan_baseline |  | 0.6255 | 0.6255 | 0.5378 | 0.5378 | yes |  | 0.0 |
| poznan_rerank1 |  | 0.6047 | 0.6047 | 0.5212 | 0.5212 | yes |  | 0.0 |
| poznan_rerank2 |  | 0.6222 | 0.6222 | 0.5415 | 0.5415 | yes |  | 0.0 |
| r5.d2q.fusion1 |  | 0.6001 | 0.6001 | 0.5082 | 0.5082 | yes |  | 0.0 |
| r5.d2q.fusion2 |  | 0.5994 | 0.5994 | 0.5147 | 0.5147 | yes |  | 0.0 |
| r5.d2q.qqabs |  | 0.5420 | 0.5420 | 0.4615 | 0.4615 | yes |  | 0.0 |
| r5.d2q.rf |  | 0.6754 | 0.6754 | 0.6766 | 0.6766 | yes |  | 0.0 |
| r5.fusion1 |  | 0.5843 | 0.5843 | 0.5260 | 0.5260 | yes |  | 0.0 |
| r5.fusion2 |  | 0.6652 | 0.6652 | 0.5763 | 0.5763 | yes |  | 0.0 |
| r5.qqabs |  | 0.6111 | 0.6111 | 0.5355 | 0.5355 | yes |  | 0.0 |
| r5.rf |  | 0.8084 | 0.8084 | 0.7388 | 0.7388 | yes |  | 0.0 |
| rk_bdl_brx_logit |  | 0.8176 | 0.8176 | 0.7426 | 0.7426 | yes |  | 0.0 |
| rk_bm25_bs |  | 0.7212 | 0.7212 | 0.5744 | 0.5744 | yes |  | 0.0 |
| rk_bm25_dfr_lmd_rrf |  | 0.7383 | 0.7383 | 0.5821 | 0.5821 | yes |  | 0.0 |
| rk_ir_bdl_trf_brx_lm |  | 0.8256 | 0.8256 | 0.6933 | 0.6933 | yes |  | 0.0 |
| rk_ir_bdl_trf_brx_rr |  | 0.8408 | 0.8408 | 0.7755 | 0.7755 | yes |  | 0.0 |
| rk_ir_trf_logit_rr |  | 0.8517 | 0.8517 | 0.7865 | 0.7865 | yes |  | 0.0 |
| rk_trf_brx_rrf |  | 0.8449 | 0.8449 | 0.7828 | 0.7828 | yes |  | 0.0 |
| run1_C_Arf_SciB |  | 0.8603 | 0.8603 | 0.7682 | 0.7682 | yes |  | 0.0 |
| run2_C-Arf_SciB |  | 0.8556 | 0.8556 | 0.7947 | 0.7947 | yes |  | 0.0 |
| sab20.5.1.meta.docs |  | 0.6711 | 0.6711 | 0.5663 | 0.5663 | yes |  | 0.0 |
| sab20.5.2.dfo.metado |  | 0.6691 | 0.6691 | 0.7130 | 0.7130 | yes |  | 0.0 |
| sab20.5.2.meta.docs |  | 0.6746 | 0.6746 | 0.5787 | 0.5787 | yes |  | 0.0 |
| sab20.5.3.dfo |  | 0.7983 | 0.7983 | 0.7075 | 0.7075 | yes |  | 0.0 |
| sab20.5.3.metadocs_m |  | 0.7057 | 0.7057 | 0.6085 | 0.6085 | yes |  | 0.0 |
| sab20.5.4.dfo |  | 0.8422 | 0.8422 | 0.8040 | 0.8040 | yes |  | 0.0 |
| sab20.5.dfo |  | 0.8404 | 0.8404 | 0.7806 | 0.7806 | yes |  | 0.0 |
| sab20.5.metadocs_m |  | 0.7304 | 0.7304 | 0.6345 | 0.6345 | yes |  | 0.0 |
| uab.base |  | 0.4011 | 0.4011 | 0.3881 | 0.3881 | yes |  | 0.0 |
| uab.idf |  | 0.4325 | 0.4325 | 0.3882 | 0.3882 | yes |  | 0.0 |
| ucd_cs_r1 |  | 0.7698 | 0.7698 | 0.7036 | 0.7036 | yes |  | 0.0 |
| ucd_cs_r2 |  | 0.8038 | 0.8038 | 0.7999 | 0.7999 | yes |  | 0.0 |
| ucd_cs_r3 |  | 0.8352 | 0.8352 | 0.7818 | 0.7818 | yes |  | 0.0 |
| udel_fang_ltr_split |  | 0.8743 | 0.8743 | 0.7733 | 0.7733 | yes |  | 0.0 |
| udel_fang_ltr_uni |  | 0.8695 | 0.8695 | 0.7723 | 0.7723 | yes |  | 0.0 |
| udel_fang_nir |  | 0.7592 | 0.7592 | 0.6040 | 0.6040 | yes |  | 0.0 |
| uogTrDPH_QE_RF |  | 0.8282 | 0.8282 | 0.6849 | 0.6849 | yes |  | 0.0 |
| uogTrDPH_QE_RF_CB |  | 0.8660 | 0.8660 | 0.7354 | 0.7354 | yes |  | 0.0 |
| uogTrDPH_QE_RF_SB |  | 0.8409 | 0.8409 | 0.7208 | 0.7208 | yes |  | 0.0 |
| uogTrDPH_QE_RF_SB_B |  | 0.8282 | 0.8282 | 0.6849 | 0.6849 | yes |  | 0.0 |
| uogTrDPH_QE_RF_SB_CB |  | 0.8547 | 0.8547 | 0.7421 | 0.7421 | yes |  | 0.0 |
| uogTrDPH_QE_SB |  | 0.7886 | 0.7886 | 0.6727 | 0.6727 | yes |  | 0.0 |
| uogTrDPH_QE_SB_B |  | 0.7800 | 0.7800 | 0.6760 | 0.6760 | yes |  | 0.0 |
| uogTrDPH_QE_SB_CB |  | 0.8112 | 0.8112 | 0.6790 | 0.6790 | yes |  | 0.0 |
| uw_base1 |  | 0.6019 | 0.6019 | 0.5133 | 0.5133 | yes |  | 0.0 |
| uw_base2 |  | 0.7118 | 0.7118 | 0.6481 | 0.6481 | yes |  | 0.0 |
| uw_crowd1 |  | 0.7761 | 0.7761 | 0.6375 | 0.6375 | yes |  | 0.0 |
| uw_crowd2 |  | 0.7640 | 0.7640 | 0.6499 | 0.6499 | yes |  | 0.0 |
| uw_fb1 |  | 0.7426 | 0.7426 | 0.6978 | 0.6978 | yes |  | 0.0 |
| uw_fb2 |  | 0.7374 | 0.7374 | 0.6872 | 0.6872 | yes |  | 0.0 |
| xj4wang_run1 |  | 0.7824 | 0.7824 | 0.6107 | 0.6107 | yes |  | 0.0 |
| xj4wang_run2 |  | 0.7752 | 0.7752 | 0.5618 | 0.5618 | yes |  | 0.0 |
| xj4wang_run3 |  | 0.7824 | 0.7824 | 0.6107 | 0.6107 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | UPrrf102-wt-r5, covidex.r5.2s.lr | 0.0023 | ARC | +0.0169 |
| BC | UPrrf93-wt-r5, covidex.r5.2s.lr | 0.0023 | ARC | +0.0172 |
| AF | UPrrf102-wt-r5, elhuyar_prf_nof99p | 0.0022 | WSCP | +0.0023 |
| BF | UPrrf93-wt-r5, elhuyar_prf_nof99p | 0.0022 | WRCDS | +0.0064 |
| AD | UPrrf102-wt-r5, covidex.r5.d2q.1s.lr | 0.0021 | ARC | -0.0033 |
| AE | UPrrf102-wt-r5, covidex.r5.d2q.2s.lr | 0.0021 | WSCDS | +0.0014 |
| BD | UPrrf93-wt-r5, covidex.r5.d2q.1s.lr | 0.0021 | WSCDS | -0.0042 |
| BE | UPrrf93-wt-r5, covidex.r5.d2q.2s.lr | 0.0021 | ARC | -0.0054 |
| EF | covidex.r5.d2q.2s.lr, elhuyar_prf_nof99p | 0.0017 | ASC | -0.0057 |
| CF | covidex.r5.2s.lr, elhuyar_prf_nof99p | 0.0016 | WSCDS | +0.0046 |
| DF | covidex.r5.d2q.1s.lr, elhuyar_prf_nof99p | 0.0016 | WSCDS | -0.0090 |
| CD | covidex.r5.2s.lr, covidex.r5.d2q.1s.lr | 0.0012 | ASC | +0.0041 |
| CE | covidex.r5.2s.lr, covidex.r5.d2q.2s.lr | 0.0011 | ASC | -0.0030 |
| AB | UPrrf102-wt-r5, UPrrf93-wt-r5 | 0.0006 | WSCDS | -0.0109 |
| DE | covidex.r5.d2q.1s.lr, covidex.r5.d2q.2s.lr | 0.0005 | WSCDS | +0.0068 |

## Notes

- A run's score for an article it did not place in its top 100 is 0, the bottom of its list. This is the convention of CombSUM and CombMNZ, the fusion methods this literature compares against, and both are run below on the same test topics.
- The 126 runs are not 126 independent ideas: a team could submit up to eight, and a team's runs usually differ only in one setting, so many pairs should be close in cognitive diversity.
- Round 5 is residual: the articles judged in rounds 1 to 4 were removed from the collection, so a run's list holds only articles that had not been judged before. NDCG@10 here uses round 5's own judgements and counts an unjudged article as not relevant, as the round's own evaluation does.
- The best single system here is not a retrieval system: the UPrrf runs are themselves reciprocal rank fusions of about a hundred runs, built by their team for the competition. So 'the best single system' already fuses more systems than CFA selects from, which is the hardest benchmark in the catalogue: the comparison is fusion against fusion, not fusion against one retrieval function.
- Rounds 1 to 4 are archived the same way and can be added later; round 5 is the largest and the one the overview paper reports on.
- NDCG@10 here is computed inside each topic's candidate list (the union of the runs' top 100) and the ideal ranking is taken from that same list, so these numbers sit above the round's official NDCG@10, which takes the ideal from every judged article. Every system and every combination is scored the same way, so the comparisons in this report are sound; the absolute values are not the competition's own.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

## Against the fusion methods of the retrieval literature

On the 10 test topics, every method over the same 126 runs. CombSUM is the mean of the runs' scores and reciprocal rank fusion the sum of 1/(60 + rank) over the runs that returned the article; neither chooses anything on the training topics, while CFA chooses its combination there.

| Method | NDCG@10 |
|---|---|
| best single run (UPrrf102-wt-r5) | 0.8630 |
| CombSUM | 0.8093 |
| reciprocal rank fusion | 0.7968 |
| CFA's choice (WSCDS of UPrrf102-wt-r5+UPrrf93-wt-r5) | 0.8521 |

Taking all 126 runs and averaging them, as CombSUM and reciprocal rank fusion do, is worse than the best run by 0.0537 and 0.0663; CFA, which picks 2 runs out of the 126 on the training topics, closes most of that gap (+0.0428 against CombSUM) but still does not reach the best run. The reason is in the names: the UPrrf runs are reciprocal rank fusions of about a hundred runs each, built by one team on the whole pool, so the benchmark CFA is measured against here is itself a fusion of more systems than CFA selects from.

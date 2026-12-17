# MED-41: Weekly influenza hospital admissions per jurisdiction, 8 FluSight teams

Run 2026-12-14 20:08 (0.01 min). 18,298 rows. Measure: MAE (lower is better). 8 ready-made scoring systems.

Paper to compare with: Mathis S.M. et al. (2024). Evaluation of FluSight influenza forecasting in the 2021-22 and 2022-23 seasons with a new target laboratory-confirmed influenza hospitalizations. Nature Communications 15, 6289

## What was done, in order

1. **Split.** Time order: the 2023-24 and 2024-25 seasons choose, the 2025-26 season tests (whole forecast dates drawn in the bootstrap): 12,266 training items and 6,032 test items.
2. **Score.** The median forecasts of 8 FluSight teams, 0 to 3 weeks ahead; a missing forecast (4.4% of them) is the mean of the teams that answered. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 225.4821; 8 of 8 models beat it. Cognitive diversity of the 28 pairs, sorted: the knee is at pair 4 of 28; 5 candidates; kept (the candidates and the best of the rest): A = CEPH-Rtrend_fluH, B = CU-ensemble, C = MIGHTE-Nsemble, D = PSI-PROF, E = UMass-flusion, F = UVAFluX-Ensemble. The best single model (UMass-flusion) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 29 groups of items that belong together).

## Answer

- Best single model (chosen on training): **UMass-flusion** (score form): training 99.0411, test **93.7407**.
- CFA's choice (chosen on training): **WSCDS of ABE** (CEPH-Rtrend_fluH, CU-ensemble, UMass-flusion): training 96.1676, test **95.0776**.
- No skill on the test part (the training median): 185.7173.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-6.8231, +3.8690]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 93.7407 (UMass-flusion), best combination 92.2327 (WSCP of AE).

On the test part, 3 of 342 combinations score better than the best single model, and 15 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 57 | 0 of 57 |
| Diversity strength | 1 of 57 | 0 of 57 |
| Performance | 1 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: FluSight-ensemble (the hub's median of all teams), test MAE of its median | 95.498 |
| Reproduced here: FluSight-baseline (flat), test MAE of its median | 123.163 |
| Ours: best single, chosen on training (test part) | 93.7407 |
| Ours: CFA's choice, chosen on training (test part) | 95.0776 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of UMass-flusion | 99.0411 | 93.7407 | [60.6239, 129.5212] | - |
| cfa | WSCDS of CEPH-Rtrend_fluH, CU-ensemble, UMass-flusion | 96.1676 | 95.0776 | [59.3214, 132.9748] | [-6.8231, +3.8690] no gain shown |
| type:ASC | ASC of CEPH-Rtrend_fluH, UMass-flusion | 96.2439 | 92.3087 | [60.5907, 126.0510] | [-2.3351, +5.6036] no gain shown |
| type:ARC | ARC of CEPH-Rtrend_fluH, CU-ensemble, MIGHTE-Nsemble, UMass-flusion, UVAFluX-Ensemble | 221.0198 | 209.9835 | [184.4597, 237.1887] | [-129.8777, -100.3523] worse than the best single model |
| type:WSCDS | WSCDS of CEPH-Rtrend_fluH, CU-ensemble, UMass-flusion | 96.1676 | 95.0776 | [59.3214, 132.9748] | [-6.8231, +3.8690] no gain shown |
| type:WRCDS | WRCDS of CEPH-Rtrend_fluH, CU-ensemble, MIGHTE-Nsemble, UMass-flusion, UVAFluX-Ensemble | 221.1094 | 209.8853 | [184.2139, 237.2080] | [-129.6782, -100.4376] worse than the best single model |
| type:WSCP | WSCP of CEPH-Rtrend_fluH, UMass-flusion | 96.2110 | 92.2327 | [60.5297, 125.9921] | [-2.1213, +5.5699] no gain shown |
| type:WRCP | WRCP of CEPH-Rtrend_fluH, CU-ensemble, MIGHTE-Nsemble, UMass-flusion, UVAFluX-Ensemble | 221.0615 | 209.7962 | [184.2100, 237.1604] | [-129.6012, -100.3458] worse than the best single model |
| k2 | WSCP of CEPH-Rtrend_fluH, UMass-flusion | 96.2110 | 92.2327 | [60.5297, 125.9921] | [-2.1213, +5.5699] no gain shown |
| k3 | WSCDS of CEPH-Rtrend_fluH, CU-ensemble, UMass-flusion | 96.1676 | 95.0776 | [59.3214, 132.9748] | [-6.8231, +3.8690] no gain shown |
| k4 | WSCDS of CEPH-Rtrend_fluH, CU-ensemble, PSI-PROF, UMass-flusion | 96.9191 | 100.1040 | [62.6462, 140.8227] | [-13.6904, +0.0293] no gain shown |
| k5 | WSCP of CEPH-Rtrend_fluH, CU-ensemble, MIGHTE-Nsemble, PSI-PROF, UMass-flusion | 97.7772 | 101.8296 | [61.9942, 145.2631] | [-18.4083, +0.7195] no gain shown |
| k6 | WSCP of CEPH-Rtrend_fluH, CU-ensemble, MIGHTE-Nsemble, PSI-PROF, UMass-flusion, UVAFluX-Ensemble | 99.0123 | 109.7428 | [67.1149, 157.6395] | [-39.9366, -1.0997] worse than the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| CEPH-Rtrend_fluH |  | 104.2416 | 222.8689 | 101.6051 | 207.5630 | yes | A | 0.0 |
| CMU-TimeSeries |  | 113.1348 | 223.8837 | 99.8813 | 212.2585 | yes |  | 0.0 |
| CU-ensemble |  | 108.7472 | 223.0139 | 111.1007 | 216.7087 | yes | B | 0.0 |
| MIGHTE-Nsemble |  | 117.1906 | 223.7054 | 117.0725 | 214.9997 | yes | C | 0.0 |
| PSI-PROF |  | 110.4355 | 224.1116 | 130.5719 | 218.8381 | yes | D | 0.0 |
| UMass-flusion |  | 99.0411 | 223.0383 | 93.7407 | 212.9042 | yes | E | 0.0 |
| UMass-trends_ensemble |  | 125.5302 | 226.8252 | 133.9132 | 214.3473 | yes |  | 0.0 |
| UVAFluX-Ensemble |  | 123.5684 | 224.8600 | 174.4759 | 206.9600 | yes | F | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | CEPH-Rtrend_fluH, CMU-TimeSeries, CU-ensemble, MIGHTE-Nsemble, UMass-flusion, UVAFluX-Ensemble | UMass-flusion (ASC): 224.4386 | WSCP of CEPH-Rtrend_fluH+UMass-flusion: 217.5245 | [-3.6636, +16.6557] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | CEPH-Rtrend_fluH, MIGHTE-Nsemble | 0.0187 | WSCP | +1.6598 |
| CF | MIGHTE-Nsemble, UVAFluX-Ensemble | 0.0148 | WSCP | -18.6685 |
| AE | CEPH-Rtrend_fluH, UMass-flusion | 0.0135 | WSCP | +1.5080 |
| AB | CEPH-Rtrend_fluH, CU-ensemble | 0.0116 | WSCDS | +2.1652 |
| CD | MIGHTE-Nsemble, PSI-PROF | 0.0111 | WSCP | -2.2790 |
| EF | UMass-flusion, UVAFluX-Ensemble | 0.0095 | WSCP | -30.0224 |
| BF | CU-ensemble, UVAFluX-Ensemble | 0.0093 | WSCP | -24.1639 |
| BC | CU-ensemble, MIGHTE-Nsemble | 0.0093 | WSCP | +2.5031 |
| AD | CEPH-Rtrend_fluH, PSI-PROF | 0.0082 | WSCDS | -4.3181 |
| CE | MIGHTE-Nsemble, UMass-flusion | 0.0066 | WSCP | -7.0489 |
| DE | PSI-PROF, UMass-flusion | 0.0062 | WSCDS | -13.4837 |
| BE | CU-ensemble, UMass-flusion | 0.0058 | WSCP | -3.9024 |
| AF | CEPH-Rtrend_fluH, UVAFluX-Ensemble | 0.0056 | WSCDS | -25.1385 |
| DF | PSI-PROF, UVAFluX-Ensemble | 0.0054 | WSCP | -14.1343 |
| BD | CU-ensemble, PSI-PROF | 0.0050 | WSCDS | -4.7546 |

## Notes

- The paper evaluated the 2021-22 and 2022-23 seasons, with the weighted interval score of every quantile; these are the hub's later seasons, and only the median forecast (absolute error of the median, the paper's point measure) is fused.
- Jurisdiction sizes differ a hundredfold, so large states weigh most in the mean absolute error, as in the paper's scores.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the hub's ensemble

FluSight-ensemble (the median of every team's quantiles, built by the hub each week) on the 5,824 test items it forecast:

| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |
|---|---|---|---|
| FluSight-ensemble | 95.498 | - | - |
| CFA's choice (WSCDS of CEPH-Rtrend_fluH+CU-ensemble+UMass-flusion) | 97.783 | -2.285 [-15.802, +11.557] | no gain shown |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 6,032 test items: -1.8009 [-6.8460, +3.5819]: no gain shown. Best single system, chosen on training: UMass-flusion (ASC), 83.1765; CFA's choice: WSCP of CEPH-Rtrend_fluH+UMass-flusion, 84.9775.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| FluSight-ensemble | 5,824 | 95.4978 | +9.6470 [+2.0960, +19.6461] | +7.7817 [-2.1371, +18.4154] | no gain shown |

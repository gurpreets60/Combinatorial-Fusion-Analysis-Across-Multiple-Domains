# MED-40: Weekly COVID-19 hospital admissions per jurisdiction, 5 forecasting teams

Run 2026-12-14 20:08 (0.01 min). 20,800 rows. Measure: MAE (lower is better). 5 ready-made scoring systems.

Paper to compare with: Cramer E.Y. et al. (2022). Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proceedings of the National Academy of Sciences 119(15), e2113561119

## What was done, in order

1. **Split.** Time order: forecast dates in 2024 and 2025 choose (targets reported before 2026 only), forecast dates in 2026 test (whole forecast dates drawn in the bootstrap): 10,920 training items and 9,880 test items.
2. **Score.** The median forecasts of 5 teams of the COVID-19 Forecast Hub, 0 to 3 weeks ahead; a missing forecast (8.3% of them) is the mean of the teams that answered. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 120.9055; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates and the best of the rest): A = CEPH-Rtrend_covid, B = CMU-TimeSeries, C = OHT_JHU-nbxd, D = UMass-ar6_pooled, E = UMass-gbqr. The best single model (UMass-ar6_pooled) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 49 groups of items that belong together).

## Answer

- Best single model (chosen on training): **UMass-ar6_pooled** (score form): training 45.2527, test **24.2571**.
- CFA's choice (chosen on training): **WSCDS of CD** (OHT_JHU-nbxd, UMass-ar6_pooled): training 42.4404, test **22.2242**.
- No skill on the test part (the training median): 71.4343.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.4411, +3.2883]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 24.2571 (UMass-ar6_pooled), best combination 21.9059 (WSCP of BCD).

On the test part, 58 of 156 combinations score better than the best single model, and 68 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 20 of 26 | 0 of 26 |
| Diversity strength | 18 of 26 | 0 of 26 |
| Performance | 20 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: CovidHub-ensemble (the hub's median of all teams), test MAE of its median | 18.164 |
| Reproduced here: CovidHub-baseline (flat), test MAE of its median | 20.97 |
| Ours: best single, chosen on training (test part) | 24.2571 |
| Ours: CFA's choice, chosen on training (test part) | 22.2242 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of UMass-ar6_pooled | 45.2527 | 24.2571 | [21.1469, 27.9882] | - |
| cfa | WSCDS of OHT_JHU-nbxd, UMass-ar6_pooled | 42.4404 | 22.2242 | [18.4604, 26.9643] | [+0.4411, +3.2883] beat the best single model |
| type:ASC | ASC of OHT_JHU-nbxd, UMass-ar6_pooled, UMass-gbqr | 42.6934 | 22.3733 | [18.8063, 26.9270] | [+0.4836, +2.9603] beat the best single model |
| type:ARC | ARC of CEPH-Rtrend_covid, CMU-TimeSeries, OHT_JHU-nbxd, UMass-gbqr | 99.7578 | 79.2554 | [76.1962, 82.9114] | [-57.3958, -52.4514] worse than the best single model |
| type:WSCDS | WSCDS of OHT_JHU-nbxd, UMass-ar6_pooled | 42.4404 | 22.2242 | [18.4604, 26.9643] | [+0.4411, +3.2883] beat the best single model |
| type:WRCDS | WRCDS of CEPH-Rtrend_covid, CMU-TimeSeries, OHT_JHU-nbxd | 99.7388 | 77.8785 | [74.6651, 81.9787] | [-56.0338, -51.0817] worse than the best single model |
| type:WSCP | WSCP of OHT_JHU-nbxd, UMass-ar6_pooled | 42.6330 | 22.3566 | [18.5228, 27.2691] | [+0.0718, +3.3254] beat the best single model |
| type:WRCP | WRCP of CEPH-Rtrend_covid, CMU-TimeSeries, OHT_JHU-nbxd, UMass-gbqr | 99.7649 | 79.1468 | [76.0863, 82.8419] | [-57.2786, -52.3444] worse than the best single model |
| k2 | WSCDS of OHT_JHU-nbxd, UMass-ar6_pooled | 42.4404 | 22.2242 | [18.4604, 26.9643] | [+0.4411, +3.2883] beat the best single model |
| k3 | WSCDS of OHT_JHU-nbxd, UMass-ar6_pooled, UMass-gbqr | 42.6394 | 22.3582 | [18.9146, 26.8792] | [+0.6869, +2.8556] beat the best single model |
| k4 | WSCP of CMU-TimeSeries, OHT_JHU-nbxd, UMass-ar6_pooled, UMass-gbqr | 43.0917 | 22.0648 | [18.7635, 26.3869] | [+1.0862, +3.1658] beat the best single model |
| k5 | WSCP of CEPH-Rtrend_covid, CMU-TimeSeries, OHT_JHU-nbxd, UMass-ar6_pooled, UMass-gbqr | 43.5556 | 22.3450 | [19.1962, 26.4692] | [+0.8428, +2.8613] beat the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| CEPH-Rtrend_covid |  | 56.0819 | 102.4611 | 31.3268 | 76.9801 | yes | A | 0.0 |
| CMU-TimeSeries |  | 54.2480 | 100.5038 | 28.3833 | 79.8477 | yes | B | 0.0 |
| OHT_JHU-nbxd |  | 51.2647 | 101.7921 | 28.5121 | 76.8009 | yes | C | 0.0 |
| UMass-ar6_pooled |  | 45.2527 | 100.9165 | 24.2571 | 79.6333 | yes | D | 0.0 |
| UMass-gbqr |  | 46.7578 | 101.0354 | 25.5052 | 83.4239 | yes | E | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | CEPH-Rtrend_covid, CMU-TimeSeries, OHT_JHU-nbxd, UMass-ar6_pooled, UMass-gbqr | UMass-ar6_pooled (ASC): 45.1885 | WSCDS of OHT_JHU-nbxd+UMass-ar6_pooled: 44.8281 | [-3.1463, +3.8790] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | CEPH-Rtrend_covid, UMass-ar6_pooled | 0.0455 | WSCP | -0.4362 |
| BD | CMU-TimeSeries, UMass-ar6_pooled | 0.0351 | WSCP | +0.4892 |
| AE | CEPH-Rtrend_covid, UMass-gbqr | 0.0340 | WSCP | -0.1430 |
| AC | CEPH-Rtrend_covid, OHT_JHU-nbxd | 0.0336 | ASC | +3.5209 |
| BE | CMU-TimeSeries, UMass-gbqr | 0.0239 | WSCP | +1.3921 |
| BC | CMU-TimeSeries, OHT_JHU-nbxd | 0.0235 | WSCP | +4.6573 |
| CD | OHT_JHU-nbxd, UMass-ar6_pooled | 0.0128 | WSCDS | +2.0329 |
| DE | UMass-ar6_pooled, UMass-gbqr | 0.0117 | WSCDS | +0.0907 |
| AB | CEPH-Rtrend_covid, CMU-TimeSeries | 0.0111 | WSCP | +1.8884 |
| CE | OHT_JHU-nbxd, UMass-gbqr | 0.0038 | WSCP | +2.3229 |

## Notes

- The paper evaluated deaths in 2020-2021 with the weighted interval score of every quantile; the hub now forecasts hospital admissions, and only the median forecast (absolute error of the median, one of the paper's two measures) is fused.
- Jurisdiction sizes differ a hundredfold, so large states weigh most in the mean absolute error, as in the paper's scores.
- A check added after the main run (teams with at least 90% of the forecasts) left only two teams: here teams with at least 80% are fused, three more.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the hub's ensemble

CovidHub-ensemble (the median of every team's quantiles, built by the hub each week) on the 9,880 test items it forecast:

| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |
|---|---|---|---|
| CovidHub-ensemble | 18.164 | - | - |
| CFA's choice (WSCDS of OHT_JHU-nbxd+UMass-ar6_pooled) | 22.224 | -4.060 [-6.542, -1.860] | worse than the ensemble |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 9,880 test items: +0.9190 [-0.2894, +2.0212]: no gain shown. Best single system, chosen on training: UMass-ar6_pooled (ASC), 21.4428; CFA's choice: WSCDS of OHT_JHU-nbxd+UMass-ar6_pooled, 20.5238.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| CovidHub-ensemble | 9,880 | 18.1639 | -3.2789 [-4.8892, -1.7464] | -2.3599 [-4.1332, -1.0139] | worse than CovidHub-ensemble |

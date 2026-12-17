# MED-40: Weekly COVID-19 hospital admissions per jurisdiction, 2 forecasting teams

Run 2026-12-14 20:08 (0.01 min). 20,800 rows. Measure: MAE (lower is better). 2 ready-made scoring systems.

Paper to compare with: Cramer E.Y. et al. (2022). Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. Proceedings of the National Academy of Sciences 119(15), e2113561119

## What was done, in order

1. **Split.** Time order: forecast dates in 2024 and 2025 choose (targets reported before 2026 only), forecast dates in 2026 test (whole forecast dates drawn in the bootstrap): 10,920 training items and 9,880 test items.
2. **Score.** The median forecasts of 2 teams of the COVID-19 Forecast Hub, 0 to 3 weeks ahead; a missing forecast (3.5% of them) is the mean of the teams that answered. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 120.9055; 2 of 2 models beat it. Cognitive diversity of the 1 pairs, sorted: the knee is at pair 1 of 1; 2 candidates; kept (the candidates and the best of the rest): A = CEPH-Rtrend_covid, B = CMU-TimeSeries. The best single model (CMU-TimeSeries) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 49 groups of items that belong together).

## Answer

- Best single model (chosen on training): **CMU-TimeSeries** (score form): training 54.2480, test **28.3833**.
- CFA's choice (chosen on training): **WSCP of AB** (CEPH-Rtrend_covid, CMU-TimeSeries): training 51.1579, test **26.4949**.
- No skill on the test part (the training median): 71.4343.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+1.1773, +2.5834]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 28.3833 (CMU-TimeSeries), best combination 26.4949 (WSCP of AB).

On the test part, 3 of 6 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 1 | 0 of 1 |
| Diversity strength | 1 of 1 | 0 of 1 |
| Performance | 1 of 1 | 0 of 1 |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: CovidHub-ensemble (the hub's median of all teams), test MAE of its median | 18.164 |
| Reproduced here: CovidHub-baseline (flat), test MAE of its median | 20.97 |
| Ours: best single, chosen on training (test part) | 28.3833 |
| Ours: CFA's choice, chosen on training (test part) | 26.4949 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of CMU-TimeSeries | 54.2480 | 28.3833 | [26.0529, 31.2561] | - |
| cfa | WSCP of CEPH-Rtrend_covid, CMU-TimeSeries | 51.1579 | 26.4949 | [24.2929, 29.3132] | [+1.1773, +2.5834] beat the best single model |
| type:ASC | ASC of CEPH-Rtrend_covid, CMU-TimeSeries | 51.1589 | 26.5169 | [24.3140, 29.3408] | [+1.1424, +2.5792] beat the best single model |
| type:ARC | ARC of CEPH-Rtrend_covid, CMU-TimeSeries | 100.7254 | 78.8392 | [75.9070, 82.2718] | [-52.8109, -48.0953] worse than the best single model |
| type:WSCDS | WSCDS of CEPH-Rtrend_covid, CMU-TimeSeries | 51.1589 | 26.5169 | [24.3140, 29.3408] | [+1.1424, +2.5792] beat the best single model |
| type:WRCDS | WRCDS of CEPH-Rtrend_covid, CMU-TimeSeries | 100.7254 | 78.8392 | [75.9070, 82.2718] | [-52.8109, -48.0953] worse than the best single model |
| type:WSCP | WSCP of CEPH-Rtrend_covid, CMU-TimeSeries | 51.1579 | 26.4949 | [24.2929, 29.3132] | [+1.1773, +2.5834] beat the best single model |
| type:WRCP | WRCP of CEPH-Rtrend_covid, CMU-TimeSeries | 100.7405 | 78.8114 | [75.8756, 82.2487] | [-52.7883, -48.0672] worse than the best single model |
| k2 | WSCP of CEPH-Rtrend_covid, CMU-TimeSeries | 51.1579 | 26.4949 | [24.2929, 29.3132] | [+1.1773, +2.5834] beat the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| CEPH-Rtrend_covid |  | 56.0819 | 102.4611 | 31.3268 | 76.9801 | yes | A | 0.0 |
| CMU-TimeSeries |  | 54.2480 | 100.5038 | 28.3833 | 79.8477 | yes | B | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | CEPH-Rtrend_covid, CMU-TimeSeries | CEPH-Rtrend_covid (ASC): 48.2268 | WSCP of CEPH-Rtrend_covid+CMU-TimeSeries: 43.0930 | [+2.5503, +7.3913] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | CEPH-Rtrend_covid, CMU-TimeSeries | 0.0111 | WSCP | +1.8884 |

## Notes

- The paper evaluated deaths in 2020-2021 with the weighted interval score of every quantile; the hub now forecasts hospital admissions, and only the median forecast (absolute error of the median, one of the paper's two measures) is fused.
- Jurisdiction sizes differ a hundredfold, so large states weigh most in the mean absolute error, as in the paper's scores.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Against the hub's ensemble

CovidHub-ensemble (the median of every team's quantiles, built by the hub each week) on the 9,880 test items it forecast:

| Test part | MAE | Better than the ensemble by (95% CI) | Verdict |
|---|---|---|---|
| CovidHub-ensemble | 18.164 | - | - |
| CFA's choice (WSCP of CEPH-Rtrend_covid+CMU-TimeSeries) | 26.495 | -8.331 [-9.587, -6.973] | worse than the ensemble |

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 9,880 test items: -0.0816 [-0.9440, +0.9401]: no gain shown. Best single system, chosen on training: CMU-TimeSeries (ARC), 19.4732; CFA's choice: ARC of CEPH-Rtrend_covid+CMU-TimeSeries, 19.5548.

| Against | Items | MAE of the benchmark | Best single system: better by (95% CI) | CFA's choice: better by (95% CI) | CFA's verdict |
|---|---|---|---|---|---|
| CovidHub-ensemble | 9,880 | 18.1639 | -1.3092 [-3.0927, +0.1408] | -1.3908 [-2.5194, -0.4242] | worse than CovidHub-ensemble |

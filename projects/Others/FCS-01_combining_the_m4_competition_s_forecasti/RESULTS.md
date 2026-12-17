# FCS-01: The M4 competition's 100,000 series from 61 methods' point forecasts

Run 2026-12-14 20:44 (0.58 min). 1,277,717 rows. Measure: OWA (M4: sMAPE and MASE relative to Naive 2), every series counting the same (lower is better). 61 ready-made scoring systems.

Paper to compare with: Makridakis S., Spiliotis E., Assimakopoulos V. (2020). The M4 Competition: 100,000 time series and 61 forecasting methods. International Journal of Forecasting 36(1), 54-74

## What was done, in order

1. **Split.** One random split (seed 0): 80,000 training and 20,000 test series; none is divided.
2. **Score.** The point forecasts of the M4 competition's 61 methods (submissions, benchmarks and standards); a missing forecast (0.000% of them) is the mean of the methods that gave one. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the series, then averaged.
3. **Choose (training part only).** Chance level of OWA (M4: sMAPE and MASE relative to Naive 2), every series counting the same: 1.0005; 36 of 61 models beat it. Cognitive diversity of the 630 pairs, sorted: the knee is at pair 60 of 630; 36 candidates; kept (the best performers of the candidates): A = 036 Petropoulos, B = 069 Fiorucci, C = 072 Jaganathan, D = 118 Smyl, E = 237 Pawlikowski, F = 245 Montero-Manso. The best single model (118 Smyl) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **118 Smyl** (score form): training 0.8213, test **0.8192**.
- CFA's choice (chosen on training): **WSCP of DE** (118 Smyl, 237 Pawlikowski): training 0.8139, test **0.8109**.
- No skill on the test part (random scores): 0.9981.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0054, +0.0111]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8192 (118 Smyl), best combination 0.8109 (WSCP of DE).

On the test part, 89 of 342 combinations score better than the best single model, and 167 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 31 of 57 | 0 of 57 |
| Diversity strength | 27 of 57 | 0 of 57 |
| Performance | 31 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| MASE: mean absolute scaled error (official OWA) | nan |
| 118 (official OWA) | 0.8208548754209313 |
| 245 (official OWA) | 0.8377020377296039 |
| 237 (official OWA) | 0.8412612873787163 |
| 72 (official OWA) | 0.8419665561111417 |
| Reproduced here: 118 Smyl: OWA over all series (official 0.8209) | 0.8209 |
| Reproduced here: 245 Montero-Manso: OWA over all series (official 0.8377) | 0.8377 |
| Reproduced here: 237 Pawlikowski: OWA over all series (official 0.8413) | 0.8413 |
| Reproduced here: 072 Jaganathan: OWA over all series (official 0.8420) | 0.842 |
| Reproduced here: 069 Fiorucci: OWA over all series (official 0.8426) | 0.8426 |
| Reproduced here: 036 Petropoulos: OWA over all series (official 0.8475) | 0.8475 |
| Reproduced here: best single method, chosen on other series (five folds), OWA over all series | 0.8209 |
| Reproduced here: CFA's choice, chosen on other series (five folds), OWA over all series | 0.814 |
| Ours: best single, chosen on training (test part) | 0.8192 |
| Ours: CFA's choice, chosen on training (test part) | 0.8109 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of 118 Smyl | 0.8213 | 0.8192 | [0.8067, 0.8327] | - |
| cfa | WSCP of 118 Smyl, 237 Pawlikowski | 0.8139 | 0.8109 | [0.7985, 0.8247] | [+0.0054, +0.0111] beat the best single model |
| type:ASC | ASC of 118 Smyl, 237 Pawlikowski | 0.8141 | 0.8110 | [0.7986, 0.8249] | [+0.0053, +0.0110] beat the best single model |
| type:ARC | ARC of 118 Smyl, 237 Pawlikowski | 0.8277 | 0.8245 | [0.8125, 0.8383] | [-0.0081, -0.0027] worse than the best single model |
| type:WSCDS | WSCDS of 118 Smyl, 237 Pawlikowski | 0.8143 | 0.8112 | [0.7987, 0.8250] | [+0.0050, +0.0109] beat the best single model |
| type:WRCDS | WRCDS of 118 Smyl, 237 Pawlikowski | 0.8276 | 0.8245 | [0.8125, 0.8383] | [-0.0080, -0.0027] worse than the best single model |
| type:WSCP | WSCP of 118 Smyl, 237 Pawlikowski | 0.8139 | 0.8109 | [0.7985, 0.8247] | [+0.0054, +0.0111] beat the best single model |
| type:WRCP | WRCP of 118 Smyl, 237 Pawlikowski | 0.8277 | 0.8245 | [0.8125, 0.8383] | [-0.0081, -0.0027] worse than the best single model |
| k2 | WSCP of 118 Smyl, 237 Pawlikowski | 0.8139 | 0.8109 | [0.7985, 0.8247] | [+0.0054, +0.0111] beat the best single model |
| k3 | WSCP of 118 Smyl, 237 Pawlikowski, 245 Montero-Manso | 0.8146 | 0.8115 | [0.7992, 0.8247] | [+0.0046, +0.0108] beat the best single model |
| k4 | WSCP of 072 Jaganathan, 118 Smyl, 237 Pawlikowski, 245 Montero-Manso | 0.8163 | 0.8130 | [0.8006, 0.8266] | [+0.0029, +0.0096] beat the best single model |
| k5 | WSCP of 069 Fiorucci, 072 Jaganathan, 118 Smyl, 237 Pawlikowski, 245 Montero-Manso | 0.8185 | 0.8147 | [0.8025, 0.8281] | [+0.0010, +0.0080] beat the best single model |
| k6 | WSCP of 036 Petropoulos, 069 Fiorucci, 072 Jaganathan, 118 Smyl, 237 Pawlikowski, 245 Montero-Manso | 0.8214 | 0.8174 | [0.8053, 0.8309] | [-0.0019, +0.0054] no gain shown |

## Every model

The OWA (M4: sMAPE and MASE relative to Naive 2), every series counting the same of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| 005 Spiliotis |  | 0.8742 | 0.8877 | 0.8710 | 0.8850 | yes |  | 0.0 |
| 009 Yapar G. |  | 1.3817 | 1.3823 | 1.3817 | 1.3818 | no |  | 0.0 |
| 024 Reilly |  | 0.9991 | 1.0048 | 0.9875 | 0.9919 | yes |  | 0.0 |
| 030 Wainwright |  | 0.9639 | 0.9749 | 0.9538 | 0.9640 | yes |  | 0.0 |
| 036 Petropoulos |  | 0.8485 | 0.8586 | 0.8437 | 0.8538 | yes | A | 0.0 |
| 039 Pedregal |  | 0.8692 | 0.8830 | 0.8665 | 0.8810 | yes |  | 0.0 |
| 043 Bontempi |  | 1.0543 | 1.0747 | 1.0062 | 1.0193 | no |  | 0.0 |
| 069 Fiorucci |  | 0.8437 | 0.8488 | 0.8382 | 0.8428 | yes | B | 0.0 |
| 070 Mohamed |  | 1.1894 | 1.1812 | 1.1940 | 1.1858 | no |  | 0.0 |
| 072 Jaganathan |  | 0.8429 | 0.8549 | 0.8381 | 0.8497 | yes | C | 0.0 |
| 078 Shaub |  | 0.8613 | 0.8650 | 0.8561 | 0.8597 | yes |  | 0.0 |
| 082 Talagala |  | 0.9160 | 0.9221 | 0.9193 | 0.9257 | yes |  | 0.0 |
| 091 Mukhopadhyay |  | 1.4792 | 1.5056 | 1.4871 | 1.5119 | no |  | 0.0 |
| 104 Dantas |  | 0.8974 | 0.9096 | 0.8900 | 0.9016 | yes |  | 0.0 |
| 106 Fritschi |  | 1.0455 | 1.0880 | 1.0164 | 1.0575 | no |  | 0.0 |
| 118 Smyl |  | 0.8213 | 0.8340 | 0.8192 | 0.8318 | yes | D | 0.0 |
| 126 Chirikhin |  | 1.1170 | 1.0738 | 1.1256 | 1.0820 | no |  | 0.0 |
| 132 Roubinchtein |  | 0.8771 | 0.8857 | 0.8719 | 0.8802 | yes |  | 0.0 |
| 169 Patelis |  | 1.0738 | 1.0690 | 1.1073 | 1.1031 | no |  | 0.0 |
| 191 Viole |  | 1.0930 | 1.0887 | 1.0993 | 1.0953 | no |  | 0.0 |
| 211 Trotta |  | 0.9156 | 0.9395 | 0.9128 | 0.9355 | yes |  | 0.0 |
| 212 Sui |  | 0.9297 | 0.9343 | 0.9291 | 0.9333 | yes |  | 0.0 |
| 216 Bandara |  | 1.1176 | 1.1711 | 0.9137 | 0.9359 | no |  | 0.0 |
| 218 Iqbal |  | 1.0235 | 1.0294 | 1.0175 | 1.0221 | no |  | 0.0 |
| 219 Pełka |  | 1.5915 | 1.5341 | 1.6096 | 1.5564 | no |  | 0.0 |
| 223 Nikzad |  | 0.9100 | 0.9225 | 0.8938 | 0.9047 | yes |  | 0.0 |
| 225 Dudek |  | 2.5687 | 2.5604 | 2.5311 | 2.5216 | no |  | 0.0 |
| 227 Svetunkov |  | 0.9182 | 0.9355 | 0.9058 | 0.9221 | yes |  | 0.0 |
| 231 Chen |  | 0.9174 | 0.9252 | 0.9066 | 0.9138 | yes |  | 0.0 |
| 234 Valle dos Santos |  | 0.9785 | 0.9840 | 0.9725 | 0.9779 | yes |  | 0.0 |
| 235 Darin |  | 0.8977 | 0.9100 | 0.8862 | 0.8983 | yes |  | 0.0 |
| 236 Kharaghani |  | 0.9297 | 0.9424 | 0.9322 | 0.9433 | yes |  | 0.0 |
| 237 Pawlikowski |  | 0.8420 | 0.8491 | 0.8384 | 0.8451 | yes | E | 0.0 |
| 238 Doornik |  | 0.8650 | 0.8833 | 0.8645 | 0.8829 | yes |  | 0.0 |
| 239 Segura-Heras |  | 0.9105 | 0.9239 | 0.9080 | 0.9211 | yes |  | 0.0 |
| 241 Kyriakides |  | 1.0907 | 1.0989 | 1.0858 | 1.0940 | no |  | 0.0 |
| 243 Waheeb |  | 0.8975 | 0.9117 | 0.8790 | 0.8924 | yes |  | 0.0 |
| 244 Alves Santos Junior |  | 1.1475 | 1.1391 | 1.1652 | 1.1401 | no |  | 0.0 |
| 245 Montero-Manso |  | 0.8384 | 0.8518 | 0.8347 | 0.8477 | yes | F | 0.0 |
| 248 Smart Forecast |  | 0.9547 | 0.9682 | 0.9540 | 0.9657 | yes |  | 0.0 |
| 249 Clark |  | 1.2625 | 1.2625 | 1.2537 | 1.2537 | no |  | 0.0 |
| 250 Tartu M4 seminar |  | 0.8883 | 0.8891 | 0.8845 | 0.8848 | yes |  | 0.0 |
| 251 Ibrahim |  | 0.8817 | 0.8815 | 0.8715 | 0.8715 | yes |  | 0.0 |
| 252 Selamlar |  | 1.3624 | 1.3633 | 1.3761 | 1.3772 | no |  | 0.0 |
| 253 Çetin |  | 1.4666 | 1.4655 | 1.4794 | 1.4787 | no |  | 0.0 |
| 255 Taylan |  | 1.3658 | 1.3642 | 1.3824 | 1.3810 | no |  | 0.0 |
| 256 Yilmaz |  | 1.4816 | 1.4849 | 1.3918 | 1.3924 | no |  | 0.0 |
| 258 Sirotin |  | 5.1111 | 5.6247 | 1.4923 | 1.5170 | no |  | 0.0 |
| 260 Legaki N. Z. & Koutsouri K. |  | 0.8609 | 0.8599 | 0.8588 | 0.8583 | yes |  | 0.0 |
| ARIMA |  | 0.9040 | 0.9131 | 0.8968 | 0.9051 | yes |  | 0.0 |
| Com |  | 0.8982 | 0.8963 | 0.8952 | 0.8937 | yes |  | 0.0 |
| Damped |  | 0.9079 | 0.9143 | 0.9024 | 0.9092 | yes |  | 0.0 |
| ETS |  | 0.9096 | 0.9171 | 0.9035 | 0.9105 | yes |  | 0.0 |
| Holt |  | 0.9705 | 0.9773 | 0.9736 | 0.9795 | yes |  | 0.0 |
| MLP |  | 1.6495 | 1.6432 | 1.6095 | 1.6030 | no |  | 0.0 |
| Naive |  | 1.0592 | 1.0592 | 1.0540 | 1.0540 | no |  | 0.0 |
| Naive2 |  | 1.0005 | 0.9993 | 0.9981 | 0.9973 | no |  | 0.0 |
| RNN |  | 1.4797 | 1.4691 | 1.4900 | 1.4800 | no |  | 0.0 |
| SES |  | 0.9758 | 0.9744 | 0.9728 | 0.9718 | yes |  | 0.0 |
| Theta |  | 0.8975 | 0.8933 | 0.8969 | 0.8934 | yes |  | 0.0 |
| sNaive |  | 1.0783 | 1.0706 | 1.0776 | 1.0696 | no |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | 036 Petropoulos, 072 Jaganathan | 0.2360 | WSCDS | +0.0041 |
| AE | 036 Petropoulos, 237 Pawlikowski | 0.2048 | WSCP | +0.0042 |
| CD | 072 Jaganathan, 118 Smyl | 0.2038 | WSCP | +0.0059 |
| CE | 072 Jaganathan, 237 Pawlikowski | 0.2036 | WSCP | +0.0097 |
| CF | 072 Jaganathan, 245 Montero-Manso | 0.2008 | WSCP | +0.0071 |
| BC | 069 Fiorucci, 072 Jaganathan | 0.2006 | WSCP | +0.0084 |
| AD | 036 Petropoulos, 118 Smyl | 0.1950 | WSCP | +0.0030 |
| AF | 036 Petropoulos, 245 Montero-Manso | 0.1892 | WSCP | +0.0051 |
| AB | 036 Petropoulos, 069 Fiorucci | 0.1830 | WSCP | +0.0008 |
| DE | 118 Smyl, 237 Pawlikowski | 0.1489 | WSCP | +0.0083 |
| EF | 237 Pawlikowski, 245 Montero-Manso | 0.1363 | WSCP | +0.0088 |
| BE | 069 Fiorucci, 237 Pawlikowski | 0.1251 | WSCDS | +0.0048 |
| BD | 069 Fiorucci, 118 Smyl | 0.1217 | WSCDS | +0.0073 |
| DF | 118 Smyl, 245 Montero-Manso | 0.1145 | WSCDS | +0.0071 |
| BF | 069 Fiorucci, 245 Montero-Manso | 0.1012 | WSCDS | +0.0083 |

## Notes

- OWA per series uses Naive 2's sMAPE and MASE over all 100,000 series as constants, so the mean over all series is the official OWA; on a part of the series it is that part's OWA up to Naive 2's own value there.
- Five folds of the series, choices: WSCP of 118 Smyl+237 Pawlikowski; WSCDS of 118 Smyl+245 Montero-Manso; WSCP of 118 Smyl+237 Pawlikowski; WSCP of 118 Smyl+237 Pawlikowski; WSCP of 118 Smyl+237 Pawlikowski.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

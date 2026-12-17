# ROB-11: Opportunity gestures (with Null) from on-body sensors, one model per view (3 views)

Run 2026-12-14 21:47 (12.39 min). 84,566 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Chavarriaga R., Sagha H., Calatroni A., Digumarti S.T., Troster G., Millan J.d.R., Roggen D. (2013). The Opportunity challenge: a benchmark database for on-body sensor-based activity recognition. Pattern Recognition Letters 34(15), 2033-2042; results as tabulated by Ordonez F.J., Roggen D. (2016). Deep convolutional and LSTM recurrent neural networks for multimodal wearable activity recognition. Sensors 16(1), 115, Table 4

## What was done, in order

1. **Split.** The challenge's split: subjects 2 and 3's fourth and fifth daily-living runs are the test part: 69,727 training items and 14,839 test items (452 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.5708; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = accelerometers, B = jacket, C = shoes. The best single model (jacket) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 68 groups of items that belong together).

## Answer

- Best single model (chosen on training): **jacket** (score form): training 0.8320, test **0.9103**.
- CFA's choice (chosen on training): **WSCDS of AB** (accelerometers, jacket): training 0.8248, test **0.9131**.
- No skill on the test part (the training class shares): 0.7573.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0002, +0.0054]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9103 (jacket), best combination 0.9131 (WSCDS of AB).

On the test part, 3 of 24 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 2 of 4 | 0 of 4 |
| Performance | 1 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Opportunity challenge: CStar (kNN and SVM fused) | 0.88 |
| ... 1-NN | 0.87 |
| ... SStar (SVM) | 0.86 |
| ... 3-NN | 0.85 |
| ... NStar (1-NN) | 0.84 |
| ... LDA | 0.69 |
| ... UP | 0.64 |
| ... QDA | 0.53 |
| ... NCC | 0.51 |
| Yang et al. 2015: CNN | 0.851 |
| Ordonez & Roggen 2016: baseline CNN | 0.883 |
| ... DeepConvLSTM | 0.915 |
| Ours: best single, chosen on training (test part) | 0.9103 |
| Ours: CFA's choice, chosen on training (test part) | 0.9131 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of jacket | 0.8320 | 0.9103 | [0.8879, 0.9306] | - |
| cfa | WSCDS of accelerometers, jacket | 0.8248 | 0.9131 | [0.8912, 0.9339] | [+0.0002, +0.0054] beat the best single model |
| type:ASC | ASC of accelerometers, jacket | 0.8069 | 0.9094 | [0.8883, 0.9301] | [-0.0062, +0.0040] no gain shown |
| type:ARC | ARC of accelerometers, jacket | 0.7063 | 0.8621 | [0.8310, 0.8931] | [-0.0617, -0.0345] worse than the best single model |
| type:WSCDS | WSCDS of accelerometers, jacket | 0.8248 | 0.9131 | [0.8912, 0.9339] | [+0.0002, +0.0054] beat the best single model |
| type:WRCDS | WRCDS of accelerometers, jacket | 0.6988 | 0.8578 | [0.8273, 0.8881] | [-0.0661, -0.0383] worse than the best single model |
| type:WSCP | WSCP of accelerometers, jacket | 0.8211 | 0.9130 | [0.8917, 0.9337] | [-0.0007, +0.0061] no gain shown |
| type:WRCP | WRCP of accelerometers, jacket | 0.7016 | 0.8598 | [0.8292, 0.8895] | [-0.0640, -0.0366] worse than the best single model |
| k2 | WSCDS of accelerometers, jacket | 0.8248 | 0.9131 | [0.8912, 0.9339] | [+0.0002, +0.0054] beat the best single model |
| k3 | WSCDS of accelerometers, jacket, shoes | 0.7967 | 0.9079 | [0.8850, 0.9301] | [-0.0080, +0.0023] no gain shown |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| accelerometers |  | 0.6610 | 0.6610 | 0.8279 | 0.8279 | yes | A | 238.0 |
| jacket |  | 0.8320 | 0.8320 | 0.9103 | 0.9103 | yes | B | 241.7 |
| shoes |  | 0.6025 | 0.6025 | 0.7974 | 0.7974 | yes | C | 235.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | accelerometers, jacket, shoes | jacket (ASC): 0.6493 | WSCP of accelerometers+jacket: 0.6552 | [+0.0009, +0.0125] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | accelerometers, jacket | 0.1824 | WSCDS | +0.0028 |
| BC | jacket, shoes | 0.1559 | WSCDS | +0.0008 |
| AC | accelerometers, shoes | 0.0344 | WSCDS | +0.0107 |

## Notes

- The published numbers are weighted F1 with the Null class, from Ordonez & Roggen (2016, Table 4): the challenge's entries and two deep networks on the raw 0.5-s windows of all 113 channels. Ours are the same split, windows and channels, with four summary features per channel.
- The challenge scored every sample; Ordonez & Roggen and this run score every window (labelled by its last sample).
- The views: accelerometers (144 inputs: 12 three-axis accelerometers), jacket (180 inputs: the motion jacket's 5 inertial units), shoes (128 inputs: the 2 inertial units on the shoes). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

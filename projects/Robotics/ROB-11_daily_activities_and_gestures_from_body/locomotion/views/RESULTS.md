# ROB-11: Opportunity locomotion (with Null) from on-body sensors, one model per view (3 views)

Run 2026-12-14 21:27 (8.1 min). 84,566 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Chavarriaga R., Sagha H., Calatroni A., Digumarti S.T., Troster G., Millan J.d.R., Roggen D. (2013). The Opportunity challenge: a benchmark database for on-body sensor-based activity recognition. Pattern Recognition Letters 34(15), 2033-2042; results as tabulated by Ordonez F.J., Roggen D. (2016). Deep convolutional and LSTM recurrent neural networks for multimodal wearable activity recognition. Sensors 16(1), 115, Table 4

## What was done, in order

1. **Split.** The challenge's split: subjects 2 and 3's fourth and fifth daily-living runs are the test part: 69,727 training items and 14,839 test items (452 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.2439; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = accelerometers, B = jacket, C = shoes. The best single model (jacket) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 68 groups of items that belong together).

## Answer

- Best single model (chosen on training): **jacket** (score form): training 0.8477, test **0.8704**.
- CFA's choice (chosen on training): **WSCDS of BC** (jacket, shoes): training 0.8550, test **0.8805**.
- No skill on the test part (the training class shares): 0.1498.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0015, +0.0189]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8704 (jacket), best combination 0.8808 (WSCP of BC).

On the test part, 6 of 24 combinations score better than the best single model, and 12 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 4 | 0 of 4 |
| Diversity strength | 2 of 4 | 0 of 4 |
| Performance | 2 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Opportunity challenge: 3-NN | 0.85 |
| ... 1-NN | 0.84 |
| ... QDA | 0.68 |
| ... SStar (SVM) | 0.64 |
| ... CStar (kNN and SVM fused) | 0.63 |
| ... MU | 0.62 |
| ... NStar (1-NN) | 0.61 |
| ... UP | 0.6 |
| ... LDA | 0.59 |
| ... NCC | 0.54 |
| ... NU (C4.5) | 0.53 |
| Ordonez & Roggen 2016: baseline CNN | 0.878 |
| ... DeepConvLSTM | 0.895 |
| Ours: best single, chosen on training (test part) | 0.8704 |
| Ours: CFA's choice, chosen on training (test part) | 0.8805 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of jacket | 0.8477 | 0.8704 | [0.8330, 0.9056] | - |
| cfa | WSCDS of jacket, shoes | 0.8550 | 0.8805 | [0.8443, 0.9151] | [+0.0015, +0.0189] beat the best single model |
| type:ASC | ASC of accelerometers, jacket, shoes | 0.8501 | 0.8723 | [0.8369, 0.9068] | [-0.0159, +0.0223] no gain shown |
| type:ARC | ARC of accelerometers, jacket, shoes | 0.8330 | 0.8682 | [0.8332, 0.9009] | [-0.0203, +0.0192] no gain shown |
| type:WSCDS | WSCDS of jacket, shoes | 0.8550 | 0.8805 | [0.8443, 0.9151] | [+0.0015, +0.0189] beat the best single model |
| type:WRCDS | WRCDS of accelerometers, jacket, shoes | 0.8285 | 0.8651 | [0.8291, 0.8993] | [-0.0242, +0.0172] no gain shown |
| type:WSCP | WSCP of jacket, shoes | 0.8521 | 0.8808 | [0.8458, 0.9151] | [-0.0029, +0.0230] no gain shown |
| type:WRCP | WRCP of accelerometers, jacket, shoes | 0.8287 | 0.8655 | [0.8297, 0.8994] | [-0.0236, +0.0172] no gain shown |
| k2 | WSCDS of jacket, shoes | 0.8550 | 0.8805 | [0.8443, 0.9151] | [+0.0015, +0.0189] beat the best single model |
| k3 | WSCDS of accelerometers, jacket, shoes | 0.8537 | 0.8764 | [0.8411, 0.9117] | [-0.0091, +0.0230] no gain shown |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| accelerometers |  | 0.7640 | 0.7640 | 0.7971 | 0.7971 | yes | A | 210.0 |
| jacket |  | 0.8477 | 0.8477 | 0.8704 | 0.8704 | yes | B | 128.2 |
| shoes |  | 0.7342 | 0.7342 | 0.7596 | 0.7596 | yes | C | 130.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | accelerometers, jacket, shoes | jacket (ASC): 0.8864 | WSCDS of jacket+shoes: 0.8942 | [-0.0004, +0.0162] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | jacket, shoes | 0.0983 | WSCDS | +0.0101 |
| AB | accelerometers, jacket | 0.0916 | WSCDS | -0.0002 |
| AC | accelerometers, shoes | 0.0279 | WSCP | +0.0458 |

## Notes

- The published numbers are weighted F1 with the Null class, from Ordonez & Roggen (2016, Table 4): the challenge's entries and two deep networks on the raw 0.5-s windows of all 113 channels. Ours are the same split, windows and channels, with four summary features per channel.
- The challenge scored every sample; Ordonez & Roggen and this run score every window (labelled by its last sample).
- The views: accelerometers (144 inputs: 12 three-axis accelerometers), jacket (180 inputs: the motion jacket's 5 inertial units), shoes (128 inputs: the 2 inertial units on the shoes). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

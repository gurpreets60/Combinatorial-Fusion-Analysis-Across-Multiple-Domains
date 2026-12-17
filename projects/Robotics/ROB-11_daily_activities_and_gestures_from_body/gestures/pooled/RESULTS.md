# ROB-11: Opportunity gestures (with Null) from on-body sensors, all inputs pooled (five models)

Run 2026-12-14 21:34 (7.24 min). 84,566 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Chavarriaga R., Sagha H., Calatroni A., Digumarti S.T., Troster G., Millan J.d.R., Roggen D. (2013). The Opportunity challenge: a benchmark database for on-body sensor-based activity recognition. Pattern Recognition Letters 34(15), 2033-2042; results as tabulated by Ordonez F.J., Roggen D. (2016). Deep convolutional and LSTM recurrent neural networks for multimodal wearable activity recognition. Sensors 16(1), 115, Table 4

## What was done, in order

1. **Split.** The challenge's split: subjects 2 and 3's fourth and fifth daily-living runs are the test part: 69,727 training items and 14,839 test items (452 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.5708; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 68 groups of items that belong together).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.8123, test **0.9023**.
- CFA's choice (chosen on training): **WSCP of AB** (SVM (RBF kernel), neural network (MLP)): training 0.8112, test **0.8997**.
- No skill on the test part (the training class shares): 0.7573.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0057, -0.0001]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9080 (XGBoost), best combination 0.8997 (WSCP of AB).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+xgb+mlp, test 0.9103; difference [+0.0021, +0.0132]: beat the best single model.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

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
| Ours: best single, chosen on training (test part) | 0.9023 |
| Ours: CFA's choice, chosen on training (test part) | 0.8997 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.8123 | 0.9023 | [0.8803, 0.9232] | - |
| cfa | WSCP of svm, mlp | 0.8112 | 0.8997 | [0.8764, 0.9219] | [-0.0057, -0.0001] worse than the best single model |
| type:ASC | ASC of svm, mlp | 0.8108 | 0.8992 | [0.8756, 0.9215] | [-0.0066, -0.0004] worse than the best single model |
| type:ARC | ARC of svm, mlp | 0.7774 | 0.8717 | [0.8385, 0.9013] | [-0.0441, -0.0201] worse than the best single model |
| type:WSCDS | WSCDS of svm, mlp | 0.8108 | 0.8992 | [0.8756, 0.9215] | [-0.0066, -0.0004] worse than the best single model |
| type:WRCDS | WRCDS of svm, mlp | 0.7774 | 0.8717 | [0.8385, 0.9013] | [-0.0441, -0.0201] worse than the best single model |
| type:WSCP | WSCP of svm, mlp | 0.8112 | 0.8997 | [0.8764, 0.9219] | [-0.0057, -0.0001] worse than the best single model |
| type:WRCP | WRCP of svm, mlp | 0.7816 | 0.8687 | [0.8361, 0.8980] | [-0.0465, -0.0230] worse than the best single model |
| k2 | WSCP of svm, mlp | 0.8112 | 0.8997 | [0.8764, 0.9219] | [-0.0057, -0.0001] worse than the best single model |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7751 | 0.7751 | 0.8557 | 0.8557 | yes |  | 89.9 |
| nearest neighbours | neighbours | 0.7690 | 0.7690 | 0.8832 | 0.8832 | yes |  | 1.4 |
| SVM (RBF kernel) | kernel | 0.7651 | 0.7651 | 0.8594 | 0.8594 | yes | A | 35.8 |
| XGBoost | boosted trees | 0.8022 | 0.8022 | 0.9080 | 0.9080 | yes |  | 279.6 |
| neural network (MLP) | neural network | 0.8123 | 0.8123 | 0.9023 | 0.9023 | yes | B | 10.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | svm, mlp | mlp (ASC): 0.6338 | WSCP of svm+mlp: 0.6250 | [-0.0207, +0.0038] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, mlp | 0.1707 | WSCP | -0.0026 |

## Notes

- The published numbers are weighted F1 with the Null class, from Ordonez & Roggen (2016, Table 4): the challenge's entries and two deep networks on the raw 0.5-s windows of all 113 channels. Ours are the same split, windows and channels, with four summary features per channel.
- The challenge scored every sample; Ordonez & Roggen and this run score every window (labelled by its last sample).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

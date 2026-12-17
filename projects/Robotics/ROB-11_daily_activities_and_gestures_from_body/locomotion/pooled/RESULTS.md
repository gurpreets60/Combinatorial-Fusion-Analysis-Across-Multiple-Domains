# ROB-11: Opportunity locomotion (with Null) from on-body sensors, all inputs pooled (five models)

Run 2026-12-14 21:19 (5.25 min). 84,566 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Chavarriaga R., Sagha H., Calatroni A., Digumarti S.T., Troster G., Millan J.d.R., Roggen D. (2013). The Opportunity challenge: a benchmark database for on-body sensor-based activity recognition. Pattern Recognition Letters 34(15), 2033-2042; results as tabulated by Ordonez F.J., Roggen D. (2016). Deep convolutional and LSTM recurrent neural networks for multimodal wearable activity recognition. Sensors 16(1), 115, Table 4

## What was done, in order

1. **Split.** The challenge's split: subjects 2 and 3's fourth and fifth daily-living runs are the test part: 69,727 training items and 14,839 test items (452 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.2439; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 68 groups of items that belong together).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8490, test **0.8739**.
- CFA's choice (chosen on training): **WRCDS of BC** (SVM (RBF kernel), XGBoost): training 0.8479, test **0.8732**.
- No skill on the test part (the training class shares): 0.1498.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0016, +0.0003]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8739 (XGBoost), best combination 0.8796 (WSCDS of BC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+xgb, test 0.8732; difference [-0.0016, +0.0003]: no gain shown.

On the test part, 17 of 66 combinations score better than the best single model, and 30 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 11 | 3 of 11 |
| Diversity strength | 3 of 11 | 2 of 11 |
| Performance | 4 of 11 | 1 of 11 |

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
| Ours: best single, chosen on training (test part) | 0.8739 |
| Ours: CFA's choice, chosen on training (test part) | 0.8732 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8490 | 0.8739 | [0.8390, 0.9087] | - |
| cfa | WRCDS of svm, xgb | 0.8479 | 0.8732 | [0.8389, 0.9078] | [-0.0016, +0.0003] no gain shown |
| type:ASC | ASC of svm, xgb | 0.8447 | 0.8776 | [0.8458, 0.9098] | [-0.0011, +0.0096] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.8364 | 0.8755 | [0.8460, 0.9057] | [-0.0082, +0.0116] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.8426 | 0.8796 | [0.8495, 0.9104] | [-0.0004, +0.0131] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.8479 | 0.8732 | [0.8389, 0.9078] | [-0.0016, +0.0003] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.8450 | 0.8775 | [0.8459, 0.9097] | [-0.0009, +0.0093] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.8363 | 0.8750 | [0.8453, 0.9051] | [-0.0085, +0.0111] no gain shown |
| k2 | WRCDS of svm, xgb | 0.8479 | 0.8732 | [0.8389, 0.9078] | [-0.0016, +0.0003] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.8384 | 0.8778 | [0.8469, 0.9084] | [-0.0030, +0.0122] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.8331 | 0.8742 | [0.8447, 0.9057] | [-0.0088, +0.0092] no gain shown |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7762 | 0.7762 | 0.8384 | 0.8384 | yes | A | 85.3 |
| nearest neighbours | neighbours | 0.7909 | 0.7909 | 0.8704 | 0.8704 | yes |  | 1.8 |
| SVM (RBF kernel) | kernel | 0.8188 | 0.8188 | 0.8679 | 0.8679 | yes | B | 36.1 |
| XGBoost | boosted trees | 0.8490 | 0.8490 | 0.8739 | 0.8739 | yes | C | 166.8 |
| neural network (MLP) | neural network | 0.8112 | 0.8112 | 0.8659 | 0.8659 | yes | D | 11.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, svm, xgb, mlp | xgb (ASC): 0.8888 | WRCDS of svm+xgb: 0.8882 | [-0.0017, +0.0007] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | svm, mlp | 0.1743 | WSCDS | +0.0023 |
| BC | svm, xgb | 0.1461 | WRCDS | -0.0007 |
| AD | lr, mlp | 0.1249 | WSCDS | +0.0011 |
| AC | lr, xgb | 0.0971 | WRCDS | -0.0022 |
| AB | lr, svm | 0.0553 | WSCDS | -0.0053 |
| CD | xgb, mlp | 0.0307 | WRCDS | +0.0008 |

## Notes

- The published numbers are weighted F1 with the Null class, from Ordonez & Roggen (2016, Table 4): the challenge's entries and two deep networks on the raw 0.5-s windows of all 113 channels. Ours are the same split, windows and channels, with four summary features per channel.
- The challenge scored every sample; Ordonez & Roggen and this run score every window (labelled by its last sample).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

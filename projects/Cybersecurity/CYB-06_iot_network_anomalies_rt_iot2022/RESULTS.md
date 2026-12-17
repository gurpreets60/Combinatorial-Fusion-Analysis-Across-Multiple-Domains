# CYB-06: IoT network anomalies (RT-IoT2022)

Run 2026-12-13 07:10 (11.2 min). 123,117 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Sharmila B.S., Nagapadma R. (2023). Quantized autoencoder (QAE) intrusion detection system for anomaly detection in resource-constrained IoT devices using RT-IoT2022 dataset. Cybersecurity 6, 41

## What was done, in order

1. **Split.** One random split (seed 0): 98,493 training items and 24,624 test items (82 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.0724; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9660, test **0.9666**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.9697, test **0.9720**.
- No skill on the test part (the training class shares): 0.0724.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0029, +0.0239]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9666 (XGBoost), best combination 0.9745 (WRCDS of ABD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.9720; difference [-0.0029, +0.0239]: no gain shown.

On the test part, 50 of 156 combinations score better than the best single model, and 79 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 3 of 26 |
| Diversity strength | 14 of 26 | 5 of 26 |
| Performance | 13 of 26 | 2 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Sharmila & Nagapadma 2023 train an autoencoder on normal traffic only (normal vs attack); not the same task | not comparable |
| Ours: best single, chosen on training (test part) | 0.9666 |
| Ours: CFA's choice, chosen on training (test part) | 0.9720 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9660 | 0.9666 | [0.9307, 0.9866] | - |
| cfa | WSCDS of xgb, mlp | 0.9697 | 0.9720 | [0.9375, 0.9881] | [-0.0029, +0.0239] no gain shown |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.9665 | 0.9688 | [0.9338, 0.9854] | [-0.0079, +0.0204] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9605 | 0.9643 | [0.9296, 0.9805] | [-0.0138, +0.0168] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9697 | 0.9720 | [0.9375, 0.9881] | [-0.0029, +0.0239] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb, mlp | 0.9596 | 0.9662 | [0.9325, 0.9829] | [-0.0114, +0.0186] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.9670 | 0.9728 | [0.9377, 0.9887] | [-0.0027, +0.0259] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.9578 | 0.9606 | [0.9257, 0.9771] | [-0.0177, +0.0130] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9697 | 0.9720 | [0.9375, 0.9881] | [-0.0029, +0.0239] no gain shown |
| k3 | WSCDS of knn, xgb, mlp | 0.9661 | 0.9735 | [0.9391, 0.9897] | [-0.0016, +0.0261] no gain shown |
| k4 | WSCP of knn, svm, xgb, mlp | 0.9669 | 0.9689 | [0.9338, 0.9855] | [-0.0078, +0.0205] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9635 | 0.9669 | [0.9306, 0.9834] | [-0.0097, +0.0189] no gain shown |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9377 | 0.9377 | 0.9508 | 0.9508 | yes | A | 105.3 |
| nearest neighbours | neighbours | 0.9422 | 0.9422 | 0.9410 | 0.9410 | yes | B | 2.1 |
| SVM (RBF kernel) | kernel | 0.8490 | 0.8490 | 0.7800 | 0.7800 | yes | C | 441.1 |
| XGBoost | boosted trees | 0.9660 | 0.9660 | 0.9666 | 0.9666 | yes | D | 68.2 |
| neural network (MLP) | neural network | 0.9516 | 0.9516 | 0.9577 | 0.9577 | yes | E | 36.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9974 | WSCDS of knn+xgb: 0.9975 | [-0.0002, +0.0004] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.0615 | WSCP | +0.0062 |
| CE | svm, mlp | 0.0505 | ASC | -0.0008 |
| BC | knn, svm | 0.0501 | WSCP | +0.0097 |
| AD | lr, xgb | 0.0496 | WSCP | +0.0045 |
| AE | lr, mlp | 0.0383 | ASC | +0.0015 |
| AB | lr, knn | 0.0375 | WSCP | +0.0034 |
| BD | knn, xgb | 0.0210 | WSCDS | +0.0067 |
| DE | xgb, mlp | 0.0179 | WSCDS | +0.0054 |
| AC | lr, svm | 0.0135 | WSCP | -0.0004 |
| BE | knn, mlp | 0.0087 | WSCP | -0.0051 |

## Notes

- Extra splits skipped for time: the rarest classes (28 and 37 flows) make this 'small' by the rarest-class rule, but with 123,117 rows one split takes about 20 minutes. To run them: set repeats=None.
- The destination port is kept (it names the service); the sender's port is random and left out.
- 123,117 rows: the SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

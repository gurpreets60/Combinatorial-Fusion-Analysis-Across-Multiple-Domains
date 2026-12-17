# PHY-06: Star, galaxy or quasar (SDSS DR17, with redshift)

Run 2026-12-13 07:37 (4.17 min). 100,000 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Clarke A.O., Scaife A.M.M., Greenhalgh R., Griguta V. (2020). Identifying galaxies, quasars, and stars with machine learning: a new catalogue of classifications for 111 million SDSS sources without spectra. Astronomy & Astrophysics 639, A84

## What was done, in order

1. **Split.** One random split (seed 0): 80,000 training items and 20,000 test items (24 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.2519; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9872, test **0.9879**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.9873, test **0.9878**.
- No skill on the test part (the training class shares): 0.2519.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0007, +0.0006]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9879 (XGBoost), best combination 0.9882 (ARC of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9878; difference [-0.0007, +0.0006]: no gain shown.

On the test part, 3 of 156 combinations score better than the best single model, and 17 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 2 of 26 |
| Diversity strength | 1 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Clarke et al. 2020 use SDSS DR15 and WISE infrared photometry with 3.1 million training sources; not the same inputs | not comparable |
| Ours: best single, chosen on training (test part) | 0.9879 |
| Ours: CFA's choice, chosen on training (test part) | 0.9878 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9872 | 0.9879 | [0.9863, 0.9896] | - |
| cfa | ASC of xgb, mlp | 0.9873 | 0.9878 | [0.9861, 0.9896] | [-0.0007, +0.0006] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9873 | 0.9878 | [0.9861, 0.9896] | [-0.0007, +0.0006] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9867 | 0.9882 | [0.9866, 0.9899] | [-0.0003, +0.0009] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9873 | 0.9880 | [0.9864, 0.9897] | [-0.0005, +0.0006] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.9865 | 0.9874 | [0.9857, 0.9892] | [-0.0015, +0.0005] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9873 | 0.9878 | [0.9861, 0.9896] | [-0.0007, +0.0006] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.9865 | 0.9874 | [0.9857, 0.9892] | [-0.0015, +0.0005] no gain shown |
| k2 | ASC of xgb, mlp | 0.9873 | 0.9878 | [0.9861, 0.9896] | [-0.0007, +0.0006] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.9868 | 0.9875 | [0.9860, 0.9893] | [-0.0011, +0.0003] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9865 | 0.9876 | [0.9860, 0.9893] | [-0.0011, +0.0004] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9858 | 0.9862 | [0.9846, 0.9879] | [-0.0027, -0.0008] worse than the best single model |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9772 | 0.9772 | 0.9768 | 0.9768 | yes | A | 15.7 |
| nearest neighbours | neighbours | 0.9713 | 0.9713 | 0.9715 | 0.9715 | yes | B | 1.5 |
| SVM (RBF kernel) | kernel | 0.9779 | 0.9779 | 0.9779 | 0.9779 | yes | C | 177.4 |
| XGBoost | boosted trees | 0.9872 | 0.9872 | 0.9879 | 0.9879 | yes | D | 11.6 |
| neural network (MLP) | neural network | 0.9859 | 0.9859 | 0.9868 | 0.9868 | yes | E | 35.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9899 | ASC of xgb+mlp: 0.9898 | [-0.0007, +0.0005] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.0669 | WSCDS | -0.0011 |
| CD | svm, xgb | 0.0605 | WSCDS | -0.0004 |
| AD | lr, xgb | 0.0599 | WSCDS | -0.0008 |
| BE | knn, mlp | 0.0474 | WRCDS | -0.0009 |
| CE | svm, mlp | 0.0406 | WSCDS | -0.0009 |
| AE | lr, mlp | 0.0402 | WSCDS | -0.0006 |
| DE | xgb, mlp | 0.0214 | ASC | -0.0001 |
| AB | lr, knn | 0.0206 | WSCP | +0.0028 |
| BC | knn, svm | 0.0189 | WRCDS | -0.0002 |
| AC | lr, svm | 0.0042 | WSCP | +0.0028 |

## Notes

- The sample comes from the SkyServer query in this script; it is not the Kaggle DR17 extract (which needs a login).
- 100,000 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# PHY-06: Star, galaxy or quasar (SDSS DR17, photometry only)

Run 2026-12-13 07:44 (6.5 min). 100,000 rows. Measure: macro F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Clarke A.O., Scaife A.M.M., Greenhalgh R., Griguta V. (2020). Identifying galaxies, quasars, and stars with machine learning: a new catalogue of classifications for 111 million SDSS sources without spectra. Astronomy & Astrophysics 639, A84

## What was done, in order

1. **Split.** One random split (seed 0): 80,000 training items and 20,000 test items (23 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.2519; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9257, test **0.9250**.
- CFA's choice (chosen on training): **ASC of DE** (XGBoost, neural network (MLP)): training 0.9267, test **0.9282**.
- No skill on the test part (the training class shares): 0.2519.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0012, +0.0052]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9263 (XGBoost), best combination 0.9282 (ASC of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9282; difference [+0.0012, +0.0052]: beat the best single model.

On the test part, 15 of 156 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 26 | 2 of 26 |
| Diversity strength | 2 of 26 | 5 of 26 |
| Performance | 2 of 26 | 2 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Clarke et al. 2020 use SDSS DR15 and WISE infrared photometry with 3.1 million training sources; not the same inputs | not comparable |
| Ours: best single, chosen on training (test part) | 0.9250 |
| Ours: CFA's choice, chosen on training (test part) | 0.9282 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9257 | 0.9250 | [0.9205, 0.9291] | - |
| cfa | ASC of xgb, mlp | 0.9267 | 0.9282 | [0.9236, 0.9323] | [+0.0012, +0.0052] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9267 | 0.9282 | [0.9236, 0.9323] | [+0.0012, +0.0052] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.9254 | 0.9262 | [0.9218, 0.9304] | [-0.0005, +0.0031] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9265 | 0.9280 | [0.9235, 0.9320] | [+0.0010, +0.0050] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9259 | 0.9251 | [0.9206, 0.9294] | [-0.0002, +0.0006] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9267 | 0.9282 | [0.9236, 0.9323] | [+0.0012, +0.0052] beat the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9249 | 0.9262 | [0.9216, 0.9301] | [-0.0007, +0.0032] no gain shown |
| k2 | ASC of xgb, mlp | 0.9267 | 0.9282 | [0.9236, 0.9323] | [+0.0012, +0.0052] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 0.9256 | 0.9254 | [0.9207, 0.9295] | [-0.0017, +0.0025] no gain shown |
| k4 | WRCDS of lr, knn, xgb, mlp | 0.9250 | 0.9259 | [0.9215, 0.9299] | [-0.0009, +0.0030] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9221 | 0.9204 | [0.9154, 0.9245] | [-0.0072, -0.0022] worse than the best single model |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8705 | 0.8705 | 0.8682 | 0.8682 | yes | A | 33.6 |
| nearest neighbours | neighbours | 0.9144 | 0.9144 | 0.9140 | 0.9140 | yes | B | 1.3 |
| SVM (RBF kernel) | kernel | 0.9111 | 0.9111 | 0.9102 | 0.9102 | yes | C | 282.8 |
| XGBoost | boosted trees | 0.9246 | 0.9246 | 0.9263 | 0.9263 | yes | D | 17.1 |
| neural network (MLP) | neural network | 0.9257 | 0.9257 | 0.9250 | 0.9250 | yes | E | 46.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9467 | ASC of xgb+mlp: 0.9490 | [+0.0010, +0.0037] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, xgb | 0.1450 | WRCDS | +0.0000 |
| AE | lr, mlp | 0.1360 | WRCDS | +0.0000 |
| AB | lr, knn | 0.1226 | WRCDS | +0.0000 |
| AC | lr, svm | 0.0938 | WRCDS | +0.0000 |
| CD | svm, xgb | 0.0537 | WSCDS | -0.0034 |
| CE | svm, mlp | 0.0441 | WRCDS | -0.0001 |
| BD | knn, xgb | 0.0326 | WSCDS | -0.0033 |
| BC | knn, svm | 0.0316 | WSCDS | -0.0002 |
| BE | knn, mlp | 0.0247 | WSCDS | -0.0024 |
| DE | xgb, mlp | 0.0100 | ASC | +0.0018 |

## Notes

- The sample comes from the SkyServer query in this script; it is not the Kaggle DR17 extract (which needs a login).
- 100,000 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

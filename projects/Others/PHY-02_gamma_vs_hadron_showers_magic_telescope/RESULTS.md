# PHY-02: Gamma vs hadron showers (MAGIC telescope)

Run 2026-12-13 07:31 (1.15 min). 19,020 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Bock R.K., Chilingarian A., Gaug M., Hakl F., Hengstebeck T., Jirina M., et al. (2004). Methods for multidimensional event classification: a case study using images from a Cherenkov gamma-ray telescope. Nuclear Instruments and Methods in Physics Research A 516(2-3), 511-528

## What was done, in order

1. **Split.** One random split (seed 0): 15,216 training items and 3,804 test items (10 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9395, test **0.9338**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.9411, test **0.9381**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0022, +0.0064]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9338 (XGBoost), best combination 0.9381 (WSCP of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.9381; difference [+0.0022, +0.0064]: beat the best single model.

On the test part, 15 of 156 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 1 of 26 |
| Diversity strength | 4 of 26 | 1 of 26 |
| Performance | 4 of 26 | 1 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Bock et al. 2004: hadron acceptance at fixed gamma acceptance for many classifiers; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9338 |
| Ours: CFA's choice, chosen on training (test part) | 0.9381 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9395 | 0.9338 | [0.9250, 0.9417] | - |
| cfa | WSCDS of xgb, mlp | 0.9411 | 0.9381 | [0.9297, 0.9460] | [+0.0022, +0.0064] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.9408 | 0.9381 | [0.9297, 0.9460] | [+0.0021, +0.0065] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.9394 | 0.9370 | [0.9286, 0.9449] | [+0.0006, +0.0056] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9411 | 0.9381 | [0.9297, 0.9460] | [+0.0022, +0.0064] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9389 | 0.9367 | [0.9283, 0.9446] | [+0.0001, +0.0056] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.9408 | 0.9381 | [0.9297, 0.9460] | [+0.0021, +0.0065] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.9393 | 0.9370 | [0.9286, 0.9449] | [+0.0006, +0.0056] beat the best single model |
| k2 | WSCDS of xgb, mlp | 0.9411 | 0.9381 | [0.9297, 0.9460] | [+0.0022, +0.0064] beat the best single model |
| k3 | WSCDS of svm, xgb, mlp | 0.9388 | 0.9359 | [0.9273, 0.9439] | [-0.0003, +0.0046] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.9365 | 0.9346 | [0.9262, 0.9425] | [-0.0021, +0.0036] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9322 | 0.9308 | [0.9220, 0.9393] | [-0.0064, +0.0003] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8382 | 0.8382 | 0.8441 | 0.8441 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.9027 | 0.9027 | 0.9012 | 0.9012 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9186 | 0.9186 | 0.9154 | 0.9154 | yes | C | 43.7 |
| XGBoost | boosted trees | 0.9395 | 0.9395 | 0.9338 | 0.9338 | yes | D | 10.6 |
| neural network (MLP) | neural network | 0.9304 | 0.9304 | 0.9306 | 0.9306 | yes | E | 11.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8796 | WSCDS of xgb+mlp: 0.8814 | [-0.0032, +0.0071] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, xgb | 0.1196 | WSCP | -0.0127 |
| BD | knn, xgb | 0.1056 | WSCDS | -0.0022 |
| AE | lr, mlp | 0.1042 | WSCP | -0.0110 |
| BE | knn, mlp | 0.0896 | WSCP | -0.0022 |
| CD | svm, xgb | 0.0697 | WSCDS | -0.0014 |
| BC | knn, svm | 0.0613 | WSCP | +0.0025 |
| AC | lr, svm | 0.0606 | WSCP | -0.0126 |
| CE | svm, mlp | 0.0503 | WSCDS | -0.0012 |
| AB | lr, knn | 0.0493 | WSCP | -0.0059 |
| DE | xgb, mlp | 0.0249 | WSCDS | +0.0043 |

## Notes

- 19,020 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

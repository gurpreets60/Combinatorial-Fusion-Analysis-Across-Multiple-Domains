# PHY-03: Pulsar candidates (HTRU 2)

Run 2026-12-13 07:29 (0.79 min). 17,898 rows. Measure: G-mean (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lyon R.J., Stappers B.W., Cooper S., Brooke J.M., Knowles J.D. (2016). Fifty years of pulsar candidate selection: from simple filters to a new principled real-time classification approach. Monthly Notices of the Royal Astronomical Society 459(1), 1104-1123 (arXiv:1603.05166)

## What was done, in order

1. **Split.** One random split (seed 0): 14,318 training items and 3,580 test items (8 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of G-mean: 0.0000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9488, test **0.9423**.
- CFA's choice (chosen on training): **WSCDS of AE** (logistic regression, neural network (MLP)): training 0.9487, test **0.9448**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0034, +0.0094]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9437 (logistic regression), best combination 0.9458 (ARC of ADE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+mlp, test 0.9448; difference [-0.0034, +0.0094]: no gain shown.

On the test part, 78 of 156 combinations score better than the best single model, and 62 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 14 of 26 | 13 of 26 |
| Diversity strength | 13 of 26 | 11 of 26 |
| Performance | 14 of 26 | 13 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Lyon et al. 2016, results table, HTRU 2, balanced training samples of 200 + 200, G-mean: C4.5 | 0.926 |
| ... MLP | 0.931 |
| ... naive Bayes | 0.902 |
| ... SVM | 0.919 |
| ... GH-VFDT (their stream tree) | 0.907 |
| Reproduced here: our svm, trained on 200 + 200 drawn at random, tested on the rest, 20 draws (their set-up): G-mean | 0.9241 (sd 0.0047) |
| Reproduced here: our mlp, trained on 200 + 200 drawn at random, tested on the rest, 20 draws (their set-up): G-mean | 0.9300 (sd 0.0077) |
| Ours: best single, chosen on training (test part) | 0.9423 |
| Ours: CFA's choice, chosen on training (test part) | 0.9448 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9488 | 0.9423 | [0.9250, 0.9591] | - |
| cfa | WSCDS of lr, mlp | 0.9487 | 0.9448 | [0.9277, 0.9598] | [-0.0034, +0.0094] no gain shown |
| type:ASC | ASC of lr, mlp | 0.9485 | 0.9447 | [0.9277, 0.9598] | [-0.0036, +0.0092] no gain shown |
| type:ARC | ARC of lr, mlp | 0.9477 | 0.9436 | [0.9259, 0.9585] | [-0.0055, +0.0087] no gain shown |
| type:WSCDS | WSCDS of lr, mlp | 0.9487 | 0.9448 | [0.9277, 0.9598] | [-0.0034, +0.0094] no gain shown |
| type:WRCDS | WRCDS of lr, mlp | 0.9476 | 0.9436 | [0.9259, 0.9585] | [-0.0053, +0.0089] no gain shown |
| type:WSCP | WSCP of lr, mlp | 0.9485 | 0.9447 | [0.9277, 0.9598] | [-0.0036, +0.0092] no gain shown |
| type:WRCP | WRCP of lr, mlp | 0.9477 | 0.9436 | [0.9259, 0.9585] | [-0.0055, +0.0087] no gain shown |
| k2 | WSCDS of lr, mlp | 0.9487 | 0.9448 | [0.9277, 0.9598] | [-0.0034, +0.0094] no gain shown |
| k3 | ASC of lr, svm, mlp | 0.9480 | 0.9454 | [0.9286, 0.9607] | [-0.0018, +0.0088] no gain shown |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.9470 | 0.9416 | [0.9248, 0.9571] | [-0.0058, +0.0052] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9467 | 0.9454 | [0.9288, 0.9609] | [-0.0017, +0.0089] no gain shown |

## Every model

Training = out-of-fold G-mean; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9433 | 0.9433 | 0.9437 | 0.9437 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.9374 | 0.9374 | 0.9351 | 0.9354 | yes | B | 0.1 |
| SVM (RBF kernel) | kernel | 0.9411 | 0.9411 | 0.9418 | 0.9418 | yes | C | 31.8 |
| XGBoost | boosted trees | 0.9417 | 0.9417 | 0.9384 | 0.9385 | yes | D | 6.5 |
| neural network (MLP) | neural network | 0.9488 | 0.9488 | 0.9423 | 0.9424 | yes | E | 6.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9836 | WRCDS of knn+xgb+mlp: 0.9814 | [-0.0054, +0.0004] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.0280 | WRCDS | +0.0003 |
| AD | lr, xgb | 0.0275 | ASC | +0.0001 |
| BD | knn, xgb | 0.0265 | WSCDS | +0.0028 |
| AE | lr, mlp | 0.0261 | WSCDS | +0.0011 |
| CE | svm, mlp | 0.0232 | WSCDS | +0.0023 |
| BE | knn, mlp | 0.0229 | WSCDS | -0.0004 |
| AB | lr, knn | 0.0143 | ARC | -0.0058 |
| BC | knn, svm | 0.0133 | ASC | -0.0015 |
| DE | xgb, mlp | 0.0131 | WSCP | +0.0019 |
| AC | lr, svm | 0.0096 | WSCDS | -0.0013 |

## Notes

- Their training sets are balanced and tiny (400 candidates); the CFA run trains on 80% of all candidates.
- 17,898 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

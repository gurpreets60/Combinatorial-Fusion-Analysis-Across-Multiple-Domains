# PHY-07: Kepler planet candidates

Run 2026-12-13 07:33 (0.32 min). 9,564 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: McCauliff S.D., Jenkins J.M., Catanzarite J., Burke C.J., Coughlin J.L., Twicken J.D., et al. (2015). Automatic classification of Kepler planetary transit candidates. The Astrophysical Journal 806(1), 6

## What was done, in order

1. **Split.** One random split (seed 0): 7,650 training items and 1,914 test items (50 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5068; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8987, test **0.9018**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.8992, test **0.9033**.
- No skill on the test part (the training class shares): 0.5068.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0058, +0.0089]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9018 (XGBoost), best combination 0.9033 (ASC of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.9033; difference [-0.0058, +0.0089]: no gain shown.

On the test part, 4 of 156 combinations score better than the best single model, and 29 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 2 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| McCauliff et al. 2015 (abstract): Autovetter random forest, 3 classes of threshold-crossing events, Q1-Q12 labels: overall error rate 5.85%, i.e. accuracy | 0.9415 |
| Ours: best single, chosen on training (test part) | 0.9018 |
| Ours: CFA's choice, chosen on training (test part) | 0.9033 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8987 | 0.9018 | [0.8887, 0.9143] | - |
| cfa | WSCDS of xgb, mlp | 0.8992 | 0.9033 | [0.8903, 0.9164] | [-0.0058, +0.0089] no gain shown |
| type:ASC | ASC of svm, xgb | 0.8983 | 0.8986 | [0.8856, 0.9122] | [-0.0094, +0.0037] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.8944 | 0.8992 | [0.8861, 0.9122] | [-0.0115, +0.0063] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.8992 | 0.9033 | [0.8903, 0.9164] | [-0.0058, +0.0089] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.8940 | 0.9007 | [0.8877, 0.9148] | [-0.0089, +0.0068] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.8986 | 0.8981 | [0.8840, 0.9112] | [-0.0104, +0.0031] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.8942 | 0.8986 | [0.8856, 0.9117] | [-0.0120, +0.0057] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.8992 | 0.9033 | [0.8903, 0.9164] | [-0.0058, +0.0089] no gain shown |
| k3 | WSCDS of knn, xgb, mlp | 0.8959 | 0.8971 | [0.8840, 0.9101] | [-0.0131, +0.0031] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.8933 | 0.8939 | [0.8804, 0.9080] | [-0.0167, +0.0005] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.8912 | 0.8918 | [0.8783, 0.9049] | [-0.0199, +0.0005] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8556 | 0.8556 | 0.8563 | 0.8563 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8465 | 0.8465 | 0.8443 | 0.8443 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8699 | 0.8699 | 0.8793 | 0.8793 | yes | C | 4.8 |
| XGBoost | boosted trees | 0.8987 | 0.8987 | 0.9018 | 0.9018 | yes | D | 3.9 |
| neural network (MLP) | neural network | 0.8749 | 0.8749 | 0.8814 | 0.8814 | yes | E | 6.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9718 | WSCDS of xgb+mlp: 0.9685 | [-0.0054, -0.0012] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2794 | WSCP | -0.0037 |
| CE | svm, mlp | 0.2509 | WRCDS | +0.0042 |
| AC | lr, svm | 0.2074 | WSCDS | -0.0021 |
| BC | knn, svm | 0.1894 | WSCDS | -0.0131 |
| BD | knn, xgb | 0.1321 | WSCDS | -0.0026 |
| AD | lr, xgb | 0.1118 | WSCDS | -0.0010 |
| BE | knn, mlp | 0.0916 | WSCP | -0.0042 |
| AE | lr, mlp | 0.0691 | WSCDS | +0.0047 |
| AB | lr, knn | 0.0490 | ASC | +0.0021 |
| DE | xgb, mlp | 0.0471 | WSCDS | +0.0016 |

## Notes

- Not the same task: the Autovetter sorts threshold-crossing events into planet candidate, astrophysical false positive and non-transiting phenomenon; here objects of interest are sorted into two classes with today's labels.
- Uncertainties (the _err columns) are left out; the values are kept.
- 9,564 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# MED-07: Sepsis survival from three features

Run 2026-12-13 06:04 (1.73 min). 110,204 rows. Measure: average precision (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Chicco D., Jurman G. (2020). Survival prediction of patients with sepsis from age, sex, and septic episode number alone. Scientific Reports 10, 17156

## What was done, in order

1. **Split.** One random split (seed 0): 88,163 training items and 22,041 test items (3 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of average precision: 0.9265; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9679, test **0.9684**.
- CFA's choice (chosen on training): **WSCDS of ADE** (logistic regression, XGBoost, neural network (MLP)): training 0.9680, test **0.9686**.
- No skill on the test part (the training class shares): 0.9265.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0001, +0.0005]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9684 (neural network (MLP)), best combination 0.9686 (WSCP of ADE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb+mlp, test 0.9686; difference [-0.0001, +0.0005]: no gain shown.

On the test part, 34 of 156 combinations score better than the best single model, and 34 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 26 | 4 of 26 |
| Diversity strength | 8 of 26 | 4 of 26 |
| Performance | 7 of 26 | 4 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Chicco & Jurman 2020 (abstract): top PR AUC on the primary cohort | 0.966 |
| Ours: best single, chosen on training (test part) | 0.9684 |
| Ours: CFA's choice, chosen on training (test part) | 0.9686 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9679 | 0.9684 | [0.9661, 0.9706] | - |
| cfa | WSCDS of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9707] | [-0.0001, +0.0005] no gain shown |
| type:ASC | ASC of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9707] | [-0.0001, +0.0005] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9708] | [-0.0001, +0.0005] no gain shown |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9707] | [-0.0001, +0.0005] no gain shown |
| type:WRCDS | WRCDS of lr, mlp | 0.9679 | 0.9686 | [0.9663, 0.9708] | [-0.0001, +0.0004] no gain shown |
| type:WSCP | WSCP of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9707] | [-0.0001, +0.0005] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9708] | [-0.0001, +0.0005] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9680 | 0.9684 | [0.9661, 0.9706] | [-0.0003, +0.0003] no gain shown |
| k3 | WSCDS of lr, xgb, mlp | 0.9680 | 0.9686 | [0.9663, 0.9707] | [-0.0001, +0.0005] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9679 | 0.9685 | [0.9662, 0.9707] | [-0.0002, +0.0003] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9678 | 0.9684 | [0.9661, 0.9706] | [-0.0004, +0.0003] no gain shown |

## Every model

Training = out-of-fold average precision; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9676 | 0.9676 | 0.9684 | 0.9684 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.9463 | 0.9463 | 0.9464 | 0.9464 | yes | B | 1.7 |
| SVM (RBF kernel) | kernel | 0.9668 | 0.9668 | 0.9673 | 0.9673 | yes | C | 48.7 |
| XGBoost | boosted trees | 0.9671 | 0.9671 | 0.9679 | 0.9678 | yes | D | 2.9 |
| neural network (MLP) | neural network | 0.9679 | 0.9679 | 0.9684 | 0.9684 | yes | E | 34.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | mlp (ASC): 0.7102 | WRCDS of lr+mlp: 0.7114 | [-0.0000, +0.0025] no gain shown |
| MCC | lr, knn, svm, xgb, mlp | lr (ASC): 0.1597 | WSCP of knn+xgb+mlp: 0.1618 | [-0.0042, +0.0084] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.3040 | WSCP | -0.0005 |
| AB | lr, knn | 0.2870 | WSCP | -0.0004 |
| DE | xgb, mlp | 0.2333 | WSCDS | +0.0000 |
| AD | lr, xgb | 0.2172 | ARC | +0.0001 |
| CE | svm, mlp | 0.1558 | WSCDS | -0.0002 |
| BC | knn, svm | 0.1501 | WSCP | -0.0011 |
| AC | lr, svm | 0.1397 | WSCDS | -0.0001 |
| BD | knn, xgb | 0.0785 | WSCP | -0.0018 |
| CD | svm, xgb | 0.0784 | WRCP | -0.0000 |
| AE | lr, mlp | 0.0204 | WRCP | +0.0001 |

## Notes

- The primary cohort (110,204 admissions) is used; the paper's smaller study cohort and Korean validation cohort are not.
- With 92.6% survivors, a model without skill already has PR AUC 0.926 (survival positive); the report gives that level on the test part.
- 110,204 rows: the SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

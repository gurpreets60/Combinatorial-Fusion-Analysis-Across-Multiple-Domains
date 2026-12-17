# MS-01: Critical-illness survival, step 1: hospital death (SUPPORT)

Run 2026-12-13 08:21 (0.27 min). 9,105 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Knaus W.A., Harrell F.E., Lynn J., Goldman L., Phillips R.S., Connors A.F., Dawson N.V., Fulkerson W.J., Califf R.M., Desbiens N., Layde P., Oye R.K., Bellamy P.E., Hakim R.B., Wagner D.P. (1995). The SUPPORT prognostic model: objective estimates of survival for seriously ill hospitalized adults. Annals of Internal Medicine 122(3), 191-203

## What was done, in order

1. **Split.** One random split (seed 0): 7,284 training items and 1,821 test items (32 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.8619, test **0.8661**.
- CFA's choice (chosen on training): **WSCP of AD** (logistic regression, XGBoost): training 0.8655, test **0.8674**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0033, +0.0056]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8661 (logistic regression), best combination 0.8691 (WRCDS of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+xgb, test 0.8674; difference [-0.0033, +0.0056]: no gain shown.

On the test part, 39 of 156 combinations score better than the best single model, and 73 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 7 of 26 |
| Diversity strength | 3 of 26 | 11 of 26 |
| Performance | 6 of 26 | 6 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Knaus et al. 1995: SUPPORT model, ROC area for surviving 180 days (validation patients) | 0.79 |
| Reproduced here: the SUPPORT model's 6-month estimate in the file, our test part: ROC area for surviving 180 days | 0.7883 |
| Ours: best single, chosen on training (test part) | 0.8661 |
| Ours: CFA's choice, chosen on training (test part) | 0.8674 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8619 | 0.8661 | [0.8486, 0.8837] | - |
| cfa | WSCP of lr, xgb | 0.8655 | 0.8674 | [0.8493, 0.8842] | [-0.0033, +0.0056] no gain shown |
| type:ASC | ASC of lr, xgb | 0.8655 | 0.8674 | [0.8493, 0.8842] | [-0.0034, +0.0056] no gain shown |
| type:ARC | ARC of lr, xgb | 0.8653 | 0.8686 | [0.8503, 0.8856] | [-0.0021, +0.0068] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.8650 | 0.8668 | [0.8489, 0.8835] | [-0.0046, +0.0056] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.8655 | 0.8691 | [0.8508, 0.8861] | [-0.0008, +0.0066] no gain shown |
| type:WSCP | WSCP of lr, xgb | 0.8655 | 0.8674 | [0.8493, 0.8842] | [-0.0033, +0.0056] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.8653 | 0.8686 | [0.8504, 0.8855] | [-0.0021, +0.0068] no gain shown |
| k2 | WSCP of lr, xgb | 0.8655 | 0.8674 | [0.8493, 0.8842] | [-0.0033, +0.0056] no gain shown |
| k3 | WSCDS of lr, xgb, mlp | 0.8648 | 0.8673 | [0.8487, 0.8844] | [-0.0033, +0.0054] no gain shown |
| k4 | WSCP of lr, knn, xgb, mlp | 0.8643 | 0.8679 | [0.8494, 0.8847] | [-0.0038, +0.0072] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8634 | 0.8668 | [0.8481, 0.8837] | [-0.0051, +0.0064] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8619 | 0.8619 | 0.8661 | 0.8661 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8254 | 0.8254 | 0.8281 | 0.8281 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8361 | 0.8361 | 0.8358 | 0.8358 | yes | C | 5.5 |
| XGBoost | boosted trees | 0.8576 | 0.8576 | 0.8584 | 0.8584 | yes | D | 3.4 |
| neural network (MLP) | neural network | 0.8558 | 0.8558 | 0.8627 | 0.8627 | yes | E | 5.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | lr (ASC): 0.6950 | WRCDS of lr+xgb: 0.7055 | [+0.0001, +0.0192] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1623 | WRCDS | +0.0011 |
| CE | svm, mlp | 0.1322 | WRCDS | -0.0019 |
| AC | lr, svm | 0.1250 | WRCDS | -0.0017 |
| BD | knn, xgb | 0.0969 | WSCP | +0.0006 |
| BC | knn, svm | 0.0950 | WSCDS | +0.0087 |
| BE | knn, mlp | 0.0740 | WRCDS | -0.0014 |
| AB | lr, knn | 0.0682 | WRCDS | -0.0010 |
| AD | lr, xgb | 0.0432 | WSCP | +0.0013 |
| DE | xgb, mlp | 0.0381 | ASC | +0.0025 |
| AE | lr, mlp | 0.0149 | WSCP | -0.0006 |

## Step 2: survival (Cox model)

Cox models fitted on the 7,284 training patients, judged on the 1,821 test patients (1,211 deaths during follow-up).

| Survival model | Harrell's C (test) | 95% CI | ROC area, died within 180 days (test) |
|---|---|---|---|
| Cox: CFA's choice (step 1 score) + age, sex, disease group | 0.7186 | [0.7026, 0.7334] | 0.7734 |
| Cox: best single model (step 1 score) + age, sex, disease group | 0.7208 | [0.7057, 0.7361] | 0.7760 |
| Cox: age, sex, disease group only | 0.6490 | [0.6328, 0.6642] | 0.6966 |
| SUPPORT model's 6-month survival estimate (in the file) | 0.7205 | [0.7045, 0.7355] | 0.7883 |

C with CFA's choice minus C with the best single model, 95% bootstrap interval [-0.0065, +0.0016]: **no gain shown**.
C with the best single model's score minus C without a score: [+0.0586, +0.0853] (beat).

Knaus et al. (1995) report a ROC area of 0.79 for surviving 180 days with the SUPPORT model (validation patients); its estimate in the file scores 0.7883 on our test part.

## Notes

- Left out because they are known only later or are the answers: death, hospital death, length of stay, follow-up time, costs and charges, the average TISS score of days 3-25, functional disability at 2 months, the DNR order and its day. Left out as other models' answers: the SUPPORT model's 2- and 6-month survival estimates and the physicians' prognoses (the 6-month estimate is used below as the published reference).
- Missing values (urine 53%, glucose 49%, albumin 37%, ...): numbers get the training median, categories a 'missing' level; Knaus et al. filled them with normal values instead.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

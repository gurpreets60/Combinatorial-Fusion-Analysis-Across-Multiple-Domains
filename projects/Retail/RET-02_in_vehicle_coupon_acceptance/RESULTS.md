# RET-02: In-vehicle coupon acceptance

Run 2026-12-13 06:48 (0.66 min). 12,684 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wang T., Rudin C., Doshi-Velez F., Liu Y., Klampfl E., MacNeille P. (2017). A Bayesian framework for learning rule sets for interpretable classification. Journal of Machine Learning Research 18(70), 1-37

## What was done, in order

1. **Split.** One random split (seed 0): 10,147 training items and 2,537 test items (24 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8322, test **0.8571**.
- CFA's choice (chosen on training): **WSCP of CD** (SVM (RBF kernel), XGBoost): training 0.8269, test **0.8548**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0037, -0.0011]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8571 (XGBoost), best combination 0.8548 (WSCP of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.8548; difference [-0.0037, -0.0011]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 31 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang et al. 2017, Table 3, Lasso, bar coupons, 5-fold AUC | 0.795 |
| Wang et al. 2017, Table 3, Lasso, takeaway food coupons, 5-fold AUC | 0.673 |
| Wang et al. 2017, Table 3, Lasso, coffee house coupons, 5-fold AUC | 0.786 |
| Wang et al. 2017, Table 3, Lasso, cheap restaurant coupons, 5-fold AUC | 0.769 |
| Wang et al. 2017, Table 3, Lasso, expensive restaurant coupons, 5-fold AUC | 0.706 |
| ... Bayesian rule set (BRS1), bar coupons | 0.773 |
| ... Bayesian rule set (BRS1), takeaway food coupons | 0.682 |
| ... Bayesian rule set (BRS1), coffee house coupons | 0.76 |
| ... Bayesian rule set (BRS1), cheap restaurant coupons | 0.736 |
| ... Bayesian rule set (BRS1), expensive restaurant coupons | 0.705 |
| Reproduced here: our logistic regression, bar coupons only, 5-fold CV (their set-up): AUC | 0.789 |
| Reproduced here: our logistic regression, takeaway food coupons only, 5-fold CV (their set-up): AUC | 0.668 |
| Reproduced here: our logistic regression, coffee house coupons only, 5-fold CV (their set-up): AUC | 0.783 |
| Reproduced here: our logistic regression, cheap restaurant coupons only, 5-fold CV (their set-up): AUC | 0.771 |
| Reproduced here: our logistic regression, expensive restaurant coupons only, 5-fold CV (their set-up): AUC | 0.701 |
| Ours: best single, chosen on training (test part) | 0.8571 |
| Ours: CFA's choice, chosen on training (test part) | 0.8548 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8322 | 0.8571 | [0.8430, 0.8718] | - |
| cfa | WSCP of svm, xgb | 0.8269 | 0.8548 | [0.8404, 0.8692] | [-0.0037, -0.0011] worse than the best single model |
| type:ASC | ASC of svm, xgb | 0.8266 | 0.8546 | [0.8403, 0.8690] | [-0.0039, -0.0011] worse than the best single model |
| type:ARC | ARC of svm, xgb | 0.8220 | 0.8506 | [0.8361, 0.8654] | [-0.0091, -0.0038] worse than the best single model |
| type:WSCDS | WSCDS of svm, xgb | 0.8255 | 0.8540 | [0.8395, 0.8685] | [-0.0047, -0.0015] worse than the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.8234 | 0.8519 | [0.8375, 0.8664] | [-0.0075, -0.0029] worse than the best single model |
| type:WSCP | WSCP of svm, xgb | 0.8269 | 0.8548 | [0.8404, 0.8692] | [-0.0037, -0.0011] worse than the best single model |
| type:WRCP | WRCP of svm, xgb | 0.8216 | 0.8503 | [0.8357, 0.8649] | [-0.0095, -0.0041] worse than the best single model |
| k2 | WSCP of svm, xgb | 0.8269 | 0.8548 | [0.8404, 0.8692] | [-0.0037, -0.0011] worse than the best single model |
| k3 | WSCP of svm, xgb, mlp | 0.8192 | 0.8421 | [0.8272, 0.8572] | [-0.0194, -0.0105] worse than the best single model |
| k4 | WSCP of knn, svm, xgb, mlp | 0.8164 | 0.8423 | [0.8268, 0.8576] | [-0.0197, -0.0097] worse than the best single model |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.8128 | 0.8342 | [0.8182, 0.8497] | [-0.0291, -0.0171] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7370 | 0.7370 | 0.7385 | 0.7385 | yes | A | 7.6 |
| nearest neighbours | neighbours | 0.7419 | 0.7419 | 0.7754 | 0.7754 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7966 | 0.7966 | 0.7491 | 0.7491 | yes | C | 20.8 |
| XGBoost | boosted trees | 0.8322 | 0.8322 | 0.8571 | 0.8571 | yes | D | 2.5 |
| neural network (MLP) | neural network | 0.7886 | 0.7886 | 0.8096 | 0.8096 | yes | E | 6.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7828 | ASC of svm+xgb: 0.7690 | [-0.0248, -0.0020] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1461 | WSCP | -0.0023 |
| CE | svm, mlp | 0.1407 | ARC | -0.0041 |
| BD | knn, xgb | 0.1149 | WSCDS | -0.0088 |
| BE | knn, mlp | 0.1062 | WSCP | +0.0100 |
| AD | lr, xgb | 0.0778 | WSCDS | -0.0188 |
| AC | lr, svm | 0.0773 | WSCDS | -0.0079 |
| AE | lr, mlp | 0.0694 | WSCDS | -0.0137 |
| BC | knn, svm | 0.0524 | WSCDS | +0.0132 |
| AB | lr, knn | 0.0382 | ARC | +0.0149 |
| DE | xgb, mlp | 0.0140 | WSCDS | -0.0129 |

## Notes

- The paper fits one model per coupon type; the CFA run fits one model to all coupons, with the coupon type as an input, so its AUC is not the same experiment as the table.
- 'car' (answered by 108 people) is left out; the 74 repeated answers are kept.
- 12,684 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

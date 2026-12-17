# MS-23: Supply chain: late-delivery risk, then shipping days (DataCo), step 1 of 2: late or not

Run 2026-12-13 08:19 (0.68 min). 180,519 rows. Measure: F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of machine learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer), whole groups on one side; the same items are test items in every step: 144,415 training items and 36,104 test items (32 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of F1: 0.7083; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.7213, test **0.7220**.
- CFA's choice (chosen on training): **ASC of ACD** (logistic regression, SVM (RBF kernel), XGBoost): training 0.7232, test **0.7232**.
- No skill on the test part (the training class shares): 0.7083.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0015, +0.0038]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7220 (XGBoost), best combination 0.7249 (WSCDS of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm+xgb, test 0.7232; difference [-0.0015, +0.0038]: no gain shown.

On the test part, 21 of 156 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 2 of 26 |
| Diversity strength | 3 of 26 | 2 of 26 |
| Performance | 6 of 26 | 2 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Dwivedi et al. 2025: random forest accuracy for late delivery (their inputs include delivery status, which is the answer, and columns this data set does not have); see MFG-13 | 0.90443 |
| Ours: best single, chosen on training (test part) | 0.7220 |
| Ours: CFA's choice, chosen on training (test part) | 0.7232 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7213 | 0.7220 | [0.7180, 0.7265] | - |
| cfa | ASC of lr, svm, xgb | 0.7232 | 0.7232 | [0.7189, 0.7278] | [-0.0015, +0.0038] no gain shown |
| type:ASC | ASC of lr, svm, xgb | 0.7232 | 0.7232 | [0.7189, 0.7278] | [-0.0015, +0.0038] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.7200 | 0.7219 | [0.7180, 0.7265] | [-0.0010, +0.0007] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.7231 | 0.7249 | [0.7206, 0.7295] | [+0.0004, +0.0052] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.7201 | 0.7216 | [0.7177, 0.7261] | [-0.0012, +0.0003] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.7231 | 0.7232 | [0.7189, 0.7279] | [-0.0014, +0.0039] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.7200 | 0.7216 | [0.7176, 0.7261] | [-0.0013, +0.0003] no gain shown |
| k2 | ASC of lr, xgb | 0.7231 | 0.7248 | [0.7204, 0.7294] | [+0.0003, +0.0051] beat the best single model |
| k3 | ASC of lr, svm, xgb | 0.7232 | 0.7232 | [0.7189, 0.7278] | [-0.0015, +0.0038] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.7204 | 0.7227 | [0.7185, 0.7273] | [-0.0013, +0.0025] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7155 | 0.7178 | [0.7136, 0.7225] | [-0.0065, -0.0018] worse than the best single model |

## Every model

Training = out-of-fold F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7117 | 0.7117 | 0.7088 | 0.7088 | yes | A | 12.3 |
| nearest neighbours | neighbours | 0.7083 | 0.7083 | 0.7081 | 0.7081 | yes | B | 4.6 |
| SVM (RBF kernel) | kernel | 0.7191 | 0.7191 | 0.7182 | 0.7182 | yes | C | 57.2 |
| XGBoost | boosted trees | 0.7213 | 0.7213 | 0.7220 | 0.7220 | yes | D | 8.0 |
| neural network (MLP) | neural network | 0.7190 | 0.7190 | 0.7208 | 0.7208 | yes | E | 66.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7179 | WSCP of lr+xgb: 0.7204 | [+0.0016, +0.0033] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.1972 | WRCDS | -0.0019 |
| AE | lr, mlp | 0.1955 | WSCDS | -0.0044 |
| DE | xgb, mlp | 0.1804 | ASC | -0.0004 |
| BE | knn, mlp | 0.1798 | ARC | -0.0128 |
| AB | lr, knn | 0.1148 | WRCP | -0.0001 |
| AD | lr, xgb | 0.0967 | ASC | +0.0027 |
| BC | knn, svm | 0.0844 | WRCDS | -0.0093 |
| CD | svm, xgb | 0.0666 | WSCP | +0.0024 |
| BD | knn, xgb | 0.0567 | WSCP | -0.0059 |
| AC | lr, svm | 0.0435 | WSCP | -0.0046 |

## In the chain

Step 1 of 2. Scores passed on from earlier steps: none (first step).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | ASC of lr+svm+xgb | 0.7232 |
| best single passed on, best single here | XGBoost (ASC) | 0.7220 |

Difference (+ = the CFA chain better), 95% interval [-0.0015, +0.0038]: **no gain shown**.

## Notes

- Step 1 of a 2-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): none (first step). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Late means the real shipping days exceed the scheduled days (an input), so the two steps ask nearly the same question in two forms: a yes/no and a number of days.
- Left out because they are recorded after delivery and give the answer away: real shipping days (the step 2 answer), delivery status, shipping date, order status. Left out as names and codes: customer names, street, e-mail, password, zip codes, IDs.
- 180,519 rows: one split. The SVM and SVR are replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

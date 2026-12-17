# FIN-06: Taiwanese company bankruptcy

Run 2026-12-13 05:30 (2.59 min). 6,819 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Liang D., Lu C.-C., Tsai C.-F., Shih G.-A. (2016). Financial ratios and corporate governance indicators in bankruptcy prediction: a comprehensive study. European Journal of Operational Research 252(2), 561-572 (239 bankrupt and 239 matched non-bankrupt firms, 10-fold cross-validation; Table 5, financial ratios only)

## What was done, in order

1. **Split.** One random split (seed 0): 5,455 training items and 1,364 test items (95 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9411, test **0.9485**.
- CFA's choice (chosen on training): **WSCP of ACDE** (logistic regression, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9435, test **0.9316**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0453, +0.0021]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9485 (XGBoost), best combination 0.9485 (WRCDS of ACD).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0039** (sd 0.0074); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.89, p = 0.394: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+svm+xgb+mlp, test 0.9316; difference [-0.0453, +0.0021]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 54 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9485 (xgb (ASC)) | mean 0.9409, range 0.9225 to 0.9616 |
| CFA's choice, test | 0.9316 (WSCP of lr+svm+xgb+mlp) | mean 0.9370, range 0.9116 to 0.9631 |
| CFA minus best single | -0.0169, 95% CI [-0.0453, +0.0021] | mean -0.0039, sd 0.0074, range -0.0169 to +0.0054 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.89, p = 0.394: no gain shown |

Between splits the best single model's test AUC moved over 0.0391 and the difference over 0.0223 (one split's 95% interval is 0.0274 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9485 | yes | WSCP of lr+svm+xgb+mlp | 0.9316 | -0.0169 [-0.0453, +0.0021] | no gain shown | 5 of 10 | 0% |
| 1 | xgb (ASC): 0.9337 | yes | WSCDS of lr+xgb | 0.9390 | +0.0054 [-0.0138, +0.0284] | no gain shown | 5 of 10 | 29% |
| 2 | xgb (ASC): 0.9616 | yes | WRCDS of svm+xgb+mlp | 0.9602 | -0.0014 [-0.0083, +0.0040] | no gain shown | 5 of 10 | 4% |
| 3 | xgb (ASC): 0.9371 | yes | WRCDS of knn+svm+xgb+mlp | 0.9216 | -0.0156 [-0.0292, -0.0037] | worse than the best single model | 5 of 10 | 0% |
| 4 | xgb (ASC): 0.9429 | yes | WSCDS of lr+xgb | 0.9402 | -0.0027 [-0.0143, +0.0082] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.9484 | yes | ARC of knn+xgb | 0.9440 | -0.0044 [-0.0102, +0.0018] | no gain shown | 5 of 10 | 9% |
| 6 | xgb (ASC): 0.9467 | yes | WSCP of lr+knn+svm+xgb+mlp | 0.9451 | -0.0016 [-0.0226, +0.0172] | no gain shown | 5 of 10 | 44% |
| 7 | xgb (ASC): 0.9244 | yes | ARC of lr+xgb | 0.9252 | +0.0007 [-0.0135, +0.0139] | no gain shown | 5 of 10 | 32% |
| 8 | xgb (ASC): 0.9609 | yes | ARC of lr+knn+xgb | 0.9631 | +0.0022 [-0.0055, +0.0122] | no gain shown | 7 of 10 | 31% |
| 9 | xgb (ASC): 0.9225 | yes | ARC of xgb+mlp | 0.9116 | -0.0108 [-0.0251, +0.0016] | no gain shown | 6 of 10 | 8% |
| 10 | xgb (ASC): 0.9233 | yes | WRCDS of lr+knn+svm+xgb | 0.9259 | +0.0026 [-0.0104, +0.0177] | no gain shown | 5 of 10 | 10% |

## Beside the paper's numbers

| | Value |
|---|---|
| Liang et al. 2016, SVM, average accuracy, financial ratios only | 0.791 |
| ... k nearest neighbours | 0.765 |
| ... CART | 0.784 |
| ... multilayer perceptron | 0.761 |
| ... naive Bayes | 0.686 |
| Reproduced here: our svm, matched sample of 220 + 220 firms, 10-fold cross-validation (their set-up) | accuracy 0.8750 (sd 0.0654) |
| Reproduced here: our knn, matched sample of 220 + 220 firms, 10-fold cross-validation (their set-up) | accuracy 0.8636 (sd 0.0719) |
| Reproduced here: our mlp, matched sample of 220 + 220 firms, 10-fold cross-validation (their set-up) | accuracy 0.8636 (sd 0.0615) |
| Ours: best single, chosen on training (test part) | 0.9485 |
| Ours: CFA's choice, chosen on training (test part) | 0.9316 |
| Ours over 11 splits: best single, mean | 0.9409 |
| Ours over 11 splits: CFA's choice, mean | 0.9370 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9411 | 0.9485 | [0.9202, 0.9687] | - |
| cfa | WSCP of lr, svm, xgb, mlp | 0.9435 | 0.9316 | [0.8781, 0.9621] | [-0.0453, +0.0021] no gain shown |
| type:ASC | ASC of lr, svm, xgb, mlp | 0.9434 | 0.9314 | [0.8773, 0.9619] | [-0.0459, +0.0022] no gain shown |
| type:ARC | ARC of lr, svm, xgb, mlp | 0.9398 | 0.9465 | [0.9157, 0.9663] | [-0.0128, +0.0095] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.9366 | 0.9449 | [0.9192, 0.9649] | [-0.0156, +0.0082] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.9393 | 0.9461 | [0.9151, 0.9669] | [-0.0129, +0.0093] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb, mlp | 0.9435 | 0.9316 | [0.8781, 0.9621] | [-0.0453, +0.0021] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.9396 | 0.9460 | [0.9139, 0.9660] | [-0.0135, +0.0092] no gain shown |
| k2 | ARC of knn, xgb | 0.9382 | 0.9463 | [0.9222, 0.9642] | [-0.0091, +0.0055] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.9411 | 0.9275 | [0.8716, 0.9616] | [-0.0532, -0.0001] worse than the best single model |
| k4 | WSCP of lr, svm, xgb, mlp | 0.9435 | 0.9316 | [0.8781, 0.9621] | [-0.0453, +0.0021] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9420 | 0.9422 | [0.9178, 0.9619] | [-0.0222, +0.0105] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9190 | 0.9190 | 0.9321 | 0.9320 | yes | A | 1.0 |
| nearest neighbours | neighbours | 0.8393 | 0.8393 | 0.8605 | 0.8605 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.8730 | 0.8730 | 0.8933 | 0.8933 | yes | C | 1.5 |
| XGBoost | boosted trees | 0.9411 | 0.9411 | 0.9485 | 0.9485 | yes | D | 3.7 |
| neural network (MLP) | neural network | 0.9076 | 0.9076 | 0.9275 | 0.9275 | yes | E | 4.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.4677 | WRCDS of lr+xgb: 0.4301 | [-0.1048, +0.0213] no gain shown |
| balanced accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8765 | ARC of knn+xgb: 0.8663 | [-0.0443, +0.0150] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1822 | WRCDS | -0.0022 |
| AC | lr, svm | 0.1711 | WRCDS | +0.0069 |
| BC | knn, svm | 0.1663 | WSCP | +0.0284 |
| CE | svm, mlp | 0.1626 | WSCP | -0.0064 |
| BD | knn, xgb | 0.0455 | ARC | -0.0022 |
| DE | xgb, mlp | 0.0411 | ARC | -0.0039 |
| AD | lr, xgb | 0.0326 | ARC | -0.0011 |
| AE | lr, mlp | 0.0280 | WSCDS | +0.0041 |
| AB | lr, knn | 0.0272 | WSCP | +0.0009 |
| BE | knn, mlp | 0.0159 | WSCP | +0.0033 |

## Notes

- The UCI file has 220 bankrupt firms where the paper had 239, and only the financial ratios (the paper also used corporate-governance indicators); the paper's best numbers with those indicators (about 81%) are not comparable here.
- The main runs use all 6,819 firms, as the data set comes; the matched sample is used only to reproduce the paper's number.
- The paper's non-bankrupt firms were chosen to match the bankrupt ones (similar size, same industry), which makes them harder to tell apart; the file does not say which firms those were, so ours are drawn at random. That likely explains our higher accuracy on the matched sample (SVM 87.5% against 79.1%).
- 220 bankrupt firms: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

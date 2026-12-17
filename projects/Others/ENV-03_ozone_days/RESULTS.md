# ENV-03: Ozone days (eight-hour peak)

Run 2026-12-13 07:14 (0.84 min). 2,534 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zhang K., Fan W. (2008). Forecasting skewed biased stochastic ozone days: analyses, solutions and beyond. Knowledge and Information Systems 14(3), 299-326

## What was done, in order

1. **Split.** One random split (seed 0): 2,027 training items and 507 test items (73 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9173, test **0.9113**.
- CFA's choice (chosen on training): **ARC of ACDE** (logistic regression, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9305, test **0.9310**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0060, +0.0473]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9183 (neural network (MLP)), best combination 0.9363 (WRCP of BCE).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0140** (sd 0.0133); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.80, p = 0.103: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+svm+xgb+mlp, test 0.9310; difference [-0.0060, +0.0473]: no gain shown.

On the test part, 151 of 156 combinations score better than the best single model, and 147 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 25 of 26 | 26 of 26 |
| Diversity strength | 23 of 26 | 26 of 26 |
| Performance | 25 of 26 | 26 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9113 (xgb (ASC)) | mean 0.9167, range 0.8923 to 0.9461 |
| CFA's choice, test | 0.9310 (ARC of lr+svm+xgb+mlp) | mean 0.9307, range 0.9087 to 0.9490 |
| CFA minus best single | +0.0197, 95% CI [-0.0060, +0.0473] | mean +0.0140, sd 0.0133, range -0.0047 to +0.0446 |
| Verdict | no gain shown | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.80, p = 0.103: no gain shown |

Between splits the best single model's test AUC moved over 0.0537 and the difference over 0.0493 (one split's 95% interval is 0.0382 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9113 | yes | ARC of lr+svm+xgb+mlp | 0.9310 | +0.0197 [-0.0060, +0.0473] | no gain shown | 5 of 10 | 97% |
| 1 | xgb (ASC): 0.9334 | yes | WRCDS of lr+svm+xgb | 0.9394 | +0.0060 [-0.0143, +0.0236] | no gain shown | 6 of 10 | 66% |
| 2 | lr (ASC): 0.8923 | yes | WRCDS of lr+knn+svm+xgb | 0.9369 | +0.0446 [+0.0251, +0.0636] | beat the best single model | 6 of 10 | 100% |
| 3 | xgb (ASC): 0.9002 | yes | ARC of lr+knn+svm+xgb+mlp | 0.9087 | +0.0085 [-0.0083, +0.0306] | no gain shown | 5 of 10 | 37% |
| 4 | xgb (ASC): 0.9184 | yes | ARC of lr+knn+svm+xgb+mlp | 0.9337 | +0.0153 [-0.0013, +0.0355] | no gain shown | 5 of 10 | 85% |
| 5 | xgb (ASC): 0.8940 | yes | WRCDS of lr+knn+svm+xgb | 0.9149 | +0.0209 [+0.0005, +0.0450] | beat the best single model | 5 of 10 | 61% |
| 6 | xgb (ASC): 0.9397 | yes | ARC of lr+knn+svm+xgb+mlp | 0.9490 | +0.0093 [-0.0041, +0.0247] | no gain shown | 5 of 10 | 70% |
| 7 | xgb (ASC): 0.8969 | yes | WRCP of lr+svm+xgb+mlp | 0.9180 | +0.0211 [+0.0024, +0.0432] | beat the best single model | 5 of 10 | 97% |
| 8 | xgb (ASC): 0.9315 | yes | WRCP of lr+svm+xgb+mlp | 0.9268 | -0.0047 [-0.0196, +0.0088] | no gain shown | 5 of 10 | 0% |
| 9 | mlp (ASC): 0.9204 | yes | ARC of lr+svm+xgb+mlp | 0.9350 | +0.0146 [-0.0012, +0.0361] | no gain shown | 5 of 10 | 97% |
| 10 | xgb (ASC): 0.9461 | yes | WRCP of lr+knn+svm+xgb+mlp | 0.9445 | -0.0016 [-0.0202, +0.0149] | no gain shown | 5 of 10 | 7% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zhang & Fan 2008: results of their ensembles; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9113 |
| Ours: CFA's choice, chosen on training (test part) | 0.9310 |
| Ours over 11 splits: best single, mean | 0.9167 |
| Ours over 11 splits: CFA's choice, mean | 0.9307 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9173 | 0.9113 | [0.8484, 0.9634] | - |
| cfa | ARC of lr, svm, xgb, mlp | 0.9305 | 0.9310 | [0.8914, 0.9702] | [-0.0060, +0.0473] no gain shown |
| type:ASC | ASC of lr, svm, xgb, mlp | 0.9279 | 0.9295 | [0.8863, 0.9697] | [-0.0158, +0.0526] no gain shown |
| type:ARC | ARC of lr, svm, xgb, mlp | 0.9305 | 0.9310 | [0.8914, 0.9702] | [-0.0060, +0.0473] no gain shown |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.9266 | 0.9281 | [0.8837, 0.9688] | [-0.0106, +0.0452] no gain shown |
| type:WRCDS | WRCDS of lr, knn, svm, xgb, mlp | 0.9288 | 0.9305 | [0.8856, 0.9694] | [-0.0037, +0.0417] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb, mlp | 0.9280 | 0.9297 | [0.8869, 0.9697] | [-0.0151, +0.0529] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.9304 | 0.9308 | [0.8913, 0.9700] | [-0.0065, +0.0472] no gain shown |
| k2 | ARC of lr, svm | 0.9264 | 0.9293 | [0.8938, 0.9661] | [-0.0191, +0.0577] no gain shown |
| k3 | ARC of lr, svm, xgb | 0.9298 | 0.9296 | [0.8907, 0.9680] | [-0.0066, +0.0447] no gain shown |
| k4 | ARC of lr, svm, xgb, mlp | 0.9305 | 0.9310 | [0.8914, 0.9702] | [-0.0060, +0.0473] no gain shown |
| k5 | WRCP of lr, knn, svm, xgb, mlp | 0.9301 | 0.9343 | [0.8948, 0.9716] | [-0.0016, +0.0496] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9088 | 0.9088 | 0.9094 | 0.9093 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8727 | 0.8727 | 0.9137 | 0.9137 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.8972 | 0.8972 | 0.8994 | 0.8992 | yes | C | 0.2 |
| XGBoost | boosted trees | 0.9173 | 0.9173 | 0.9113 | 0.9110 | yes | D | 2.0 |
| neural network (MLP) | neural network | 0.9133 | 0.9133 | 0.9183 | 0.9182 | yes | E | 3.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.5479 | WSCDS of xgb+mlp: 0.5641 | [-0.0392, +0.0867] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.3413 | WRCDS | +0.0091 |
| CE | svm, mlp | 0.3181 | ARC | +0.0137 |
| AC | lr, svm | 0.3080 | ARC | +0.0199 |
| BC | knn, svm | 0.2909 | WSCDS | +0.0110 |
| BD | knn, xgb | 0.0907 | ARC | +0.0045 |
| AD | lr, xgb | 0.0597 | WRCP | +0.0099 |
| BE | knn, mlp | 0.0495 | WRCDS | +0.0083 |
| DE | xgb, mlp | 0.0479 | ARC | +0.0041 |
| AB | lr, knn | 0.0384 | WRCDS | +0.0096 |
| AE | lr, mlp | 0.0172 | ARC | +0.0005 |

## Notes

- 8% of the values are missing; they get the training median.
- Days are split at random; neighbouring days have similar weather.
- 2,534 rows and 160 ozone days: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

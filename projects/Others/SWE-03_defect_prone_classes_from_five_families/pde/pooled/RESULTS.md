# SWE-03: Defect-prone classes, Eclipse PDE UI, all inputs pooled (five models)

Run 2026-12-14 18:30 (1.32 min). 1,497 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 1,197 training items and 300 test items (76 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7812, test **0.7535**.
- CFA's choice (chosen on training): **ARC of BD** (nearest neighbours, XGBoost): training 0.7885, test **0.7608**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0262, +0.0397]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7535 (XGBoost), best combination 0.7608 (ARC of BD).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **-0.0011** (sd 0.0197); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.10, p = 0.924: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+svm+xgb+mlp, test 0.7110; difference [-0.1051, +0.0203]: no gain shown.

On the test part, 3 of 66 combinations score better than the best single model, and 17 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 1 of 11 |
| Diversity strength | 0 of 11 | 1 of 11 |
| Performance | 0 of 11 | 1 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7535 (xgb (ASC)) | mean 0.7769, range 0.7149 to 0.8043 |
| CFA's choice, test | 0.7608 (ARC of knn+xgb) | mean 0.7758, range 0.7330 to 0.8218 |
| CFA minus best single | +0.0073, 95% CI [-0.0262, +0.0397] | mean -0.0011, sd 0.0197, range -0.0383 to +0.0283 |
| Verdict | no gain shown | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.10, p = 0.924: no gain shown |

Between splits the best single model's test AUC moved over 0.0893 and the difference over 0.0666 (one split's 95% interval is 0.0757 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7535 | yes | ARC of knn+xgb | 0.7608 | +0.0073 [-0.0262, +0.0397] | no gain shown | 3 of 10 | 5% |
| 1 | xgb (ASC): 0.7935 | yes | WSCP of svm+xgb+mlp | 0.8218 | +0.0283 [-0.0188, +0.0749] | no gain shown | 2 of 10 | 96% |
| 2 | xgb (ASC): 0.7985 | yes | WSCP of lr+svm+xgb | 0.7848 | -0.0138 [-0.0547, +0.0295] | no gain shown | 2 of 10 | 0% |
| 3 | xgb (ASC): 0.7945 | yes | WSCP of lr+svm+xgb | 0.7562 | -0.0383 [-0.0973, +0.0221] | no gain shown | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.8043 | yes | ARC of knn+xgb | 0.8068 | +0.0025 [-0.0287, +0.0335] | no gain shown | 3 of 10 | 5% |
| 5 | xgb (ASC): 0.7979 | yes | ARC of knn+xgb+mlp | 0.7906 | -0.0073 [-0.0400, +0.0236] | no gain shown | 4 of 10 | 0% |
| 6 | xgb (ASC): 0.7149 | yes | ARC of knn+xgb | 0.7330 | +0.0180 [-0.0165, +0.0561] | no gain shown | 5 of 10 | 55% |
| 7 | xgb (ASC): 0.7916 | yes | ARC of knn+xgb | 0.7955 | +0.0039 [-0.0292, +0.0383] | no gain shown | 3 of 10 | 5% |
| 8 | xgb (ASC): 0.7432 | yes | ARC of knn+xgb | 0.7557 | +0.0126 [-0.0204, +0.0470] | no gain shown | 2 of 10 | 42% |
| 9 | xgb (ASC): 0.7775 | yes | ARC of xgb+mlp | 0.7491 | -0.0284 [-0.0610, +0.0069] | no gain shown | 2 of 10 | 25% |
| 10 | xgb (ASC): 0.7769 | yes | ARC of knn+xgb | 0.7797 | +0.0028 [-0.0301, +0.0387] | no gain shown | 2 of 10 | 12% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7812 | 0.7535 | [0.6824, 0.8115] | - |
| cfa | ARC of knn, xgb | 0.7885 | 0.7608 | [0.6856, 0.8268] | [-0.0262, +0.0397] no gain shown |
| type:ASC | ASC of lr, knn, svm, xgb | 0.7869 | 0.7067 | [0.6072, 0.7927] | [-0.1122, +0.0177] no gain shown |
| type:ARC | ARC of knn, xgb | 0.7885 | 0.7608 | [0.6856, 0.8268] | [-0.0262, +0.0397] no gain shown |
| type:WSCDS | WSCDS of lr, knn, svm, xgb | 0.7873 | 0.7042 | [0.6037, 0.7914] | [-0.1145, +0.0137] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.7875 | 0.7577 | [0.6780, 0.8259] | [-0.0356, +0.0408] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, xgb | 0.7873 | 0.7072 | [0.6070, 0.7934] | [-0.1120, +0.0171] no gain shown |
| type:WRCP | WRCP of knn, xgb | 0.7885 | 0.7604 | [0.6860, 0.8266] | [-0.0274, +0.0405] no gain shown |
| k2 | ARC of knn, xgb | 0.7885 | 0.7608 | [0.6856, 0.8268] | [-0.0262, +0.0397] no gain shown |
| k3 | WSCDS of lr, knn, xgb | 0.7863 | 0.7222 | [0.6326, 0.7999] | [-0.0879, +0.0240] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.7873 | 0.7072 | [0.6070, 0.7934] | [-0.1120, +0.0171] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7265 | 0.7265 | 0.6529 | 0.6530 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.7546 | 0.7546 | 0.6944 | 0.6945 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7346 | 0.7346 | 0.6310 | 0.6309 | yes | C | 0.2 |
| XGBoost | boosted trees | 0.7812 | 0.7812 | 0.7535 | 0.7534 | yes | D | 5.5 |
| neural network (MLP) | neural network | 0.7319 | 0.7319 | 0.6748 | 0.6749 | yes |  | 2.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb | xgb (ASC): 0.2941 | WSCP of lr+knn+xgb: 0.3607 | [-0.0028, +0.1191] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1533 | ARC | -0.0446 |
| BD | knn, xgb | 0.1259 | ARC | +0.0073 |
| AC | lr, svm | 0.0962 | WSCP | +0.0282 |
| BC | knn, svm | 0.0806 | WSCP | -0.0113 |
| AD | lr, xgb | 0.0771 | WSCDS | -0.0461 |
| AB | lr, knn | 0.0608 | WSCP | +0.0135 |

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

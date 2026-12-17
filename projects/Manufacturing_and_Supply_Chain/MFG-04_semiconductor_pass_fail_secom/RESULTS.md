# MFG-04: Semiconductor pass/fail (SECOM)

Run 2026-12-13 06:36 (4.4 min). 1,567 rows. Measure: balanced accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Munirathinam S., Ramadoss B. (2016). Predictive models for equipment fault detection in the semiconductor manufacturing process. IACSIT International Journal of Engineering and Technology 8(4), 273-285

## What was done, in order

1. **Split.** One random split (seed 0): 1,253 training items and 314 test items (474 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of balanced accuracy: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.7020, test **0.6389**.
- CFA's choice (chosen on training): **WSCP of ABCE** (logistic regression, nearest neighbours, SVM (RBF kernel), neural network (MLP)): training 0.7102, test **0.6389**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0939, +0.0942]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6694 (XGBoost), best combination 0.7156 (WRCP of BD).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 1, behind in 5; mean difference **+0.0012** (sd 0.0447); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.05, p = 0.963: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+knn+svm+mlp, test 0.6389; difference [-0.0939, +0.0942]: no gain shown.

On the test part, 82 of 156 combinations score better than the best single model, and 44 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 8 of 26 | 18 of 26 |
| Diversity strength | 10 of 26 | 19 of 26 |
| Performance | 8 of 26 | 19 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6389 (svm (ASC)) | mean 0.6740, range 0.5540 to 0.7326 |
| CFA's choice, test | 0.6389 (WSCP of lr+knn+svm+mlp) | mean 0.6753, range 0.5745 to 0.7630 |
| CFA minus best single | +0.0000, 95% CI [-0.0939, +0.0942] | mean +0.0012, sd 0.0447, range -0.0815 to +0.0730 |
| Verdict | no gain shown | CFA ahead in 5, tied in 1, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.05, p = 0.963: no gain shown |

Between splits the best single model's test balanced accuracy moved over 0.1785 and the difference over 0.1545 (one split's 95% interval is 0.1648 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.6389 | yes | WSCP of lr+knn+svm+mlp | 0.6389 | +0.0000 [-0.0939, +0.0942] | no gain shown | 5 of 10 | 53% |
| 1 | svm (ASC): 0.7189 | yes | WSCP of lr+svm+xgb | 0.7206 | +0.0017 [-0.0635, +0.0758] | no gain shown | 4 of 10 | 28% |
| 2 | xgb (ASC): 0.7036 | yes | WRCP of svm+xgb | 0.7630 | +0.0595 [-0.0117, +0.1362] | no gain shown | 1 of 10 | 100% |
| 3 | svm (ASC): 0.7105 | yes | ARC of svm+xgb | 0.7496 | +0.0390 [-0.0331, +0.1257] | no gain shown | 3 of 10 | 39% |
| 4 | xgb (ASC): 0.5540 | yes | ARC of knn+xgb | 0.6270 | +0.0730 [-0.0136, +0.1768] | no gain shown | 3 of 10 | 100% |
| 5 | svm (ASC): 0.6576 | yes | WRCP of knn+svm+xgb | 0.6289 | -0.0287 [-0.1253, +0.0564] | no gain shown | 3 of 10 | 11% |
| 6 | xgb (ASC): 0.7000 | yes | ARC of lr+knn+svm+xgb+mlp | 0.6696 | -0.0304 [-0.1438, +0.0786] | no gain shown | 7 of 10 | 13% |
| 7 | svm (ASC): 0.6661 | yes | WRCDS of lr+svm+xgb | 0.6389 | -0.0272 [-0.1103, +0.0588] | no gain shown | 3 of 10 | 15% |
| 8 | xgb (ASC): 0.6763 | yes | ARC of lr+svm+xgb+mlp | 0.6949 | +0.0186 [-0.0398, +0.0892] | no gain shown | 5 of 10 | 71% |
| 9 | xgb (ASC): 0.7326 | yes | ARC of knn+xgb | 0.7222 | -0.0103 [-0.0471, +0.0528] | no gain shown | 4 of 10 | 3% |
| 10 | svm (ASC): 0.6560 | yes | ASC of svm+xgb | 0.5745 | -0.0815 [-0.1802, +0.0063] | no gain shown | 1 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Munirathinam & Ramadoss 2016: several classifiers after feature selection; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6389 |
| Ours: CFA's choice, chosen on training (test part) | 0.6389 |
| Ours over 11 splits: best single, mean | 0.6740 |
| Ours over 11 splits: CFA's choice, mean | 0.6753 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.7020 | 0.6389 | [0.5342, 0.7498] | - |
| cfa | WSCP of lr, knn, svm, mlp | 0.7102 | 0.6389 | [0.5309, 0.7459] | [-0.0939, +0.0942] no gain shown |
| type:ASC | ASC of lr, knn, svm, mlp | 0.7071 | 0.6151 | [0.5083, 0.7250] | [-0.1070, +0.0629] no gain shown |
| type:ARC | ARC of svm, xgb | 0.7044 | 0.6713 | [0.5590, 0.7723] | [-0.0393, +0.1002] no gain shown |
| type:WSCDS | WSCDS of knn, svm | 0.7083 | 0.6355 | [0.5204, 0.7511] | [-0.0866, +0.0772] no gain shown |
| type:WRCDS | WRCDS of lr, svm, xgb | 0.7019 | 0.6679 | [0.5588, 0.7710] | [-0.0410, +0.0979] no gain shown |
| type:WSCP | WSCP of lr, knn, svm, mlp | 0.7102 | 0.6389 | [0.5309, 0.7459] | [-0.0939, +0.0942] no gain shown |
| type:WRCP | WRCP of knn, svm | 0.7048 | 0.6745 | [0.5704, 0.7756] | [-0.0205, +0.1104] no gain shown |
| k2 | WSCDS of knn, svm | 0.7083 | 0.6355 | [0.5204, 0.7511] | [-0.0866, +0.0772] no gain shown |
| k3 | WSCDS of knn, svm, mlp | 0.7046 | 0.6660 | [0.5632, 0.7636] | [-0.0282, +0.0995] no gain shown |
| k4 | WSCP of lr, knn, svm, mlp | 0.7102 | 0.6389 | [0.5309, 0.7459] | [-0.0939, +0.0942] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7050 | 0.6848 | [0.5808, 0.7817] | [-0.0105, +0.1197] no gain shown |

## Every model

Training = out-of-fold balanced accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6701 | 0.6701 | 0.6370 | 0.6370 | yes | A | 4.9 |
| nearest neighbours | neighbours | 0.6429 | 0.6429 | 0.6150 | 0.6150 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7020 | 0.7020 | 0.6389 | 0.6389 | yes | C | 0.5 |
| XGBoost | boosted trees | 0.6855 | 0.6855 | 0.6694 | 0.6694 | yes | D | 10.3 |
| neural network (MLP) | neural network | 0.6074 | 0.6074 | 0.6093 | 0.6093 | yes | E | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | svm (ASC): 0.6665 | ARC of lr+knn+svm+xgb: 0.7091 | [-0.0015, +0.0923] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.4110 | WSCDS | -0.0323 |
| AC | lr, svm | 0.3716 | ASC | -0.0119 |
| BC | knn, svm | 0.2788 | WSCDS | -0.0033 |
| CE | svm, mlp | 0.2370 | ARC | -0.0271 |
| DE | xgb, mlp | 0.1945 | ARC | -0.0123 |
| AD | lr, xgb | 0.1933 | ASC | -0.0119 |
| BD | knn, xgb | 0.1865 | ARC | +0.0359 |
| AE | lr, mlp | 0.1776 | ARC | +0.0015 |
| AB | lr, knn | 0.1530 | WRCDS | +0.0289 |
| BE | knn, mlp | 0.0626 | WSCDS | -0.0050 |

## Notes

- The 116 signals that never change are left out; missing values get the training median.
- 1,567 rows and 104 failures: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

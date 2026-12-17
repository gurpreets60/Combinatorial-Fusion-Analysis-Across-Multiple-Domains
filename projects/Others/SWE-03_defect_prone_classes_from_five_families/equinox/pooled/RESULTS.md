# SWE-03: Defect-prone classes, Equinox, all inputs pooled (five models)

Run 2026-12-14 18:35 (0.51 min). 324 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 259 training items and 65 test items (76 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8604, test **0.7436**.
- CFA's choice (chosen on training): **WSCDS of CD** (XGBoost, neural network (MLP)): training 0.8666, test **0.7821**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0019, +0.0797]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8077 (neural network (MLP)), best combination 0.8116 (WSCP of BD).
- Over all 11 splits: CFA's choice ahead in **9**, tied in 0, behind in 2; mean difference **+0.0173** (sd 0.0158); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.87, p = 0.091: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.7821; difference [+0.0019, +0.0797]: beat the best single model.

On the test part, 60 of 66 combinations score better than the best single model, and 9 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 10 of 11 | 10 of 11 |
| Diversity strength | 10 of 11 | 10 of 11 |
| Performance | 10 of 11 | 10 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7436 (xgb (ASC)) | mean 0.8242, range 0.7436 to 0.8846 |
| CFA's choice, test | 0.7821 (WSCDS of xgb+mlp) | mean 0.8415, range 0.7821 to 0.9014 |
| CFA minus best single | +0.0385, 95% CI [+0.0019, +0.0797] | mean +0.0173, sd 0.0158, range -0.0099 to +0.0385 |
| Verdict | beat the best single model | CFA ahead in 9, tied in 0, behind in 2 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.87, p = 0.091: no gain shown |

Between splits the best single model's test AUC moved over 0.1410 and the difference over 0.0483 (one split's 95% interval is 0.0777 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7436 | yes | WSCDS of xgb+mlp | 0.7821 | +0.0385 [+0.0019, +0.0797] | beat the best single model | 3 of 10 | 91% |
| 1 | mlp (ASC): 0.7830 | no | WSCP of lr+knn+xgb | 0.8116 | +0.0286 [-0.0110, +0.0750] | no gain shown | 2 of 10 | 75% |
| 2 | xgb (ASC): 0.8481 | yes | ASC of knn+xgb | 0.8383 | -0.0099 [-0.0460, +0.0240] | no gain shown | 3 of 10 | 15% |
| 3 | xgb (ASC): 0.8590 | yes | WSCDS of knn+xgb | 0.8688 | +0.0099 [-0.0103, +0.0325] | no gain shown | 5 of 10 | 85% |
| 4 | xgb (ASC): 0.8097 | yes | WSCDS of svm+xgb | 0.8343 | +0.0247 [-0.0143, +0.0763] | no gain shown | 2 of 10 | 100% |
| 5 | xgb (ASC): 0.8067 | yes | WSCDS of knn+xgb+mlp | 0.8225 | +0.0158 [-0.0346, +0.0661] | no gain shown | 6 of 10 | 63% |
| 6 | xgb (ASC): 0.8402 | yes | WSCP of xgb+mlp | 0.8708 | +0.0306 [-0.0054, +0.0772] | no gain shown | 3 of 10 | 77% |
| 7 | knn (ASC): 0.8669 | yes | WRCDS of knn+xgb+mlp | 0.9014 | +0.0345 [+0.0102, +0.0635] | beat the best single model | 6 of 10 | 96% |
| 8 | xgb (ASC): 0.7811 | yes | WSCDS of svm+xgb | 0.7988 | +0.0178 [-0.0381, +0.0681] | no gain shown | 3 of 10 | 100% |
| 9 | knn (ASC): 0.8846 | yes | ASC of knn+xgb+mlp | 0.8856 | +0.0010 [-0.0448, +0.0507] | no gain shown | 4 of 10 | 58% |
| 10 | xgb (ASC): 0.8432 | yes | WSCP of knn+xgb | 0.8422 | -0.0010 [-0.0250, +0.0237] | no gain shown | 2 of 10 | 0% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8604 | 0.7436 | [0.6130, 0.8580] | - |
| cfa | WSCDS of xgb, mlp | 0.8666 | 0.7821 | [0.6628, 0.8900] | [+0.0019, +0.0797] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.8645 | 0.7968 | [0.6776, 0.8996] | [+0.0067, +0.1048] beat the best single model |
| type:ARC | ARC of xgb, mlp | 0.8631 | 0.7939 | [0.6701, 0.8991] | [+0.0062, +0.0984] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.8666 | 0.7821 | [0.6628, 0.8900] | [+0.0019, +0.0797] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.8588 | 0.8037 | [0.6795, 0.9100] | [+0.0105, +0.1194] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.8646 | 0.7959 | [0.6770, 0.8985] | [+0.0062, +0.1038] beat the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.8628 | 0.7939 | [0.6701, 0.8991] | [+0.0062, +0.0984] beat the best single model |
| k2 | WSCDS of xgb, mlp | 0.8666 | 0.7821 | [0.6628, 0.8900] | [+0.0019, +0.0797] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 0.8642 | 0.7663 | [0.6385, 0.8743] | [-0.0168, +0.0630] no gain shown |
| k4 | WSCDS of knn, svm, xgb, mlp | 0.8600 | 0.7840 | [0.6631, 0.8862] | [-0.0034, +0.0928] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8075 | 0.8075 | 0.7298 | 0.7303 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8342 | 0.8342 | 0.7278 | 0.7273 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.8187 | 0.8187 | 0.7998 | 0.7998 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8604 | 0.8604 | 0.7436 | 0.7431 | yes | C | 1.2 |
| neural network (MLP) | neural network | 0.8383 | 0.8383 | 0.8077 | 0.8077 | yes | D | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | knn, svm, xgb, mlp | mlp (ASC): 0.7855 | WSCDS of xgb+mlp: 0.7367 | [-0.1221, +0.0114] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | knn, xgb | 0.1417 | WSCDS | -0.0039 |
| BC | svm, xgb | 0.1136 | WSCDS | -0.0207 |
| CD | xgb, mlp | 0.0982 | WSCDS | -0.0256 |
| AD | knn, mlp | 0.0643 | ASC | -0.0345 |
| AB | knn, svm | 0.0503 | WSCDS | -0.0335 |
| BD | svm, mlp | 0.0385 | WSCP | +0.0039 |

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

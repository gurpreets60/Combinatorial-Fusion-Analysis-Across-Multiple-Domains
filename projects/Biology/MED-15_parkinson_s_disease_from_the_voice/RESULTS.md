# MED-15: Parkinson's disease from the voice

Run 2026-12-13 08:27 (0.36 min). 195 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Little M.A., McSharry P.E., Roberts S.J., Costello D.A.E., Moroz I.M. (2007). Exploiting nonlinear recurrence and fractal scaling properties for voice disorder detection. BioMedical Engineering OnLine 6, 23 (the RPDE and DFA measures used here)

## What was done, in order

1. **Split.** One random split (seed 0): 158 training items and 37 test items (22 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7342; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8608, test **0.8378**.
- CFA's choice (chosen on training): **WSCDS of BCD** (nearest neighbours, SVM (RBF kernel), XGBoost): training 0.8797, test **0.7838**.
- No skill on the test part (the training class shares): 0.8378.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1351, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8378 (XGBoost), best combination 0.8378 (ASC of CE).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 3, behind in 3; mean difference **+0.0046** (sd 0.0391); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.21, p = 0.842: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+svm+xgb, test 0.7838; difference [-0.1351, +0.0000]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8378 (xgb (ASC)) | mean 0.7670, range 0.5135 to 0.8378 |
| CFA's choice, test | 0.7838 (WSCDS of knn+svm+xgb) | mean 0.7716, range 0.5405 to 0.8605 |
| CFA minus best single | -0.0541, 95% CI [-0.1351, +0.0000] | mean +0.0046, sd 0.0391, range -0.0541 to +0.0811 |
| Verdict | no gain shown | CFA ahead in 5, tied in 3, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.21, p = 0.842: no gain shown |

Between splits the best single model's test accuracy moved over 0.3243 and the difference over 0.1351 (one split's 95% interval is 0.0731 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8378 | yes | WSCDS of knn+svm+xgb | 0.7838 | -0.0541 [-0.1351, +0.0000] | no gain shown | 4 of 10 | 0% |
| 1 | lr (ASC): 0.5135 | yes | WRCDS of lr+xgb | 0.5405 | +0.0270 [+0.0000, +0.0811] | no gain shown | 6 of 10 | 96% |
| 2 | svm (ASC): 0.7442 | yes | ASC of lr+knn | 0.7209 | -0.0233 [-0.0698, +0.0000] | no gain shown | 3 of 6 | 14% |
| 3 | xgb (ASC): 0.8372 | yes | WSCDS of lr+svm | 0.8372 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |
| 4 | lr (ASC): 0.7209 | no | ARC of svm+mlp | 0.7442 | +0.0233 [+0.0000, +0.0698] | no gain shown | 3 of 10 | 74% |
| 5 | svm (ASC): 0.8372 | yes | ASC of lr+svm+xgb | 0.8605 | +0.0233 [+0.0000, +0.0698] | no gain shown | 3 of 6 | 74% |
| 6 | lr (ASC): 0.7297 | no | ARC of svm+xgb | 0.8108 | +0.0811 [+0.0000, +0.1622] | no gain shown | 2 of 10 | 46% |
| 7 | mlp (ASC): 0.8108 | yes | ARC of lr+knn | 0.8378 | +0.0270 [+0.0000, +0.0811] | no gain shown | 6 of 10 | 71% |
| 8 | xgb (ASC): 0.8378 | yes | ASC of xgb+mlp | 0.7838 | -0.0541 [-0.1351, +0.0000] | no gain shown | 7 of 10 | 0% |
| 9 | svm (ASC): 0.8378 | yes | ARC of knn+svm | 0.8378 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 6 | 0% |
| 10 | mlp (ASC): 0.7297 | yes | WSCDS of svm+mlp | 0.7297 | +0.0000 [+0.0000, +0.0000] | no gain shown | 7 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Little et al. 2007 introduce two of the voice measures on a different voice-disorder data set; the Parkinson's classification on this file (Little et al. 2009, IEEE TBME) could not be checked here | not checked |
| Ours: best single, chosen on training (test part) | 0.8378 |
| Ours: CFA's choice, chosen on training (test part) | 0.7838 |
| Ours over 11 splits: best single, mean | 0.7670 |
| Ours over 11 splits: CFA's choice, mean | 0.7716 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8608 | 0.8378 | [0.7297, 0.9459] | - |
| cfa | WSCDS of knn, svm, xgb | 0.8797 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |
| type:ASC | ASC of lr, knn, xgb | 0.8734 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |
| type:ARC | ARC of lr, knn | 0.8671 | 0.8108 | [0.6757, 0.9189] | [-0.0811, +0.0000] no gain shown |
| type:WSCDS | WSCDS of knn, svm, xgb | 0.8797 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, knn | 0.8671 | 0.8108 | [0.6757, 0.9189] | [-0.0811, +0.0000] no gain shown |
| type:WSCP | WSCP of lr, knn | 0.8671 | 0.8108 | [0.6757, 0.9189] | [-0.0811, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, knn | 0.8671 | 0.8108 | [0.6757, 0.9189] | [-0.0811, +0.0000] no gain shown |
| k2 | ASC of lr, knn | 0.8671 | 0.8108 | [0.6757, 0.9189] | [-0.0811, +0.0000] no gain shown |
| k3 | WSCDS of knn, svm, xgb | 0.8797 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |
| k4 | ARC of lr, knn, svm, xgb | 0.8671 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.8481 | 0.7838 | [0.6486, 0.9189] | [-0.1351, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8481 | 0.8481 | 0.7568 | 0.7568 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.8544 | 0.8544 | 0.8108 | 0.8108 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8481 | 0.8481 | 0.8108 | 0.8108 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.8608 | 0.8608 | 0.8378 | 0.8378 | yes | D | 0.7 |
| neural network (MLP) | neural network | 0.8228 | 0.8228 | 0.7568 | 0.7297 | yes | E | 2.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | mlp (ASC): 0.4892 | ARC of xgb+mlp: 0.5618 | [-0.0418, +0.2017] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2641 | ASC | +0.0270 |
| CD | svm, xgb | 0.2549 | ASC | -0.0270 |
| AC | lr, svm | 0.2194 | ASC | -0.0270 |
| BC | knn, svm | 0.1756 | ASC | +0.0000 |
| BE | knn, mlp | 0.1707 | ASC | +0.0000 |
| BD | knn, xgb | 0.1342 | ASC | -0.0541 |
| AB | lr, knn | 0.1157 | ASC | +0.0000 |
| DE | xgb, mlp | 0.0869 | ASC | +0.0000 |
| AD | lr, xgb | 0.0801 | ARC | -0.0541 |
| AE | lr, mlp | 0.0609 | ASC | -0.0811 |

## Notes

- The recordings of one person are kept on one side of every split (31 people; the names give 32 ids, one person has two ids in the file). Splitting recordings at random lets a model recognise the person rather than the disease, which is how many reports reach accuracies near 100%.
- 195 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

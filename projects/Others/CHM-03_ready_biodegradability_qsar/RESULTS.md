# CHM-03: Ready biodegradability (QSAR)

Run 2026-12-13 07:17 (1.55 min). 1,055 rows. Measure: balanced accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Mansouri K., Ringsted T., Ballabio D., Todeschini R., Consonni V. (2013). Quantitative structure-activity relationship models for ready biodegradability of chemicals. Journal of Chemical Information and Modeling 53(4), 867-878

## What was done, in order

1. **Split.** One random split (seed 0): 844 training items and 211 test items (41 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of balanced accuracy: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8772, test **0.8266**.
- CFA's choice (chosen on training): **WSCDS of ABCD** (logistic regression, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.8816, test **0.8477**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0146, +0.0583]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8584 (neural network (MLP)), best combination 0.8549 (WSCDS of BD).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 0, behind in 6; mean difference **-0.0014** (sd 0.0181); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.13, p = 0.900: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+knn+xgb, test 0.8443; difference [-0.0212, +0.0562]: no gain shown.

On the test part, 66 of 66 combinations score better than the best single model, and 24 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 11 of 11 |
| Diversity strength | 11 of 11 | 11 of 11 |
| Performance | 11 of 11 | 11 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8266 (svm (ASC)) | mean 0.8740, range 0.8266 to 0.9147 |
| CFA's choice, test | 0.8477 (WSCDS of lr+svm+xgb+mlp) | mean 0.8726, range 0.8366 to 0.9076 |
| CFA minus best single | +0.0211, 95% CI [-0.0146, +0.0583] | mean -0.0014, sd 0.0181, range -0.0357 to +0.0214 |
| Verdict | no gain shown | CFA ahead in 5, tied in 0, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 9, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.13, p = 0.900: no gain shown |

Between splits the best single model's test balanced accuracy moved over 0.0881 and the difference over 0.0571 (one split's 95% interval is 0.0605 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.8266 | yes | WSCDS of lr+svm+xgb+mlp | 0.8477 | +0.0211 [-0.0146, +0.0583] | no gain shown | 3 of 10 | 100% |
| 1 | svm (ASC): 0.8793 | yes | ARC of svm+xgb+mlp | 0.8935 | +0.0142 [-0.0163, +0.0444] | no gain shown | 2 of 10 | 88% |
| 2 | svm (ASC): 0.8758 | yes | WSCDS of knn+svm+xgb+mlp | 0.8401 | -0.0357 [-0.0744, -0.0049] | worse than the best single model | 4 of 10 | 2% |
| 3 | svm (ASC): 0.8655 | yes | ARC of lr+svm+xgb | 0.8722 | +0.0067 [-0.0317, +0.0395] | no gain shown | 6 of 10 | 42% |
| 4 | mlp (ASC): 0.8868 | yes | ARC of svm+xgb | 0.8688 | -0.0181 [-0.0466, +0.0161] | no gain shown | 6 of 10 | 14% |
| 5 | mlp (ASC): 0.8479 | yes | ASC of lr+svm+mlp | 0.8447 | -0.0033 [-0.0319, +0.0242] | no gain shown | 3 of 10 | 52% |
| 6 | svm (ASC): 0.8546 | yes | ARC of lr+svm+xgb | 0.8366 | -0.0180 [-0.0434, +0.0069] | no gain shown | 6 of 10 | 58% |
| 7 | svm (ASC): 0.8905 | yes | ARC of svm+xgb | 0.9009 | +0.0104 [-0.0214, +0.0450] | no gain shown | 2 of 10 | 100% |
| 8 | mlp (ASC): 0.8825 | yes | ASC of svm+mlp | 0.9040 | +0.0214 [+0.0069, +0.0390] | beat the best single model | 3 of 10 | 65% |
| 9 | svm (ASC): 0.8896 | yes | WSCDS of svm+xgb+mlp | 0.8827 | -0.0068 [-0.0429, +0.0252] | no gain shown | 3 of 10 | 35% |
| 10 | svm (ASC): 0.9147 | yes | ARC of lr+svm+xgb+mlp | 0.9076 | -0.0070 [-0.0354, +0.0204] | no gain shown | 4 of 10 | 7% |

## Beside the paper's numbers

| | Value |
|---|---|
| Mansouri et al. 2013: kNN, PLS-DA, SVM and consensus models on their own 837/218 split; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.8266 |
| Ours: CFA's choice, chosen on training (test part) | 0.8477 |
| Ours over 11 splits: best single, mean | 0.8740 |
| Ours over 11 splits: CFA's choice, mean | 0.8726 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8772 | 0.8266 | [0.7700, 0.8780] | - |
| cfa | WSCDS of lr, svm, xgb, mlp | 0.8816 | 0.8477 | [0.7911, 0.8943] | [-0.0146, +0.0583] no gain shown |
| type:ASC | ASC of lr, svm, xgb | 0.8790 | 0.8477 | [0.7911, 0.8943] | [-0.0146, +0.0583] no gain shown |
| type:ARC | ARC of lr, svm, mlp | 0.8798 | 0.8408 | [0.7857, 0.8898] | [-0.0200, +0.0503] no gain shown |
| type:WSCDS | WSCDS of lr, svm, xgb, mlp | 0.8816 | 0.8477 | [0.7911, 0.8943] | [-0.0146, +0.0583] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.8790 | 0.8513 | [0.7939, 0.8972] | [-0.0128, +0.0619] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb | 0.8790 | 0.8477 | [0.7911, 0.8943] | [-0.0146, +0.0583] no gain shown |
| type:WRCP | WRCP of lr, svm, mlp | 0.8789 | 0.8408 | [0.7857, 0.8898] | [-0.0200, +0.0503] no gain shown |
| k2 | WRCDS of lr, xgb | 0.8790 | 0.8513 | [0.7939, 0.8972] | [-0.0128, +0.0619] no gain shown |
| k3 | ARC of lr, svm, mlp | 0.8798 | 0.8408 | [0.7857, 0.8898] | [-0.0200, +0.0503] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.8816 | 0.8477 | [0.7911, 0.8943] | [-0.0146, +0.0583] no gain shown |

## Every model

Training = out-of-fold balanced accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8672 | 0.8672 | 0.8301 | 0.8337 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8539 | 0.8539 | 0.8334 | 0.8334 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.8772 | 0.8772 | 0.8266 | 0.8266 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.8648 | 0.8648 | 0.8125 | 0.8055 | yes | C | 1.1 |
| neural network (MLP) | neural network | 0.8709 | 0.8709 | 0.8548 | 0.8584 | yes | D | 2.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, svm, xgb, mlp | xgb (ASC): 0.9280 | WRCP of lr+xgb: 0.9240 | [-0.0176, +0.0084] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.2296 | ARC | +0.0140 |
| BD | svm, mlp | 0.1961 | ARC | -0.0140 |
| AB | lr, svm | 0.1677 | WSCDS | +0.0002 |
| AC | lr, xgb | 0.0871 | WRCDS | +0.0212 |
| CD | xgb, mlp | 0.0476 | WSCDS | -0.0107 |
| AD | lr, mlp | 0.0414 | ASC | -0.0037 |

## Notes

- The paper's split of the 1,055 chemicals is not in the file, so a random split is used.
- 3 rows repeat the descriptors of another; copies stay on one side.
- 1,055 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

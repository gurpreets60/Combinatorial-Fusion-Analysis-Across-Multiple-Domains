# FIN-03: Credit-card approval (Australian)

Run 2026-12-13 05:11 (0.36 min). 690 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wu Y., Xu J., Ye W., Schweikert C., Hsu D.F. (2025). A model fusion approach for enhancing credit approval decision making. 2025 Artificial Intelligence for Business (AIxB), 35-40 (the lab's CFA paper on this data set; five models)

## What was done, in order

1. **Split.** One random split (seed 0): 552 training items and 138 test items (15 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5543; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8696, test **0.8623**.
- CFA's choice (chosen on training): **ARC of BC** (SVM (RBF kernel), XGBoost): training 0.8804, test **0.8913**.
- No skill on the test part (the training class shares): 0.5580.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0072, +0.0652]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9130 (XGBoost), best combination 0.9058 (ARC of AC).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 2, behind in 1; mean difference **+0.0125** (sd 0.0156); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.38, p = 0.199: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+xgb, test 0.8841; difference [-0.0290, +0.0652]: no gain shown.

On the test part, 18 of 24 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 4 | 3 of 4 |
| Diversity strength | 3 of 4 | 3 of 4 |
| Performance | 3 of 4 | 3 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8623 (svm (ASC)) | mean 0.8689, range 0.8478 to 0.8841 |
| CFA's choice, test | 0.8913 (ARC of svm+xgb) | mean 0.8814, range 0.8478 to 0.9058 |
| CFA minus best single | +0.0290, 95% CI [-0.0072, +0.0652] | mean +0.0125, sd 0.0156, range -0.0217 to +0.0290 |
| Verdict | no gain shown | CFA ahead in 8, tied in 2, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.38, p = 0.199: no gain shown |

Between splits the best single model's test accuracy moved over 0.0362 and the difference over 0.0507 (one split's 95% interval is 0.0732 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.8623 | yes | ARC of svm+xgb | 0.8913 | +0.0290 [-0.0072, +0.0652] | no gain shown | 2 of 10 | 75% |
| 1 | lr (ASC): 0.8768 | no | ASC of knn+xgb | 0.8841 | +0.0072 [-0.0364, +0.0580] | no gain shown | 2 of 10 | 33% |
| 2 | xgb (ASC): 0.8768 | yes | WSCDS of knn+xgb | 0.8551 | -0.0217 [-0.0580, +0.0072] | no gain shown | 2 of 10 | 21% |
| 3 | lr (ASC): 0.8696 | no | WSCDS of knn+xgb | 0.8696 | +0.0000 [-0.0580, +0.0582] | no gain shown | 3 of 10 | 46% |
| 4 | xgb (ASC): 0.8768 | yes | WSCDS of svm+xgb+mlp | 0.9058 | +0.0290 [-0.0145, +0.0725] | no gain shown | 2 of 10 | 88% |
| 5 | mlp (ASC): 0.8841 | no | ASC of svm+xgb | 0.9058 | +0.0217 [-0.0217, +0.0652] | no gain shown | 2 of 10 | 58% |
| 6 | svm (ASC): 0.8696 | yes | WRCDS of svm+xgb | 0.8913 | +0.0217 [-0.0072, +0.0580] | no gain shown | 2 of 10 | 100% |
| 7 | xgb (ASC): 0.8478 | yes | ASC of lr+xgb | 0.8551 | +0.0072 [+0.0000, +0.0217] | no gain shown | 6 of 10 | 77% |
| 8 | svm (ASC): 0.8696 | yes | ARC of lr+svm+xgb | 0.8913 | +0.0217 [-0.0217, +0.0652] | no gain shown | 6 of 10 | 43% |
| 9 | xgb (ASC): 0.8768 | yes | ARC of svm+xgb | 0.8986 | +0.0217 [-0.0072, +0.0580] | no gain shown | 2 of 10 | 79% |
| 10 | xgb (ASC): 0.8478 | yes | WSCP of svm+xgb | 0.8478 | +0.0000 [-0.0217, +0.0217] | no gain shown | 3 of 10 | 12% |

## Beside the paper's numbers

| | Value |
|---|---|
| Wu et al. 2025 (lab), CFA, accuracy (abstract) | 0.8913 |
| Lessmann et al. 2015, logistic regression, AUC (Statlog version of the same data, 10 x 2-fold CV) | 0.931 |
| Lessmann et al. 2015, random forest, AUC | 0.931 |
| Lessmann et al. 2015, simple average of all base models (AvgS), AUC | 0.931 |
| Reproduced here: our logistic regression, 10 x 2-fold cross-validation (Lessmann et al.'s set-up) | AUC 0.9265 (sd 0.0111), accuracy 0.8594 (sd 0.0130) |
| Ours: best single, chosen on training (test part) | 0.8623 |
| Ours: CFA's choice, chosen on training (test part) | 0.8913 |
| Ours over 11 splits: best single, mean | 0.8689 |
| Ours over 11 splits: CFA's choice, mean | 0.8814 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8696 | 0.8623 | [0.8116, 0.9132] | - |
| cfa | ARC of svm, xgb | 0.8804 | 0.8913 | [0.8406, 0.9420] | [-0.0072, +0.0652] no gain shown |
| type:ASC | ASC of svm, xgb | 0.8768 | 0.8913 | [0.8406, 0.9420] | [-0.0217, +0.0797] no gain shown |
| type:ARC | ARC of svm, xgb | 0.8804 | 0.8913 | [0.8406, 0.9420] | [-0.0072, +0.0652] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.8768 | 0.8913 | [0.8406, 0.9420] | [-0.0217, +0.0797] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.8804 | 0.8913 | [0.8406, 0.9420] | [-0.0072, +0.0652] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.8768 | 0.8913 | [0.8406, 0.9420] | [-0.0217, +0.0797] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.8804 | 0.8913 | [0.8406, 0.9420] | [-0.0072, +0.0652] no gain shown |
| k2 | ARC of svm, xgb | 0.8804 | 0.8913 | [0.8406, 0.9420] | [-0.0072, +0.0652] no gain shown |
| k3 | ASC of knn, svm, xgb | 0.8732 | 0.8986 | [0.8478, 0.9422] | [-0.0072, +0.0797] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8623 | 0.8623 | 0.8768 | 0.8768 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8514 | 0.8514 | 0.8333 | 0.8333 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.8696 | 0.8696 | 0.8623 | 0.8623 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8696 | 0.8696 | 0.9130 | 0.9130 | yes | C | 0.7 |
| neural network (MLP) | neural network | 0.8605 | 0.8605 | 0.8768 | 0.8768 | yes |  | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | knn, svm, xgb | xgb (ASC): 0.9421 | WSCP of svm+xgb: 0.9483 | [-0.0069, +0.0210] no gain shown |
| MCC | knn, svm, xgb | xgb (ASC): 0.8247 | ARC of svm+xgb: 0.7815 | [-0.1239, +0.0322] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1633 | ARC | -0.0217 |
| AC | knn, xgb | 0.1364 | ARC | -0.0072 |
| AB | knn, svm | 0.1355 | ASC | -0.0145 |

## Notes

- 0.8913 = 123 of 138, which is what a 20% test part of 690 gives: the lab paper's test part is likely the same size as ours (138 items), but a different random draw, and its paper is behind IEEE's paywall, so its models and split could not be checked.
- Missing values ('?') are filled by the training median (numbers) or kept as their own level (categories).
- Lessmann et al. use UCI's Statlog version (missing values replaced, categories relabelled); here the original credit screening file is used.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

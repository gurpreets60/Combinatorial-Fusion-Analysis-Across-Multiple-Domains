# AGR-05: Wheat-kernel variety (Seeds)

Run 2026-12-13 06:46 (0.58 min). 210 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Charytanowicz M., Niewczas J., Kulczycki P., Kowalski P.A., Lukasik S., Zak S. (2010). Complete gradient clustering algorithm for features analysis of X-ray images. Information Technologies in Biomedicine, Advances in Intelligent and Soft Computing 69, 15-24

## What was done, in order

1. **Split.** One random split (seed 0): 168 training items and 42 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3333; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.9405, test **0.9524**.
- CFA's choice (chosen on training): **WRCDS of BD** (SVM (RBF kernel), neural network (MLP)): training 0.9405, test **0.9524**.
- No skill on the test part (the training class shares): 0.3333.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9524 (logistic regression), best combination 0.9762 (ARC of AC).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 10, behind in 0; mean difference **+0.0022** (sd 0.0072); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.52, p = 0.617: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+knn, test 0.9524; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 13 of 66 combinations score better than the best single model, and 13 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 11 | 5 of 11 |
| Diversity strength | 1 of 11 | 0 of 11 |
| Performance | 3 of 11 | 1 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9524 (lr (ASC)) | mean 0.9221, range 0.8810 to 0.9762 |
| CFA's choice, test | 0.9524 (WRCDS of svm+mlp) | mean 0.9242, range 0.8810 to 0.9762 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0022, sd 0.0072, range +0.0000 to +0.0238 |
| Verdict | no gain shown | CFA ahead in 1, tied in 10, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.52, p = 0.617: no gain shown |

Between splits the best single model's test accuracy moved over 0.0952 and the difference over 0.0238 (one split's 95% interval is 0.0325 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.9524 | no | WRCDS of svm+mlp | 0.9524 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 10 | 20% |
| 1 | mlp (ASC): 0.8810 | yes | WRCDS of svm+mlp | 0.8810 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 99% |
| 2 | knn (ASC): 0.9524 | yes | WRCDS of knn+svm | 0.9524 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 3 | lr (ASC): 0.9286 | no | ASC of knn+xgb | 0.9286 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 4 | svm (ASC): 0.9048 | yes | ASC of knn+svm | 0.9048 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 39% |
| 5 | mlp (ASC): 0.9048 | yes | ARC of knn+mlp | 0.9048 | +0.0000 [-0.0714, +0.0714] | no gain shown | 3 of 10 | 5% |
| 6 | lr (ASC): 0.9286 | yes | ASC of xgb+mlp | 0.9286 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 4% |
| 7 | lr (ASC): 0.9286 | no | WSCDS of xgb+mlp | 0.9286 | +0.0000 [-0.0714, +0.0714] | no gain shown | 2 of 10 | 33% |
| 8 | svm (ASC): 0.9048 | yes | ASC of knn+svm | 0.9048 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 9 | xgb (ASC): 0.9762 | yes | ARC of knn+xgb | 0.9762 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 10 | 0% |
| 10 | lr (ASC): 0.8810 | yes | ASC of lr+xgb | 0.9048 | +0.0238 [+0.0000, +0.0714] | no gain shown | 3 of 10 | 55% |

## Beside the paper's numbers

| | Value |
|---|---|
| Charytanowicz et al. 2010 cluster the kernels without labels; no classification accuracy to compare | not comparable |
| Ours: best single, chosen on training (test part) | 0.9524 |
| Ours: CFA's choice, chosen on training (test part) | 0.9524 |
| Ours over 11 splits: best single, mean | 0.9221 |
| Ours over 11 splits: CFA's choice, mean | 0.9242 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9405 | 0.9524 | [0.8810, 1.0000] | - |
| cfa | WRCDS of svm, mlp | 0.9405 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of knn, mlp | 0.9345 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of svm, mlp | 0.9286 | 0.9762 | [0.9286, 1.0000] | [+0.0000, +0.0714] no gain shown |
| type:WSCDS | WSCDS of knn, mlp | 0.9345 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.9405 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, mlp | 0.9345 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.9226 | 0.9524 | [0.8810, 1.0000] | [-0.0714, +0.0714] no gain shown |
| k2 | WRCDS of svm, mlp | 0.9405 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | ASC of knn, svm, xgb | 0.9286 | 0.9762 | [0.9286, 1.0000] | [+0.0000, +0.0714] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9286 | 0.9524 | [0.8810, 1.0000] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9405 | 0.9405 | 0.9524 | 0.9524 | yes |  | 0.2 |
| nearest neighbours | neighbours | 0.9048 | 0.9048 | 0.9524 | 0.9524 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.9226 | 0.9226 | 0.9524 | 0.9524 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.9048 | 0.9048 | 0.9524 | 0.9524 | yes | C | 1.5 |
| neural network (MLP) | neural network | 0.9405 | 0.9405 | 0.9524 | 0.9524 | yes | D | 3.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | knn, svm, xgb, mlp | lr (ASC): 0.9521 | WRCDS of svm+mlp: 0.9521 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.2583 | WSCDS | +0.0000 |
| BD | svm, mlp | 0.2364 | WRCDS | +0.0000 |
| AC | knn, xgb | 0.1741 | ASC | +0.0000 |
| AD | knn, mlp | 0.1497 | ASC | +0.0000 |
| AB | knn, svm | 0.1056 | ASC | +0.0000 |
| CD | xgb, mlp | 0.0574 | ASC | +0.0000 |

## Notes

- 210 rows: the test part has 42 kernels, so one kernel is 2.4 points of accuracy. Small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

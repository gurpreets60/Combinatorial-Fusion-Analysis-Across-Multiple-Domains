# MS-27: Machine failure, then failure mode (AI4I 2020), step 2 of 2: failure mode (failures with one known mode)

Run 2026-12-13 08:33 (0.0 min). 306 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by failure and failure mode); the same items are test items in every step: 245 training items and 61 test items (7 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3469; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9755, test **0.9672**.
- CFA's choice (chosen on training): **ASC of ACD** (nearest neighbours, XGBoost, neural network (MLP)): training 0.9837, test **0.9672**.
- No skill on the test part (the training class shares): 0.3443.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0492, +0.0492]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9836 (XGBoost), best combination 0.9836 (ASC of AC).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 7, behind in 2; mean difference **-0.0015** (sd 0.0186); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.14, p = 0.894: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of knn+xgb+mlp, test 0.9672; difference [-0.0492, +0.0492]: no gain shown.

On the test part, 11 of 66 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 11 | 0 of 11 |
| Diversity strength | 2 of 11 | 2 of 11 |
| Performance | 3 of 11 | 1 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9672 (mlp (ASC)) | mean 0.9717, range 0.9508 to 0.9836 |
| CFA's choice, test | 0.9672 (ASC of knn+xgb+mlp) | mean 0.9702, range 0.9344 to 1.0000 |
| CFA minus best single | +0.0000, 95% CI [-0.0492, +0.0492] | mean -0.0015, sd 0.0186, range -0.0328 to +0.0328 |
| Verdict | no gain shown | CFA ahead in 2, tied in 7, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.14, p = 0.894: no gain shown |

Between splits the best single model's test accuracy moved over 0.0328 and the difference over 0.0656 (one split's 95% interval is 0.0581 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.9672 | yes | ASC of knn+xgb+mlp | 0.9672 | +0.0000 [-0.0492, +0.0492] | no gain shown | 3 of 10 | 17% |
| 1 | mlp (ASC): 0.9672 | yes | ASC of lr+xgb+mlp | 1.0000 | +0.0328 [+0.0000, +0.0820] | no gain shown | 5 of 10 | 24% |
| 2 | mlp (ASC): 0.9836 | yes | ARC of svm+xgb+mlp | 0.9836 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 23% |
| 3 | xgb (ASC): 0.9508 | yes | ASC of lr+xgb+mlp | 0.9508 | +0.0000 [+0.0000, +0.0000] | no gain shown | 4 of 10 | 0% |
| 4 | mlp (ASC): 0.9836 | yes | WSCDS of lr+xgb+mlp | 0.9836 | +0.0000 [-0.0492, +0.0492] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.9508 | no | ASC of knn+mlp | 0.9508 | +0.0000 [-0.0492, +0.0492] | no gain shown | 1 of 10 | 0% |
| 6 | lr (ASC): 0.9836 | yes | WSCDS of lr+xgb+mlp | 1.0000 | +0.0164 [+0.0000, +0.0492] | no gain shown | 5 of 10 | 13% |
| 7 | lr (ASC): 0.9836 | no | ASC of knn+xgb | 0.9508 | -0.0328 [-0.0984, +0.0328] | no gain shown | 1 of 10 | 0% |
| 8 | mlp (ASC): 0.9836 | yes | ASC of lr+svm+xgb+mlp | 0.9836 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 9 | mlp (ASC): 0.9672 | yes | WRCDS of lr+xgb+mlp | 0.9672 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 3% |
| 10 | mlp (ASC): 0.9672 | yes | ASC of xgb+mlp | 0.9344 | -0.0328 [-0.0820, +0.0000] | no gain shown | 4 of 10 | 0% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9755 | 0.9672 | [0.9180, 1.0000] | - |
| cfa | ASC of knn, xgb, mlp | 0.9837 | 0.9672 | [0.9180, 1.0000] | [-0.0492, +0.0492] no gain shown |
| type:ASC | ASC of knn, xgb, mlp | 0.9837 | 0.9672 | [0.9180, 1.0000] | [-0.0492, +0.0492] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.9755 | 0.9672 | [0.9180, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of svm, xgb, mlp | 0.9796 | 0.9672 | [0.9180, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, xgb, mlp | 0.9796 | 0.9508 | [0.8852, 1.0000] | [-0.0492, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, xgb, mlp | 0.9837 | 0.9672 | [0.9180, 1.0000] | [-0.0492, +0.0492] no gain shown |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9714 | 0.9344 | [0.8689, 0.9836] | [-0.0820, +0.0000] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9755 | 0.9836 | [0.9508, 1.0000] | [+0.0000, +0.0656] no gain shown |
| k3 | ASC of knn, xgb, mlp | 0.9837 | 0.9672 | [0.9180, 1.0000] | [-0.0492, +0.0492] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9755 | 0.9672 | [0.9180, 1.0000] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9592 | 0.9592 | 0.9508 | 0.9508 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8816 | 0.8816 | 0.8689 | 0.8689 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.9429 | 0.9429 | 0.9508 | 0.9508 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.9510 | 0.9510 | 0.9836 | 0.9836 | yes | C | 1.0 |
| neural network (MLP) | neural network | 0.9755 | 0.9755 | 0.9672 | 0.9672 | yes | D | 2.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | knn, svm, xgb, mlp | mlp (ASC): 0.9699 | ASC of knn+xgb+mlp: 0.9619 | [-0.0774, +0.0489] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | knn, mlp | 0.3385 | ASC | -0.0328 |
| AC | knn, xgb | 0.3141 | WSCP | +0.0000 |
| AB | knn, svm | 0.2508 | ASC | +0.0000 |
| BD | svm, mlp | 0.1916 | ASC | -0.0164 |
| BC | svm, xgb | 0.1864 | ASC | +0.0000 |
| CD | xgb, mlp | 0.0342 | WSCDS | +0.0000 |

## In the chain

Step 2 of 2. Scores passed on from earlier steps: 1_failure score (CFA).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | ASC of knn+xgb+mlp | 0.9672 |
| best single passed on, best single here | neural network (MLP) (ASC) | 0.9672 |

Difference (+ = the CFA chain better), 95% interval [-0.0492, +0.0492]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 5, behind in 3, mean difference +0.0015; corrected resampled t-test p = 0.923: **no gain shown**.

## Notes

- Step 2 of a 2-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_failure score (CFA). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Left out of step 2: 24 failures with two or three modes, 9 failures with no recorded mode, and the random failures (19 records, 18 of them not flagged as machine failures; random by design, so not predictable).
- Step 2 learns and is judged on true failures; the end-to-end table joins it with step 1's labels.
- The five mode columns are left out of the inputs: they are the answers.
- Machine failures: 339 of 10,000 (3.4%): small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# MED-27: Obesity level (all inputs)

Run 2026-12-13 06:19 (2.07 min). 2,111 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: De-La-Hoz-Correa E., Mendoza-Palechor F.E., De-La-Hoz-Manotas A., Morales-Ortega R.C., Sánchez Hernández B.A. (2019). Obesity level estimation software based on decision trees. Journal of Computer Science 15(1), 67-77 (the data: Palechor F.M., de la Hoz Manotas A. (2019), Data in Brief 25, 104344)

## What was done, in order

1. **Split.** One random split (seed 0): 1,688 training items and 423 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1665; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9585, test **0.9929**.
- CFA's choice (chosen on training): **WSCP of AB** (logistic regression, XGBoost): training 0.9603, test **0.9905**.
- No skill on the test part (the training class shares): 0.1655.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0095, +0.0047]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9929 (XGBoost), best combination 0.9905 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 4, behind in 3; mean difference **+0.0004** (sd 0.0053); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.14, p = 0.892: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of xgb+mlp, test 0.9858; difference [-0.0189, +0.0024]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9929 (xgb (ASC)) | mean 0.9734, range 0.9574 to 0.9929 |
| CFA's choice, test | 0.9905 (WSCP of lr+xgb) | mean 0.9738, range 0.9598 to 0.9905 |
| CFA minus best single | -0.0024, 95% CI [-0.0095, +0.0047] | mean +0.0004, sd 0.0053, range -0.0071 to +0.0118 |
| Verdict | no gain shown | CFA ahead in 4, tied in 4, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.14, p = 0.892: no gain shown |

Between splits the best single model's test accuracy moved over 0.0355 and the difference over 0.0189 (one split's 95% interval is 0.0200 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9929 | yes | WSCP of lr+xgb | 0.9905 | -0.0024 [-0.0095, +0.0047] | no gain shown | 1 of 10 | 0% |
| 1 | xgb (ASC): 0.9740 | yes | WSCP of lr+xgb | 0.9764 | +0.0024 [-0.0072, +0.0142] | no gain shown | 1 of 10 | 17% |
| 2 | xgb (ASC): 0.9574 | yes | ASC of xgb+mlp | 0.9693 | +0.0118 [-0.0024, +0.0284] | no gain shown | 9 of 10 | 31% |
| 3 | xgb (ASC): 0.9858 | yes | WSCP of knn+xgb | 0.9905 | +0.0047 [+0.0000, +0.0118] | no gain shown | 1 of 10 | 50% |
| 4 | xgb (ASC): 0.9740 | yes | WSCP of knn+xgb+mlp | 0.9740 | +0.0000 [-0.0118, +0.0142] | no gain shown | 9 of 10 | 3% |
| 5 | xgb (ASC): 0.9764 | yes | ASC of knn+xgb | 0.9787 | +0.0024 [+0.0000, +0.0095] | no gain shown | 1 of 10 | 50% |
| 6 | xgb (ASC): 0.9622 | yes | WSCDS of xgb+mlp | 0.9622 | +0.0000 [-0.0165, +0.0142] | no gain shown | 9 of 10 | 6% |
| 7 | xgb (ASC): 0.9669 | yes | WSCP of lr+xgb | 0.9598 | -0.0071 [-0.0165, +0.0024] | no gain shown | 1 of 10 | 0% |
| 8 | xgb (ASC): 0.9764 | yes | WSCP of lr+xgb | 0.9693 | -0.0071 [-0.0165, +0.0024] | no gain shown | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.9716 | yes | WSCP of lr+xgb | 0.9716 | +0.0000 [-0.0118, +0.0118] | no gain shown | 1 of 10 | 0% |
| 10 | xgb (ASC): 0.9693 | yes | WSCP of knn+xgb | 0.9693 | +0.0000 [-0.0071, +0.0071] | no gain shown | 9 of 10 | 1% |

## Beside the paper's numbers

| | Value |
|---|---|
| De-La-Hoz-Correa et al. 2019 (abstract): decision tree (J48), all inputs, precision | 0.974 |
| Reproduced here: our decision tree, 10-fold cross-validation: accuracy | accuracy 0.9290 (sd 0.0190) |
| Ours: best single, chosen on training (test part) | 0.9929 |
| Ours: CFA's choice, chosen on training (test part) | 0.9905 |
| Ours over 11 splits: best single, mean | 0.9734 |
| Ours over 11 splits: CFA's choice, mean | 0.9738 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9585 | 0.9929 | [0.9835, 1.0000] | - |
| cfa | WSCP of lr, xgb | 0.9603 | 0.9905 | [0.9811, 0.9976] | [-0.0095, +0.0047] no gain shown |
| type:ASC | ASC of lr, xgb | 0.9591 | 0.9905 | [0.9811, 0.9976] | [-0.0095, +0.0047] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9289 | 0.9622 | [0.9433, 0.9787] | [-0.0496, -0.0142] worse than the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.9591 | 0.9905 | [0.9811, 0.9976] | [-0.0095, +0.0047] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9289 | 0.9622 | [0.9433, 0.9787] | [-0.0496, -0.0142] worse than the best single model |
| type:WSCP | WSCP of lr, xgb | 0.9603 | 0.9905 | [0.9811, 0.9976] | [-0.0095, +0.0047] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.8910 | 0.9078 | [0.8818, 0.9338] | [-0.1111, -0.0614] worse than the best single model |
| k2 | WSCP of lr, xgb | 0.9603 | 0.9905 | [0.9811, 0.9976] | [-0.0095, +0.0047] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8750 | 0.8750 | 0.8983 | 0.8983 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.8021 | 0.8021 | 0.8227 | 0.8227 | yes |  | 0.2 |
| SVM (RBF kernel) | kernel | 0.9188 | 0.9188 | 0.9173 | 0.9173 | yes |  | 0.3 |
| XGBoost | boosted trees | 0.9585 | 0.9585 | 0.9929 | 0.9929 | yes | B | 4.8 |
| neural network (MLP) | neural network | 0.9579 | 0.9579 | 0.9622 | 0.9622 | yes |  | 6.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, xgb | xgb (ASC): 0.9928 | WSCP of lr+xgb: 0.9903 | [-0.0108, +0.0052] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, xgb | 0.3738 | WSCP | -0.0024 |

## Notes

- Weka reports precision; accuracy is given here.
- 77% of the records are synthetic (SMOTE): many lie between two real records, so a random split puts close relatives on both sides and flatters every model.
- With height and weight the label is almost a formula of two inputs; without them it is a real prediction.
- 2,111 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

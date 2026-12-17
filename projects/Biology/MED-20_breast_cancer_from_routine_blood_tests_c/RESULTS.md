# MED-20: Breast cancer from routine blood tests (Coimbra)

Run 2026-12-13 06:03 (0.25 min). 116 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Patrício M., Pereira J., Crisóstomo J., Matafome P., Gomes M., Seiça R., Caramelo F. (2018). Using resistin, glucose, age and BMI to predict the presence of breast cancer. BMC Cancer 18, 29

## What was done, in order

1. **Split.** One random split (seed 0): 92 training items and 24 test items (9 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.7857, test **0.9371**.
- CFA's choice (chosen on training): **WRCDS of BC** (SVM (RBF kernel), XGBoost): training 0.7939, test **0.9231**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1008, +0.0469]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9790 (logistic regression), best combination 0.9580 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0032** (sd 0.0444); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.12, p = 0.906: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCP of svm+xgb+mlp, test 0.9301; difference [-0.0979, +0.0667]: no gain shown.

On the test part, 7 of 24 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 4 | 2 of 4 |
| Diversity strength | 1 of 4 | 1 of 4 |
| Performance | 1 of 4 | 1 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9371 (svm (ASC)) | mean 0.8239, range 0.6294 to 0.9510 |
| CFA's choice, test | 0.9231 (WRCDS of svm+xgb) | mean 0.8207, range 0.6713 to 0.9371 |
| CFA minus best single | -0.0140, 95% CI [-0.1008, +0.0469] | mean -0.0032, sd 0.0444, range -0.0699 to +0.0769 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.12, p = 0.906: no gain shown |

Between splits the best single model's test AUC moved over 0.3217 and the difference over 0.1469 (one split's 95% interval is 0.1528 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9371 | yes | WRCDS of svm+xgb | 0.9231 | -0.0140 [-0.1008, +0.0469] | no gain shown | 2 of 10 | 29% |
| 1 | svm (ASC): 0.6853 | yes | ASC of knn+svm+xgb | 0.6713 | -0.0140 [-0.1009, +0.0714] | no gain shown | 2 of 10 | 17% |
| 2 | lr (ASC): 0.7273 | yes | ARC of lr+knn+svm | 0.7902 | +0.0629 [-0.0139, +0.1539] | no gain shown | 9 of 10 | 100% |
| 3 | svm (ASC): 0.9371 | yes | WRCDS of svm+xgb | 0.8671 | -0.0699 [-0.1945, +0.0000] | no gain shown | 4 of 10 | 3% |
| 4 | svm (ASC): 0.8112 | no | ASC of knn+xgb | 0.7762 | -0.0350 [-0.1704, +0.0963] | no gain shown | 1 of 10 | 0% |
| 5 | xgb (ASC): 0.6294 | yes | WSCP of knn+xgb | 0.7063 | +0.0769 [+0.0074, +0.1849] | beat the best single model | 1 of 10 | 100% |
| 6 | svm (ASC): 0.9510 | yes | WSCDS of lr+svm | 0.9371 | -0.0140 [-0.0625, +0.0000] | no gain shown | 7 of 10 | 3% |
| 7 | svm (ASC): 0.8811 | yes | WRCDS of knn+svm+xgb | 0.8671 | -0.0140 [-0.0593, +0.0000] | no gain shown | 5 of 10 | 56% |
| 8 | xgb (ASC): 0.8741 | yes | WSCDS of knn+svm+xgb | 0.8881 | +0.0140 [-0.0630, +0.1042] | no gain shown | 3 of 10 | 53% |
| 9 | svm (ASC): 0.7483 | yes | WRCDS of svm+xgb | 0.7692 | +0.0210 [-0.0421, +0.0979] | no gain shown | 4 of 10 | 30% |
| 10 | svm (ASC): 0.8811 | yes | ASC of knn+svm | 0.8322 | -0.0490 [-0.1259, +0.0000] | no gain shown | 4 of 10 | 18% |

## Beside the paper's numbers

| | Value |
|---|---|
| Patrício et al. 2018 (abstract): SVM on glucose, resistin, age and BMI, Monte Carlo cross-validation, 95% CI of the AUC | 0.87 to 0.91 |
| ... sensitivity / specificity | 82-88% / 85-90% |
| Reproduced here: our SVM on the same four inputs, 200 random 80/20 splits (their set-up): AUC | AUC 0.8793 (sd 0.0660) |
| Ours: best single, chosen on training (test part) | 0.9371 |
| Ours: CFA's choice, chosen on training (test part) | 0.9231 |
| Ours over 11 splits: best single, mean | 0.8239 |
| Ours over 11 splits: CFA's choice, mean | 0.8207 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.7857 | 0.9371 | [0.8056, 1.0000] | - |
| cfa | WRCDS of svm, xgb | 0.7939 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |
| type:ASC | ASC of svm, xgb | 0.7910 | 0.9161 | [0.7647, 1.0000] | [-0.1042, +0.0296] no gain shown |
| type:ARC | ARC of svm, xgb | 0.7932 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.7891 | 0.9091 | [0.7500, 1.0000] | [-0.1111, +0.0286] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.7939 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.7910 | 0.9161 | [0.7647, 1.0000] | [-0.1042, +0.0296] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.7924 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |
| k2 | WRCDS of svm, xgb | 0.7939 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |
| k3 | ASC of knn, svm, xgb | 0.7877 | 0.9231 | [0.7851, 1.0000] | [-0.1008, +0.0469] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6963 | 0.6963 | 0.9790 | 0.9790 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.7331 | 0.7331 | 0.9371 | 0.9336 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.7857 | 0.7857 | 0.9371 | 0.9406 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.7604 | 0.7604 | 0.8392 | 0.8427 | yes | C | 0.9 |
| neural network (MLP) | neural network | 0.7652 | 0.7652 | 0.9371 | 0.9441 | yes |  | 1.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | knn, svm, xgb | mlp (ASC): 0.8333 | WRCDS of knn+xgb: 0.7917 | [-0.2083, +0.1250] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | knn, xgb | 0.2321 | ASC | -0.0350 |
| BC | svm, xgb | 0.1823 | WRCDS | -0.0140 |
| AB | knn, svm | 0.1072 | WRCDS | +0.0210 |

## Notes

- The abstract counts 166 participants; the UCI file has 116 of them.
- 116 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

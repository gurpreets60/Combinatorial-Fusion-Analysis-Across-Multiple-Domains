# MED-26: Indian liver patients (ILPD)

Run 2026-12-13 06:17 (0.42 min). 583 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Straw I., Wu H. (2022). Investigating for bias in healthcare algorithms: a sex-stratified analysis of supervised machine learning models in liver disease prediction. BMJ Health & Care Informatics 29, e100457 (the data: Ramana B.V., Babu M.S.P., Venkateswarlu N.B. (2011), International Journal of Database Management Systems 3(2), 101-114)

## What was done, in order

1. **Split.** One random split (seed 0): 466 training items and 117 test items (10 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7146; 3 of 5 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours. The best single model (neural network (MLP)) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7232, test **0.7094**.
- CFA's choice (chosen on training): **ASC of AB** (logistic regression, nearest neighbours): training 0.7275, test **0.7094**.
- No skill on the test part (the training class shares): 0.7094.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0684, +0.0684]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7350 (logistic regression), best combination 0.7094 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 1, behind in 4; mean difference **+0.0070** (sd 0.0326); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.37, p = 0.722: **no gain shown**.
- Reference without the selection (all 3 models, 24 combinations): CFA's choice ASC of lr+knn, test 0.7094; difference [-0.0684, +0.0684]: no gain shown.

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
| Best single model, test | 0.7094 (mlp (ASC)) | mean 0.7071, range 0.6410 to 0.7521 |
| CFA's choice, test | 0.7094 (ASC of lr+knn) | mean 0.7141, range 0.6752 to 0.7521 |
| CFA minus best single | +0.0000, 95% CI [-0.0684, +0.0684] | mean +0.0070, sd 0.0326, range -0.0513 to +0.0684 |
| Verdict | no gain shown | CFA ahead in 6, tied in 1, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.37, p = 0.722: no gain shown |

Between splits the best single model's test accuracy moved over 0.1111 and the difference over 0.1197 (one split's 95% interval is 0.0979 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.7094 | no | ASC of lr+knn | 0.7094 | +0.0000 [-0.0684, +0.0684] | no gain shown | 1 of 3 | 0% |
| 1 | xgb (ASC): 0.7350 | yes | ASC of lr+knn | 0.6838 | -0.0513 [-0.1026, -0.0085] | worse than the best single model | 4 of 10 | 3% |
| 2 | lr (ASC): 0.6410 | no | ASC of xgb+mlp | 0.7094 | +0.0684 [-0.0085, +0.1538] | no gain shown | 1 of 10 | 100% |
| 3 | knn (ASC): 0.7179 | yes | WSCDS of lr+knn+xgb | 0.7436 | +0.0256 [-0.0088, +0.0684] | no gain shown | 2 of 6 | 75% |
| 4 | xgb (ASC): 0.7521 | yes | WSCDS of xgb+mlp | 0.7436 | -0.0085 [-0.0427, +0.0171] | no gain shown | 4 of 10 | 0% |
| 5 | lr (ASC): 0.7179 | no | ASC of xgb+mlp | 0.7009 | -0.0171 [-0.0515, +0.0256] | no gain shown | 1 of 10 | 0% |
| 6 | xgb (ASC): 0.7179 | yes | ASC of lr+knn+xgb+mlp | 0.7521 | +0.0342 [+0.0000, +0.0769] | no gain shown | 4 of 6 | 70% |
| 7 | lr (ASC): 0.6838 | yes | ARC of lr+xgb | 0.6923 | +0.0085 [-0.0171, +0.0342] | no gain shown | 1 of 10 | 100% |
| 8 | lr (ASC): 0.7179 | yes | ASC of lr+xgb | 0.7350 | +0.0171 [-0.0513, +0.0855] | no gain shown | 1 of 10 | 100% |
| 9 | xgb (ASC): 0.6496 | yes | WSCDS of lr+knn+xgb+mlp | 0.6752 | +0.0256 [-0.0171, +0.0769] | no gain shown | 7 of 10 | 78% |
| 10 | xgb (ASC): 0.7350 | yes | ASC of lr+xgb | 0.7094 | -0.0256 [-0.0855, +0.0256] | no gain shown | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Straw & Wu 2022 (abstract): published models reproduced, 100 random 70/30 splits, accuracy of logistic regression | 0.7131 |
| ... of the SVM | 0.794 |
| Reproduced here: our lr, 100 random 70/30 splits (their set-up) | accuracy 0.7196 (sd 0.0280) |
| Reproduced here: our svm, 100 random 70/30 splits (their set-up) | accuracy 0.7111 (sd 0.0257) |
| Ours: best single, chosen on training (test part) | 0.7094 |
| Ours: CFA's choice, chosen on training (test part) | 0.7094 |
| Ours over 11 splits: best single, mean | 0.7071 |
| Ours over 11 splits: CFA's choice, mean | 0.7141 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7232 | 0.7094 | [0.6325, 0.7863] | - |
| cfa | ASC of lr, knn | 0.7275 | 0.7094 | [0.6239, 0.7863] | [-0.0684, +0.0684] no gain shown |
| type:ASC | ASC of lr, knn | 0.7275 | 0.7094 | [0.6239, 0.7863] | [-0.0684, +0.0684] no gain shown |
| type:ARC | ARC of lr, knn | 0.7210 | 0.7009 | [0.6239, 0.7778] | [-0.0513, +0.0342] no gain shown |
| type:WSCDS | WSCDS of lr, knn | 0.7275 | 0.7094 | [0.6239, 0.7863] | [-0.0684, +0.0684] no gain shown |
| type:WRCDS | WRCDS of lr, knn | 0.7210 | 0.7009 | [0.6239, 0.7778] | [-0.0513, +0.0342] no gain shown |
| type:WSCP | WSCP of lr, knn | 0.7275 | 0.7094 | [0.6239, 0.7863] | [-0.0684, +0.0684] no gain shown |
| type:WRCP | WRCP of lr, knn | 0.7210 | 0.7009 | [0.6239, 0.7778] | [-0.0513, +0.0342] no gain shown |
| k2 | ASC of lr, knn | 0.7275 | 0.7094 | [0.6239, 0.7863] | [-0.0684, +0.0684] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7167 | 0.7167 | 0.7350 | 0.7350 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.7210 | 0.7210 | 0.7179 | 0.7179 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7146 | 0.7146 | 0.7094 | 0.7094 | no |  | 0.0 |
| XGBoost | boosted trees | 0.7146 | 0.7146 | 0.7094 | 0.7094 | no |  | 0.6 |
| neural network (MLP) | neural network | 0.7232 | 0.7232 | 0.7094 | 0.7094 | yes |  | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | lr (ASC): 0.7403 | WSCDS of lr+mlp: 0.7275 | [-0.0398, +0.0126] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.1307 | ASC | -0.0256 |

## Notes

- 71% of the people have liver disease, so always saying 'disease' scores 0.71.
- Straw & Wu also balanced the classes with SMOTE for some experiments and tuned each model; the paper's text does not make clear whether experiment 1 used the oversampled rows. Our models are not tuned and see the original rows only.
- Their sex-stratified analysis is not repeated here.
- 583 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

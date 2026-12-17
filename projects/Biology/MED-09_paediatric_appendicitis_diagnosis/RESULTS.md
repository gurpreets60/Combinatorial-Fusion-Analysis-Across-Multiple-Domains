# MED-09: Paediatric appendicitis diagnosis

Run 2026-12-13 06:56 (1.09 min). 780 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042

## What was done, in order

1. **Split.** One random split (seed 0): 624 training items and 156 test items (52 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9770, test **0.9792**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.9799, test **0.9785**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0053, +0.0038]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9792 (XGBoost), best combination 0.9795 (ASC of CD).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **-0.0004** (sd 0.0050); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.14, p = 0.888: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.9785; difference [-0.0053, +0.0038]: no gain shown.

On the test part, 2 of 156 combinations score better than the best single model, and 11 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9792 (xgb (ASC)) | mean 0.9840, range 0.9715 to 0.9956 |
| CFA's choice, test | 0.9785 (WSCDS of xgb+mlp) | mean 0.9836, range 0.9703 to 0.9942 |
| CFA minus best single | -0.0007, 95% CI [-0.0053, +0.0038] | mean -0.0004, sd 0.0050, range -0.0089 to +0.0101 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.14, p = 0.888: no gain shown |

Between splits the best single model's test AUC moved over 0.0241 and the difference over 0.0189 (one split's 95% interval is 0.0173 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9792 | yes | WSCDS of xgb+mlp | 0.9785 | -0.0007 [-0.0053, +0.0038] | no gain shown | 7 of 10 | 1% |
| 1 | xgb (ASC): 0.9956 | yes | WSCP of svm+xgb | 0.9942 | -0.0014 [-0.0058, +0.0020] | no gain shown | 7 of 10 | 1% |
| 2 | xgb (ASC): 0.9792 | yes | WSCDS of xgb+mlp | 0.9703 | -0.0089 [-0.0193, +0.0000] | no gain shown | 7 of 10 | 0% |
| 3 | xgb (ASC): 0.9882 | yes | WSCDS of xgb+mlp | 0.9886 | +0.0003 [-0.0082, +0.0101] | no gain shown | 7 of 10 | 10% |
| 4 | xgb (ASC): 0.9915 | yes | WSCDS of lr+xgb | 0.9841 | -0.0073 [-0.0186, +0.0003] | no gain shown | 7 of 10 | 0% |
| 5 | xgb (ASC): 0.9805 | yes | ASC of svm+xgb | 0.9824 | +0.0019 [-0.0066, +0.0129] | no gain shown | 2 of 10 | 38% |
| 6 | xgb (ASC): 0.9715 | yes | WSCP of svm+xgb | 0.9816 | +0.0101 [-0.0018, +0.0259] | no gain shown | 7 of 10 | 94% |
| 7 | xgb (ASC): 0.9758 | yes | WSCDS of xgb+mlp | 0.9742 | -0.0015 [-0.0123, +0.0105] | no gain shown | 7 of 10 | 2% |
| 8 | xgb (ASC): 0.9807 | yes | WSCDS of xgb+mlp | 0.9809 | +0.0002 [-0.0109, +0.0120] | no gain shown | 7 of 10 | 8% |
| 9 | xgb (ASC): 0.9920 | yes | WSCDS of xgb+mlp | 0.9923 | +0.0003 [-0.0061, +0.0072] | no gain shown | 7 of 10 | 7% |
| 10 | xgb (ASC): 0.9896 | yes | ASC of svm+xgb | 0.9920 | +0.0024 [-0.0018, +0.0089] | no gain shown | 7 of 10 | 33% |

## Beside the paper's numbers

| | Value |
|---|---|
| Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC | 0.8 |
| ... AUPR | 0.92 |
| Ours: best single, chosen on training (test part) | 0.9792 |
| Ours: CFA's choice, chosen on training (test part) | 0.9785 |
| Ours over 11 splits: best single, mean | 0.9840 |
| Ours over 11 splits: CFA's choice, mean | 0.9836 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9770 | 0.9792 | [0.9566, 0.9961] | - |
| cfa | WSCDS of xgb, mlp | 0.9799 | 0.9785 | [0.9562, 0.9957] | [-0.0053, +0.0038] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9794 | 0.9780 | [0.9558, 0.9952] | [-0.0062, +0.0037] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9783 | 0.9747 | [0.9487, 0.9946] | [-0.0128, +0.0025] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9799 | 0.9785 | [0.9562, 0.9957] | [-0.0053, +0.0038] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9777 | 0.9742 | [0.9487, 0.9941] | [-0.0148, +0.0033] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.9794 | 0.9780 | [0.9558, 0.9952] | [-0.0062, +0.0037] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.9782 | 0.9747 | [0.9487, 0.9946] | [-0.0128, +0.0025] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9799 | 0.9785 | [0.9562, 0.9957] | [-0.0053, +0.0038] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.9793 | 0.9782 | [0.9559, 0.9953] | [-0.0060, +0.0040] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9784 | 0.9763 | [0.9540, 0.9944] | [-0.0099, +0.0038] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.9762 | 0.9758 | [0.9516, 0.9942] | [-0.0113, +0.0037] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9678 | 0.9678 | 0.9601 | 0.9601 | yes | A | 0.2 |
| nearest neighbours | neighbours | 0.8949 | 0.8949 | 0.9157 | 0.9161 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.9595 | 0.9595 | 0.9623 | 0.9624 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.9770 | 0.9770 | 0.9792 | 0.9791 | yes | D | 0.9 |
| neural network (MLP) | neural network | 0.9561 | 0.9561 | 0.9689 | 0.9690 | yes | E | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9886 | WSCDS of xgb+mlp: 0.9883 | [-0.0030, +0.0023] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.3016 | WSCP | +0.0003 |
| CE | svm, mlp | 0.2550 | ARC | +0.0004 |
| BD | knn, xgb | 0.2543 | WSCP | -0.0051 |
| AC | lr, svm | 0.2470 | WRCDS | +0.0027 |
| BE | knn, mlp | 0.1980 | WSCP | -0.0022 |
| AB | lr, knn | 0.1916 | WSCP | -0.0012 |
| BC | knn, svm | 0.0958 | ARC | -0.0153 |
| AD | lr, xgb | 0.0874 | WSCDS | -0.0034 |
| DE | xgb, mlp | 0.0820 | WSCDS | -0.0007 |
| AE | lr, mlp | 0.0182 | WSCP | -0.0024 |

## Notes

- The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), including the ultrasound findings written down by the clinicians, so the numbers are related, not the same experiment.
- Left out: length of stay, management and severity (known only later or other answers) and the presumptive diagnosis (the clinician's own guess).
- The ultrasound image number is left out: it is an id, yet it carries the order of recruitment (99% of the last 100 children in the file have appendicitis, 44% of the first 100). With it, XGBoost's 5-fold AUC was 0.992; without it 0.984 (logistic regression 0.966 either way).
- Many inputs are missing for some children (ultrasound findings especially): numbers get the training median, categories a 'missing' level.
- 780 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

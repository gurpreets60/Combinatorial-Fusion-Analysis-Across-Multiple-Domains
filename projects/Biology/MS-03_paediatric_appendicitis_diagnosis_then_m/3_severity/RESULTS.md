# MS-03: Paediatric appendicitis: diagnosis, then management, then severity, step 3 of 3: complicated or uncomplicated

Run 2026-12-13 07:58 (0.01 min). 780 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer); the same items are test items in every step: 624 training items and 156 test items (54 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9051, test **0.9593**.
- CFA's choice (chosen on training): **ARC of CDE** (SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9147, test **0.9713**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0004, +0.0279]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9729 (SVM (RBF kernel)), best combination 0.9786 (WRCDS of CE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0047** (sd 0.0088); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.93, p = 0.376: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of svm+xgb+mlp, test 0.9713; difference [+0.0004, +0.0279]: beat the best single model.

On the test part, 141 of 156 combinations score better than the best single model, and 67 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 24 of 26 | 23 of 26 |
| Diversity strength | 24 of 26 | 23 of 26 |
| Performance | 24 of 26 | 23 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9593 (xgb (ASC)) | mean 0.9142, range 0.8646 to 0.9593 |
| CFA's choice, test | 0.9713 (ARC of svm+xgb+mlp) | mean 0.9189, range 0.8496 to 0.9713 |
| CFA minus best single | +0.0120, 95% CI [+0.0004, +0.0279] | mean +0.0047, sd 0.0088, range -0.0150 to +0.0154 |
| Verdict | beat the best single model | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.93, p = 0.376: no gain shown |

Between splits the best single model's test AUC moved over 0.0947 and the difference over 0.0304 (one split's 95% interval is 0.0440 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9593 | yes | ARC of svm+xgb+mlp | 0.9713 | +0.0120 [+0.0004, +0.0279] | beat the best single model | 5 of 10 | 90% |
| 1 | svm (ASC): 0.9163 | yes | ARC of lr+knn+svm+xgb | 0.9130 | -0.0033 [-0.0209, +0.0127] | no gain shown | 5 of 10 | 6% |
| 2 | svm (ASC): 0.9154 | yes | ARC of lr+knn+svm | 0.9308 | +0.0154 [-0.0018, +0.0365] | no gain shown | 8 of 10 | 100% |
| 3 | mlp (ASC): 0.8844 | yes | WSCP of lr+knn+xgb+mlp | 0.8875 | +0.0031 [-0.0394, +0.0466] | no gain shown | 5 of 10 | 43% |
| 4 | mlp (ASC): 0.9261 | yes | ARC of svm+xgb+mlp | 0.9253 | -0.0008 [-0.0134, +0.0105] | no gain shown | 5 of 10 | 10% |
| 5 | svm (ASC): 0.8930 | yes | WSCDS of knn+svm+mlp | 0.9009 | +0.0079 [-0.0136, +0.0322] | no gain shown | 7 of 10 | 63% |
| 6 | xgb (ASC): 0.9317 | yes | WRCDS of lr+knn+svm+xgb | 0.9453 | +0.0136 [-0.0035, +0.0330] | no gain shown | 5 of 10 | 100% |
| 7 | mlp (ASC): 0.9435 | no | ARC of lr+svm+xgb | 0.9467 | +0.0032 [-0.0167, +0.0245] | no gain shown | 2 of 10 | 75% |
| 8 | lr (ASC): 0.9266 | yes | WSCP of lr+knn+svm+xgb+mlp | 0.9355 | +0.0089 [-0.0131, +0.0341] | no gain shown | 7 of 10 | 90% |
| 9 | xgb (ASC): 0.8952 | yes | ARC of svm+xgb | 0.9023 | +0.0071 [-0.0139, +0.0287] | no gain shown | 5 of 10 | 69% |
| 10 | svm (ASC): 0.8646 | yes | ARC of lr+knn+svm | 0.8496 | -0.0150 [-0.0467, +0.0142] | no gain shown | 5 of 10 | 35% |

## Beside the paper's numbers

| | Value |
|---|---|
| Marcinkevičs et al. 2024: severity, AUROC and AUPR (no open copy of the numbers checked) | not checked |
| Ours: best single, chosen on training (test part) | 0.9593 |
| Ours: CFA's choice, chosen on training (test part) | 0.9713 |
| Ours over 11 splits: best single, mean | 0.9142 |
| Ours over 11 splits: CFA's choice, mean | 0.9189 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9051 | 0.9593 | [0.9243, 0.9835] | - |
| cfa | ARC of svm, xgb, mlp | 0.9147 | 0.9713 | [0.9445, 0.9902] | [+0.0004, +0.0279] beat the best single model |
| type:ASC | ASC of svm, xgb, mlp | 0.9136 | 0.9671 | [0.9371, 0.9877] | [-0.0029, +0.0226] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.9147 | 0.9713 | [0.9445, 0.9902] | [+0.0004, +0.0279] beat the best single model |
| type:WSCDS | WSCDS of svm, xgb, mlp | 0.9133 | 0.9678 | [0.9375, 0.9884] | [-0.0046, +0.0247] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.9136 | 0.9701 | [0.9420, 0.9893] | [+0.0000, +0.0254] no gain shown |
| type:WSCP | WSCP of svm, xgb, mlp | 0.9137 | 0.9671 | [0.9371, 0.9877] | [-0.0029, +0.0226] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.9146 | 0.9715 | [0.9445, 0.9904] | [+0.0004, +0.0284] beat the best single model |
| k2 | WRCDS of svm, xgb | 0.9123 | 0.9681 | [0.9386, 0.9879] | [+0.0013, +0.0192] beat the best single model |
| k3 | ARC of svm, xgb, mlp | 0.9147 | 0.9713 | [0.9445, 0.9902] | [+0.0004, +0.0279] beat the best single model |
| k4 | ARC of lr, svm, xgb, mlp | 0.9138 | 0.9722 | [0.9460, 0.9904] | [-0.0019, +0.0327] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.9120 | 0.9712 | [0.9428, 0.9899] | [-0.0019, +0.0296] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8918 | 0.8918 | 0.9498 | 0.9501 | yes | A | 0.7 |
| nearest neighbours | neighbours | 0.8723 | 0.8723 | 0.9505 | 0.9503 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9023 | 0.9023 | 0.9725 | 0.9729 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.9051 | 0.9051 | 0.9593 | 0.9598 | yes | D | 1.7 |
| neural network (MLP) | neural network | 0.9014 | 0.9014 | 0.9525 | 0.9525 | yes | E | 0.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | svm (ASC): 0.7975 | WRCDS of lr+svm+xgb: 0.8266 | [-0.0723, +0.1220] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2419 | WRCDS | -0.0044 |
| AC | lr, svm | 0.2122 | ARC | -0.0053 |
| CE | svm, mlp | 0.1876 | WSCDS | +0.0027 |
| BC | knn, svm | 0.1855 | WSCDS | -0.0034 |
| BD | knn, xgb | 0.1087 | ARC | -0.0007 |
| DE | xgb, mlp | 0.0999 | WRCP | +0.0047 |
| AB | lr, knn | 0.0790 | WRCDS | +0.0097 |
| BE | knn, mlp | 0.0704 | WSCP | +0.0064 |
| AE | lr, mlp | 0.0566 | WSCDS | +0.0003 |
| AD | lr, xgb | 0.0474 | WRCP | +0.0027 |

## In the chain

Step 3 of 3. Scores passed on from earlier steps: 1_diagnosis score (CFA), 2_management score (CFA).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | ARC of svm+xgb+mlp | 0.9713 |
| best single passed on, best single here | SVM (RBF kernel) (ASC) | 0.9718 |

Difference (+ = the CFA chain better), 95% interval [-0.0117, +0.0100]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 7, behind in 4, mean difference +0.0060; corrected resampled t-test p = 0.338: **no gain shown**.

## Notes

- Step 3 of a 3-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_diagnosis score (CFA), 2_management score (CFA). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Inputs as in MED-09 (52). Step 1 asks MED-09's question on the same random split (seed 0), but the training items are kept in file order, so its folds, and its numbers, differ slightly from MED-09's own run.
- Management: surgical = primary surgical (270), secondary surgical (26) or simultaneous appendectomy (1); conservative 483. Severity: complicated 119 (all treated surgically); uncomplicated 661, which includes the 317 children without appendicitis, as in the paper.
- The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), so the numbers are related, not the same experiment.
- Missing inputs: numbers get the training median, categories a 'missing' level.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

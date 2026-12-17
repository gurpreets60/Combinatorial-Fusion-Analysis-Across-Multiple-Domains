# MS-03: Paediatric appendicitis: diagnosis, then management, then severity, step 2 of 3: surgical or conservative management

Run 2026-12-13 07:58 (0.01 min). 780 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer); the same items are test items in every step: 624 training items and 156 test items (53 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.9589, test **0.9712**.
- CFA's choice (chosen on training): **ASC of ADE** (logistic regression, XGBoost, neural network (MLP)): training 0.9620, test **0.9693**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0122, +0.0075]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9713 (logistic regression), best combination 0.9696 (WSCDS of AE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0047** (sd 0.0060); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.34, p = 0.209: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+xgb+mlp, test 0.9693; difference [-0.0122, +0.0075]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 18 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9712 (lr (ASC)) | mean 0.9625, range 0.9270 to 0.9829 |
| CFA's choice, test | 0.9693 (ASC of lr+xgb+mlp) | mean 0.9672, range 0.9405 to 0.9841 |
| CFA minus best single | -0.0019, 95% CI [-0.0122, +0.0075] | mean +0.0047, sd 0.0060, range -0.0033 to +0.0134 |
| Verdict | no gain shown | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.34, p = 0.209: no gain shown |

Between splits the best single model's test AUC moved over 0.0559 and the difference over 0.0167 (one split's 95% interval is 0.0208 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.9712 | yes | ASC of lr+xgb+mlp | 0.9693 | -0.0019 [-0.0122, +0.0075] | no gain shown | 8 of 10 | 0% |
| 1 | lr (ASC): 0.9733 | yes | WSCDS of xgb+mlp | 0.9815 | +0.0083 [-0.0031, +0.0209] | no gain shown | 8 of 10 | 85% |
| 2 | svm (ASC): 0.9546 | yes | WSCDS of lr+svm+xgb | 0.9643 | +0.0097 [-0.0017, +0.0242] | no gain shown | 9 of 10 | 86% |
| 3 | lr (ASC): 0.9564 | yes | ASC of lr+svm+xgb | 0.9688 | +0.0124 [+0.0002, +0.0278] | beat the best single model | 8 of 10 | 100% |
| 4 | lr (ASC): 0.9723 | yes | WSCDS of lr+xgb+mlp | 0.9786 | +0.0063 [-0.0009, +0.0154] | no gain shown | 8 of 10 | 69% |
| 5 | lr (ASC): 0.9672 | yes | WRCDS of lr+xgb | 0.9641 | -0.0031 [-0.0115, +0.0060] | no gain shown | 8 of 10 | 6% |
| 6 | lr (ASC): 0.9481 | yes | WSCP of lr+svm+xgb+mlp | 0.9505 | +0.0024 [-0.0060, +0.0122] | no gain shown | 8 of 10 | 51% |
| 7 | lr (ASC): 0.9786 | yes | WRCDS of lr+xgb | 0.9753 | -0.0033 [-0.0133, +0.0034] | no gain shown | 8 of 10 | 0% |
| 8 | mlp (ASC): 0.9270 | yes | WRCDS of xgb+mlp | 0.9405 | +0.0134 [-0.0015, +0.0313] | no gain shown | 8 of 10 | 96% |
| 9 | lr (ASC): 0.9829 | yes | WSCDS of lr+xgb+mlp | 0.9841 | +0.0012 [-0.0036, +0.0062] | no gain shown | 8 of 10 | 46% |
| 10 | lr (ASC): 0.9554 | yes | ASC of lr+svm+xgb | 0.9623 | +0.0068 [-0.0029, +0.0174] | no gain shown | 8 of 10 | 83% |

## Beside the paper's numbers

| | Value |
|---|---|
| Marcinkevičs et al. 2024: management, AUROC and AUPR (no open copy of the numbers checked) | not checked |
| Ours: best single, chosen on training (test part) | 0.9712 |
| Ours: CFA's choice, chosen on training (test part) | 0.9693 |
| Ours over 11 splits: best single, mean | 0.9625 |
| Ours over 11 splits: CFA's choice, mean | 0.9672 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9589 | 0.9712 | [0.9476, 0.9901] | - |
| cfa | ASC of lr, xgb, mlp | 0.9620 | 0.9693 | [0.9433, 0.9881] | [-0.0122, +0.0075] no gain shown |
| type:ASC | ASC of lr, xgb, mlp | 0.9620 | 0.9693 | [0.9433, 0.9881] | [-0.0122, +0.0075] no gain shown |
| type:ARC | ARC of lr, svm, xgb, mlp | 0.9615 | 0.9632 | [0.9336, 0.9858] | [-0.0196, +0.0026] no gain shown |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.9618 | 0.9689 | [0.9432, 0.9877] | [-0.0123, +0.0077] no gain shown |
| type:WRCDS | WRCDS of lr, svm, xgb, mlp | 0.9614 | 0.9651 | [0.9367, 0.9861] | [-0.0176, +0.0045] no gain shown |
| type:WSCP | WSCP of lr, xgb, mlp | 0.9620 | 0.9694 | [0.9438, 0.9881] | [-0.0117, +0.0077] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.9615 | 0.9632 | [0.9336, 0.9858] | [-0.0196, +0.0026] no gain shown |
| k2 | WRCDS of lr, svm | 0.9614 | 0.9658 | [0.9380, 0.9879] | [-0.0146, +0.0033] no gain shown |
| k3 | ASC of lr, xgb, mlp | 0.9620 | 0.9693 | [0.9433, 0.9881] | [-0.0122, +0.0075] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.9617 | 0.9648 | [0.9362, 0.9873] | [-0.0201, +0.0050] no gain shown |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.9586 | 0.9628 | [0.9348, 0.9844] | [-0.0215, +0.0034] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9589 | 0.9589 | 0.9712 | 0.9713 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.9036 | 0.9036 | 0.9216 | 0.9214 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9567 | 0.9567 | 0.9481 | 0.9484 | yes | C | 0.1 |
| XGBoost | boosted trees | 0.9509 | 0.9509 | 0.9554 | 0.9549 | yes | D | 1.6 |
| neural network (MLP) | neural network | 0.9537 | 0.9537 | 0.9589 | 0.9587 | yes | E | 0.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | lr (ASC): 0.9629 | ASC of lr+xgb+mlp: 0.9598 | [-0.0156, +0.0089] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2411 | ARC | -0.0012 |
| BD | knn, xgb | 0.2182 | WRCDS | -0.0031 |
| CE | svm, mlp | 0.2131 | WRCP | -0.0024 |
| AC | lr, svm | 0.2100 | WRCDS | -0.0054 |
| AB | lr, knn | 0.1922 | WSCP | -0.0104 |
| BE | knn, mlp | 0.1898 | WRCDS | -0.0062 |
| BC | knn, svm | 0.1349 | ARC | -0.0076 |
| AD | lr, xgb | 0.0412 | ASC | -0.0030 |
| DE | xgb, mlp | 0.0391 | WSCDS | +0.0056 |
| AE | lr, mlp | 0.0125 | WSCP | -0.0016 |

## In the chain

Step 2 of 3. Scores passed on from earlier steps: 1_diagnosis score (CFA).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | ASC of lr+xgb+mlp | 0.9693 |
| best single passed on, best single here | logistic regression (ASC) | 0.9700 |

Difference (+ = the CFA chain better), 95% interval [-0.0110, +0.0096]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 8, behind in 3, mean difference +0.0044; corrected resampled t-test p = 0.193: **no gain shown**.

## Notes

- Step 2 of a 3-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_diagnosis score (CFA). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Inputs as in MED-09 (52). Step 1 asks MED-09's question on the same random split (seed 0), but the training items are kept in file order, so its folds, and its numbers, differ slightly from MED-09's own run.
- Management: surgical = primary surgical (270), secondary surgical (26) or simultaneous appendectomy (1); conservative 483. Severity: complicated 119 (all treated surgically); uncomplicated 661, which includes the 317 children without appendicitis, as in the paper.
- The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), so the numbers are related, not the same experiment.
- Missing inputs: numbers get the training median, categories a 'missing' level.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# MFG-01: Machine failure (AI4I 2020)

Run 2026-12-13 05:00 (6.25 min). 10,000 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74

## What was done, in order

1. **Split.** One random split (seed 0): 8,000 training items and 2,000 test items (6 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 12 of 45; 10 candidates; kept (the best performers of the candidates): A = nearest neighbours, B = SVM (RBF kernel), C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9724, test **0.9738**.
- CFA's choice (chosen on training): **WRCDS of BCEF** (SVM (RBF kernel), random forest, XGBoost, neural network (MLP)): training 0.9763, test **0.9667**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0133, -0.0017]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9738 (XGBoost), best combination 0.9739 (WRCP of CE).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0011** (sd 0.0045); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.43, p = 0.674: **no gain shown**.

On the test part, 3 of 342 combinations score better than the best single model, and 50 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 1 of 57 |
| Diversity strength | 0 of 57 | 1 of 57 |
| Performance | 0 of 57 | 1 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9738 (xgb (ASC)) | mean 0.9700, range 0.9528 to 0.9796 |
| CFA's choice, test | 0.9667 (WRCDS of svm+rf+xgb+mlp) | mean 0.9712, range 0.9539 to 0.9857 |
| CFA minus best single | -0.0071, 95% CI [-0.0133, -0.0017] | mean +0.0011, sd 0.0045, range -0.0071 to +0.0062 |
| Verdict | worse than the best single model | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 1, no gain shown: 9, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.43, p = 0.674: no gain shown |

Between splits the best single model's test AUC moved over 0.0268 and the difference over 0.0133 (one split's 95% interval is 0.0149 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9738 | yes | WRCDS of svm+rf+xgb+mlp | 0.9667 | -0.0071 [-0.0133, -0.0017] | worse than the best single model | 12 of 45 | 1% |
| 1 | xgb (ASC): 0.9791 | yes | ARC of xgb+mlp | 0.9843 | +0.0052 [+0.0004, +0.0122] | beat the best single model | 12 of 45 | 70% |
| 2 | xgb (ASC): 0.9780 | yes | WRCDS of svm+rf+xgb+mlp | 0.9786 | +0.0006 [-0.0110, +0.0149] | no gain shown | 12 of 45 | 13% |
| 3 | xgb (ASC): 0.9757 | yes | WSCDS of rf+xgb+mlp | 0.9791 | +0.0033 [-0.0052, +0.0151] | no gain shown | 11 of 45 | 16% |
| 4 | xgb (ASC): 0.9586 | yes | WSCDS of rf+xgb+mlp | 0.9539 | -0.0047 [-0.0118, +0.0017] | no gain shown | 10 of 45 | 24% |
| 5 | xgb (ASC): 0.9528 | yes | WRCDS of svm+rf+xgb+mlp | 0.9562 | +0.0034 [-0.0018, +0.0087] | no gain shown | 12 of 45 | 37% |
| 6 | xgb (ASC): 0.9796 | yes | ARC of rf+xgb+mlp | 0.9857 | +0.0062 [-0.0009, +0.0198] | no gain shown | 11 of 45 | 28% |
| 7 | xgb (ASC): 0.9624 | yes | WRCDS of svm+rf+xgb+mlp | 0.9652 | +0.0028 [-0.0021, +0.0077] | no gain shown | 11 of 45 | 27% |
| 8 | xgb (ASC): 0.9685 | yes | WRCDS of svm+rf+xgb | 0.9644 | -0.0042 [-0.0119, +0.0023] | no gain shown | 12 of 45 | 2% |
| 9 | xgb (ASC): 0.9678 | yes | WRCDS of rf+xgb+mlp | 0.9735 | +0.0057 [-0.0027, +0.0160] | no gain shown | 11 of 45 | 51% |
| 10 | xgb (ASC): 0.9742 | yes | WRCDS of svm+rf+xgb+mlp | 0.9757 | +0.0014 [-0.0015, +0.0049] | no gain shown | 12 of 45 | 10% |

## Beside the paper's numbers

| | Value |
|---|---|
| Matzka 2020: introduces the data set and an explainable model; no open copy of its numbers could be checked | not checked |
| Reproduced here: our random forest, 10-fold cross-validation | accuracy 0.9814 (sd 0.0028), F1 0.6639 (sd 0.0504), AUC 0.9682 (sd 0.0171) |
| Ours: best single, chosen on training (test part) | 0.9738 |
| Ours: CFA's choice, chosen on training (test part) | 0.9667 |
| Ours over 11 splits: best single, mean | 0.9700 |
| Ours over 11 splits: CFA's choice, mean | 0.9712 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9724 | 0.9738 | [0.9534, 0.9898] | - |
| cfa | WRCDS of svm, rf, xgb, mlp | 0.9763 | 0.9667 | [0.9431, 0.9850] | [-0.0133, -0.0017] worse than the best single model |
| type:ASC | ASC of rf, xgb, mlp | 0.9756 | 0.9709 | [0.9532, 0.9863] | [-0.0102, +0.0056] no gain shown |
| type:ARC | ARC of rf, xgb, mlp | 0.9761 | 0.9684 | [0.9467, 0.9856] | [-0.0115, -0.0005] worse than the best single model |
| type:WSCDS | WSCDS of rf, xgb, mlp | 0.9756 | 0.9710 | [0.9531, 0.9864] | [-0.0100, +0.0056] no gain shown |
| type:WRCDS | WRCDS of svm, rf, xgb, mlp | 0.9763 | 0.9667 | [0.9431, 0.9850] | [-0.0133, -0.0017] worse than the best single model |
| type:WSCP | WSCP of rf, xgb, mlp | 0.9756 | 0.9709 | [0.9532, 0.9863] | [-0.0103, +0.0056] no gain shown |
| type:WRCP | WRCP of rf, xgb, mlp | 0.9761 | 0.9684 | [0.9466, 0.9856] | [-0.0116, -0.0005] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.9756 | 0.9673 | [0.9438, 0.9858] | [-0.0114, -0.0023] worse than the best single model |
| k3 | ARC of rf, xgb, mlp | 0.9761 | 0.9684 | [0.9467, 0.9856] | [-0.0115, -0.0005] worse than the best single model |
| k4 | WRCDS of svm, rf, xgb, mlp | 0.9763 | 0.9667 | [0.9431, 0.9850] | [-0.0133, -0.0017] worse than the best single model |
| k5 | WSCP of svm, rf, et, xgb, mlp | 0.9754 | 0.9606 | [0.9259, 0.9850] | [-0.0256, -0.0032] worse than the best single model |
| k6 | ARC of knn, svm, rf, et, xgb, mlp | 0.9743 | 0.9624 | [0.9352, 0.9826] | [-0.0189, -0.0048] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8803 | 0.8803 | 0.8927 | 0.8926 | yes |  | 0.1 |
| linear discriminant | linear | 0.8719 | 0.8719 | 0.8872 | 0.8872 | yes |  | 0.0 |
| naive Bayes | probabilistic | 0.8685 | 0.8685 | 0.8391 | 0.8391 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.9085 | 0.9085 | 0.8780 | 0.8716 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.9500 | 0.9500 | 0.9417 | 0.9417 | yes | B | 0.6 |
| decision tree | single tree | 0.8842 | 0.8842 | 0.8873 | 0.8873 | yes |  | 0.1 |
| random forest | bagged trees | 0.9706 | 0.9706 | 0.9704 | 0.9704 | yes | C | 5.6 |
| extra trees | bagged trees | 0.9627 | 0.9627 | 0.9464 | 0.9464 | yes | D | 4.5 |
| XGBoost | boosted trees | 0.9724 | 0.9724 | 0.9738 | 0.9738 | yes | E | 1.1 |
| neural network (MLP) | neural network | 0.9678 | 0.9678 | 0.9484 | 0.9484 | yes | F | 22.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | svm, tree, rf, et, xgb, mlp | xgb (ASC): 0.7737 | WRCDS of tree+rf+xgb+mlp: 0.7538 | [-0.0558, +0.0110] no gain shown |
| F1 | svm, tree, rf, et, xgb, mlp | xgb (ASC): 0.6912 | ARC of xgb+mlp: 0.6767 | [-0.0704, +0.0410] no gain shown |
| accuracy | svm, tree, rf, et, xgb, mlp | rf (ASC): 0.9780 | ARC of xgb+mlp: 0.9785 | [-0.0035, +0.0045] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | svm, xgb | 0.2849 | WRCDS | -0.0028 |
| BF | svm, mlp | 0.2754 | WRCDS | +0.0010 |
| AB | knn, svm | 0.2726 | WSCDS | +0.0032 |
| BC | svm, rf | 0.2703 | WRCDS | -0.0017 |
| BD | svm, et | 0.2648 | WRCDS | +0.0060 |
| AE | knn, xgb | 0.0644 | ARC | -0.0088 |
| DE | et, xgb | 0.0524 | ARC | -0.0082 |
| EF | xgb, mlp | 0.0394 | WSCDS | -0.0065 |
| CE | rf, xgb | 0.0392 | WRCP | +0.0000 |
| AC | knn, rf | 0.0362 | WRCDS | -0.0076 |
| AF | knn, mlp | 0.0304 | WRCDS | -0.0033 |
| AD | knn, et | 0.0234 | WRCDS | -0.0045 |
| DF | et, mlp | 0.0201 | WSCDS | +0.0032 |
| CD | rf, et | 0.0179 | WSCP | -0.0086 |
| CF | rf, mlp | 0.0160 | WSCP | -0.0018 |

## Notes

- The five failure-mode columns (tool wear, heat dissipation, power, overstrain, random) are left out: machine failure is defined as any of them, so they carry the answer.
- 339 failures: the data set counts as small (at most 500 items in the rarer class), so it gets 10 extra splits.
- The paper is behind IEEE's paywall and no open copy of its results could be checked.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# CYB-12: SMS spam

Run 2026-12-13 06:32 (0.96 min). 5,574 rows. Measure: MCC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Almeida T.A., Gómez Hidalgo J.M., Yamakami A. (2011). Contributions to the study of SMS spam filtering: new collection and results. Proceedings of the 11th ACM Symposium on Document Engineering (DocEng 2011), 259-262

## What was done, in order

1. **Split.** One random split (seed 0): 4,459 training items and 1,115 test items (2003 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MCC: 0.0000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9553, test **0.9609**.
- CFA's choice (chosen on training): **WSCDS of ACDE** (logistic regression, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.9698, test **0.9570**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0207, +0.0124]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9609 (XGBoost), best combination 0.9727 (WSCDS of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+svm+xgb+mlp, test 0.9570; difference [-0.0207, +0.0124]: no gain shown.

On the test part, 27 of 156 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 3 of 26 |
| Diversity strength | 5 of 26 | 2 of 26 |
| Performance | 8 of 26 | 3 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Almeida et al. 2011: accuracy and MCC of several filters (an SVM best); no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9609 |
| Ours: CFA's choice, chosen on training (test part) | 0.9570 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9553 | 0.9609 | [0.9345, 0.9840] | - |
| cfa | WSCDS of lr, svm, xgb, mlp | 0.9698 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| type:ASC | ASC of lr, svm, xgb, mlp | 0.9688 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9659 | 0.9530 | [0.9237, 0.9775] | [-0.0248, +0.0077] no gain shown |
| type:WSCDS | WSCDS of lr, svm, xgb, mlp | 0.9698 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.9669 | 0.9530 | [0.9237, 0.9775] | [-0.0248, +0.0077] no gain shown |
| type:WSCP | WSCP of lr, svm, xgb, mlp | 0.9688 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.9659 | 0.9530 | [0.9237, 0.9775] | [-0.0248, +0.0077] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.9670 | 0.9609 | [0.9337, 0.9843] | [-0.0158, +0.0138] no gain shown |
| k3 | WSCDS of lr, xgb, mlp | 0.9688 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.9698 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9679 | 0.9570 | [0.9285, 0.9812] | [-0.0207, +0.0124] no gain shown |

## Every model

Training = out-of-fold MCC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9502 | 0.9502 | 0.9332 | 0.9371 | yes | A | 2.3 |
| nearest neighbours | neighbours | 0.8049 | 0.8049 | 0.8249 | 0.8249 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9432 | 0.9432 | 0.9529 | 0.9529 | yes | C | 38.2 |
| XGBoost | boosted trees | 0.9521 | 0.9521 | 0.9609 | 0.9570 | yes | D | 10.3 |
| neural network (MLP) | neural network | 0.9553 | 0.9553 | 0.9609 | 0.9609 | yes | E | 3.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9892 | WSCDS of lr+svm+xgb+mlp: 0.9901 | [-0.0027, +0.0045] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, svm | 0.2567 | WRCDS | -0.0040 |
| CE | svm, mlp | 0.2543 | WSCDS | -0.0039 |
| CD | svm, xgb | 0.2542 | ARC | -0.0000 |
| BE | knn, mlp | 0.2329 | ASC | -0.0079 |
| AB | lr, knn | 0.2204 | WSCP | +0.0002 |
| BD | knn, xgb | 0.2198 | WSCP | -0.0077 |
| BC | knn, svm | 0.2063 | WSCP | -0.0119 |
| AE | lr, mlp | 0.0637 | ARC | -0.0199 |
| DE | xgb, mlp | 0.0545 | WSCDS | -0.0001 |
| AD | lr, xgb | 0.0103 | ASC | -0.0158 |

## Notes

- Words are taken from the training messages only, so the test messages do not shape the inputs.
- 403 messages are repeated; kept.
- 5,574 rows and 747 spam: above both small-data limits, so one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# SOC-01: Income above $50K (Adult census)

Run 2026-12-13 07:46 (1.0 min). 45,222 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Kohavi R. (1996). Scaling up the accuracy of naive-Bayes classifiers: a decision-tree hybrid. Proceedings of the Second International Conference on Knowledge Discovery and Data Mining (KDD-96), 202-207

## What was done, in order

1. **Split.** The official training and test files (rows with unknown values removed, as in the notes): 30,162 training items and 15,060 test items (14 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.7511; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8682, test **0.8673**.
- CFA's choice (chosen on training): **WSCDS of AD** (logistic regression, XGBoost): training 0.8699, test **0.8699**.
- No skill on the test part (the training class shares): 0.7543.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0002, +0.0052]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8673 (XGBoost), best combination 0.8699 (WSCDS of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb, test 0.8699; difference [+0.0002, +0.0052]: beat the best single model.

On the test part, 10 of 66 combinations score better than the best single model, and 16 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 11 | 2 of 11 |
| Diversity strength | 2 of 11 | 0 of 11 |
| Performance | 2 of 11 | 2 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| adult.names (the data set's notes), official split, unknowns removed, MLC++ defaults: accuracy of NBTree | 0.859 |
| ... FSS naive Bayes | 0.8595 |
| ... C4.5 | 0.8446 |
| ... naive Bayes | 0.8388 |
| ... 1 nearest neighbour | 0.7858 |
| ... 3 nearest neighbours | 0.7965 |
| Reproduced here: our nb, the official split | accuracy 0.7718 (sd 0.0000) |
| Reproduced here: our tree, the official split | accuracy 0.8231 (sd 0.0000) |
| Reproduced here: our knn, the official split | accuracy 0.8400 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.8673 |
| Ours: CFA's choice, chosen on training (test part) | 0.8699 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8682 | 0.8673 | [0.8618, 0.8730] | - |
| cfa | WSCDS of lr, xgb | 0.8699 | 0.8699 | [0.8647, 0.8758] | [+0.0002, +0.0052] beat the best single model |
| type:ASC | ASC of svm, xgb | 0.8683 | 0.8683 | [0.8632, 0.8743] | [-0.0017, +0.0039] no gain shown |
| type:ARC | ARC of svm, xgb | 0.8685 | 0.8683 | [0.8631, 0.8744] | [-0.0019, +0.0041] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.8699 | 0.8699 | [0.8647, 0.8758] | [+0.0002, +0.0052] beat the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.8672 | 0.8669 | [0.8618, 0.8726] | [-0.0035, +0.0028] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.8683 | 0.8683 | [0.8632, 0.8742] | [-0.0017, +0.0038] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.8684 | 0.8681 | [0.8629, 0.8742] | [-0.0020, +0.0039] no gain shown |
| k2 | WSCDS of lr, xgb | 0.8699 | 0.8699 | [0.8647, 0.8758] | [+0.0002, +0.0052] beat the best single model |
| k3 | WSCDS of lr, svm, xgb | 0.8665 | 0.8672 | [0.8621, 0.8731] | [-0.0025, +0.0025] no gain shown |
| k4 | WSCDS of lr, knn, svm, xgb | 0.8631 | 0.8651 | [0.8597, 0.8709] | [-0.0050, +0.0009] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8482 | 0.8482 | 0.8482 | 0.8482 | yes | A | 6.9 |
| nearest neighbours | neighbours | 0.8419 | 0.8419 | 0.8390 | 0.8390 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.8519 | 0.8519 | 0.8517 | 0.8517 | yes | C | 36.9 |
| XGBoost | boosted trees | 0.8682 | 0.8682 | 0.8673 | 0.8673 | yes | D | 4.7 |
| neural network (MLP) | neural network | 0.8537 | 0.8537 | 0.8524 | 0.8524 | yes |  | 6.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb | xgb (ASC): 0.9255 | ARC of svm+xgb: 0.9229 | [-0.0036, -0.0016] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.0417 | WSCDS | +0.0016 |
| AD | lr, xgb | 0.0349 | WSCDS | +0.0025 |
| BD | knn, xgb | 0.0307 | WSCDS | -0.0025 |
| BC | knn, svm | 0.0256 | WRCDS | +0.0001 |
| AB | lr, knn | 0.0217 | WRCDS | +0.0008 |
| AC | lr, svm | 0.0074 | WRCP | -0.0021 |

## Notes

- Our naive Bayes is Gaussian on scaled inputs; MLC++'s discretised the numbers first.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

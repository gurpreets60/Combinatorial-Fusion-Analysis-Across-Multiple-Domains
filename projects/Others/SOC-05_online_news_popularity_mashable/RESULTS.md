# SOC-05: Online news popularity (Mashable)

Run 2026-12-13 07:47 (0.96 min). 39,644 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Fernandes K., Vinagre P., Cortez P. (2015). A proactive intelligent decision support system for predicting the popularity of online news. Progress in Artificial Intelligence (EPIA 2015), Lecture Notes in Computer Science 9273, 535-546

## What was done, in order

1. **Split.** Time-ordered: the oldest 80% of articles for training, the newest 20% for testing: 31,715 training items and 7,929 test items (58 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5473; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.6717, test **0.6713**.
- CFA's choice (chosen on training): **ASC of BC** (SVM (RBF kernel), XGBoost): training 0.6738, test **0.6721**.
- No skill on the test part (the training class shares): 0.4789.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0049, +0.0064]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6715 (XGBoost), best combination 0.6776 (WSCDS of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb, test 0.6721; difference [-0.0049, +0.0064]: no gain shown.

On the test part, 16 of 66 combinations score better than the best single model, and 38 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 11 | 2 of 11 |
| Diversity strength | 7 of 11 | 0 of 11 |
| Performance | 2 of 11 | 2 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Fernandes et al. 2015 (as summarised in the data set's notes): random forest, rolling windows, accuracy | 0.67 |
| ... AUC | 0.73 |
| Reproduced here: our random forest, rolling windows (fit on the 10,000 articles before each block of 1,000, over the newest 20%) | accuracy 0.6701 (sd 0.0000), AUC 0.7316 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.6713 |
| Ours: CFA's choice, chosen on training (test part) | 0.6721 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.6717 | 0.6713 | [0.6614, 0.6814] | - |
| cfa | ASC of svm, xgb | 0.6738 | 0.6721 | [0.6621, 0.6827] | [-0.0049, +0.0064] no gain shown |
| type:ASC | ASC of svm, xgb | 0.6738 | 0.6721 | [0.6621, 0.6827] | [-0.0049, +0.0064] no gain shown |
| type:ARC | ARC of svm, xgb | 0.6735 | 0.6705 | [0.6606, 0.6809] | [-0.0072, +0.0052] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.6736 | 0.6731 | [0.6630, 0.6832] | [-0.0030, +0.0064] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.6720 | 0.6688 | [0.6586, 0.6794] | [-0.0095, +0.0044] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.6738 | 0.6710 | [0.6609, 0.6817] | [-0.0061, +0.0056] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.6735 | 0.6705 | [0.6605, 0.6810] | [-0.0073, +0.0052] no gain shown |
| k2 | ASC of svm, xgb | 0.6738 | 0.6721 | [0.6621, 0.6827] | [-0.0049, +0.0064] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.6734 | 0.6739 | [0.6641, 0.6843] | [-0.0034, +0.0082] no gain shown |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.6724 | 0.6725 | [0.6626, 0.6829] | [-0.0052, +0.0077] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6545 | 0.6545 | 0.6571 | 0.6571 | yes | A | 3.8 |
| nearest neighbours | neighbours | 0.6362 | 0.6362 | 0.6256 | 0.6256 | yes |  | 0.4 |
| SVM (RBF kernel) | kernel | 0.6633 | 0.6633 | 0.6595 | 0.6595 | yes | B | 37.3 |
| XGBoost | boosted trees | 0.6717 | 0.6717 | 0.6713 | 0.6715 | yes | C | 6.1 |
| neural network (MLP) | neural network | 0.6625 | 0.6625 | 0.6640 | 0.6640 | yes | D | 6.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, svm, xgb, mlp | xgb (ASC): 0.7348 | WSCDS of xgb+mlp: 0.7373 | [+0.0005, +0.0046] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, xgb | 0.0562 | WSCDS | +0.0063 |
| BC | svm, xgb | 0.0432 | ASC | +0.0008 |
| CD | xgb, mlp | 0.0355 | WSCDS | +0.0030 |
| AD | lr, mlp | 0.0258 | WRCDS | +0.0008 |
| AB | lr, svm | 0.0174 | WRCDS | +0.0019 |
| BD | svm, mlp | 0.0127 | ARC | +0.0009 |

## Notes

- Time-ordered split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

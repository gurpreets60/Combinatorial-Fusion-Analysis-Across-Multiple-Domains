# TXT-09: Newsgroup topic (20 Newsgroups), all inputs pooled (five models)

Run 2026-12-16 17:09 (5.18 min). 18,846 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lang K. (1995). NewsWeeder: learning to filter netnews. Machine Learning Proceedings 1995, 331-339

## What was done, in order

1. **Split.** The collection's own split by date: 11,314 earlier posts choose, 7,532 later posts test: 11,314 training items and 7,532 test items (613 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0530; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.7149, test **0.6364**.
- CFA's choice (chosen on training): **ASC of BCDE** (nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.7246, test **0.6680**.
- No skill on the test part (the training class shares): 0.0530.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0247, +0.0388]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6525 (neural network (MLP)), best combination 0.6710 (ASC of CDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of knn+svm+xgb+mlp, test 0.6680; difference [+0.0247, +0.0388]: beat the best single model.

On the test part, 72 of 156 combinations score better than the best single model, and 58 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 15 of 26 | 11 of 26 |
| Diversity strength | 11 of 26 | 11 of 26 |
| Performance | 16 of 26 | 8 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.7149 | 0.6364 | [0.6257, 0.6475] | - |
| cfa | ASC of knn, svm, xgb, mlp | 0.7246 | 0.6680 | [0.6575, 0.6790] | [+0.0247, +0.0388] beat the best single model |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.7246 | 0.6680 | [0.6575, 0.6790] | [+0.0247, +0.0388] beat the best single model |
| type:ARC | ARC of svm, xgb, mlp | 0.7214 | 0.6581 | [0.6475, 0.6691] | [+0.0159, +0.0276] beat the best single model |
| type:WSCDS | WSCDS of knn, svm, xgb, mlp | 0.7240 | 0.6613 | [0.6508, 0.6726] | [+0.0181, +0.0321] beat the best single model |
| type:WRCDS | WRCDS of lr, svm, xgb, mlp | 0.7227 | 0.6633 | [0.6519, 0.6746] | [+0.0202, +0.0336] beat the best single model |
| type:WSCP | WSCP of knn, svm, xgb, mlp | 0.7228 | 0.6706 | [0.6598, 0.6814] | [+0.0275, +0.0417] beat the best single model |
| type:WRCP | WRCP of svm, xgb, mlp | 0.7217 | 0.6592 | [0.6483, 0.6703] | [+0.0169, +0.0289] beat the best single model |
| k2 | WSCP of svm, mlp | 0.7183 | 0.6577 | [0.6467, 0.6685] | [+0.0142, +0.0284] beat the best single model |
| k3 | WSCDS of svm, xgb, mlp | 0.7231 | 0.6703 | [0.6596, 0.6815] | [+0.0270, +0.0413] beat the best single model |
| k4 | ASC of knn, svm, xgb, mlp | 0.7246 | 0.6680 | [0.6575, 0.6790] | [+0.0247, +0.0388] beat the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7195 | 0.6564 | [0.6456, 0.6672] | [+0.0126, +0.0278] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6376 | 0.6376 | 0.5951 | 0.5951 | yes | A | 311.0 |
| nearest neighbours | neighbours | 0.2462 | 0.2462 | 0.1221 | 0.1221 | yes | B | 1.0 |
| SVM (RBF kernel) | kernel | 0.7149 | 0.7149 | 0.6364 | 0.6364 | yes | C | 528.9 |
| XGBoost | boosted trees | 0.6891 | 0.6891 | 0.6365 | 0.6365 | yes | D | 301.2 |
| neural network (MLP) | neural network | 0.7022 | 0.7022 | 0.6525 | 0.6525 | yes | E | 3.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | svm (ASC): 0.6167 | ASC of knn+svm+xgb+mlp: 0.6531 | [+0.0290, +0.0440] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.7887 | WSCDS | +0.0023 |
| BD | knn, xgb | 0.6398 | WSCP | +0.0016 |
| BE | knn, mlp | 0.6322 | WSCP | +0.0004 |
| BC | knn, svm | 0.5469 | WSCP | -0.0203 |
| AC | lr, svm | 0.3012 | WRCDS | +0.0040 |
| CE | svm, mlp | 0.2960 | WSCP | +0.0052 |
| CD | svm, xgb | 0.2945 | WSCP | +0.0141 |
| AE | lr, mlp | 0.2436 | WRCDS | -0.0092 |
| AD | lr, xgb | 0.2329 | WRCDS | +0.0093 |
| DE | xgb, mlp | 0.0132 | WSCP | +0.0158 |

## Notes

- Lang's paper introduced this collection but measures a different task (filtering one reader's interesting articles, reported as precision in the top 10%), not 20-way topic accuracy, so there is no number of his to beat: ours is the first predictive number here.
- Headers, signatures and quoted replies are removed. With them, the group name and the sender's address make the task nearly trivial and published accuracies are much higher; the harder version is used here, as scikit-learn's own documentation recommends.
- Both TF-IDF vocabularies and both latent spaces are fitted on the 11,314 training posts only and applied unchanged to the test posts, so nothing about the test part shapes the representation. This is why a project on text needs an official split: with random splits repeated eleven times the representation would have to be built once over all the posts, and the test posts would have helped to choose the vocabulary.
- A post with nothing left after the removal (a few hundred are only a quoted reply) becomes an all-zero row; they are kept, since dropping them would change the official test set.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

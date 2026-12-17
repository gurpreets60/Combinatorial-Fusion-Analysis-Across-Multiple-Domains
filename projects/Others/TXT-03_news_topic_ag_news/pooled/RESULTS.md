# TXT-03: News topic (AG News), all inputs pooled (five models)

Run 2026-12-16 17:30 (7.07 min). 127,600 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zhang X., Zhao J., LeCun Y. (2015). Character-level convolutional networks for text classification. NIPS 2015, 649-657 (arXiv:1509.01626), Table 4

## What was done, in order

1. **Split.** The collection's own split: 120,000 articles choose, 7,600 test (1,900 of each class): 120,000 training items and 7,600 test items (912 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2500; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9080, test **0.9061**.
- CFA's choice (chosen on training): **WSCP of BDE** (nearest neighbours, XGBoost, neural network (MLP)): training 0.9150, test **0.9125**.
- No skill on the test part (the training class shares): 0.2500.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0029, +0.0101]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9061 (neural network (MLP)), best combination 0.9125 (WSCP of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb+mlp, test 0.9125; difference [+0.0029, +0.0101]: beat the best single model.

On the test part, 37 of 156 combinations score better than the best single model, and 63 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 26 | 1 of 26 |
| Diversity strength | 9 of 26 | 3 of 26 |
| Performance | 12 of 26 | 1 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Zhang et al. 2015, word n-grams with TF-IDF (their best model on AG News), accuracy | 0.9236 |
| Zhang et al. 2015, word n-grams without TF-IDF | 0.9204 |
| Zhang et al. 2015, their best character network (large, lookup table) | 0.9145 |
| Zhang et al. 2015, large word2vec convolutional network | 0.9008 |
| Zhang et al. 2015, bag of words with TF-IDF | 0.8964 |
| Zhang et al. 2015, LSTM | 0.8606 |
| Zhang et al. 2015, large character convolutional network (the paper's own method) | 0.8718 |
| Ours: best single, chosen on training (test part) | 0.9061 |
| Ours: CFA's choice, chosen on training (test part) | 0.9125 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9080 | 0.9061 | [0.8993, 0.9129] | - |
| cfa | WSCP of knn, xgb, mlp | 0.9150 | 0.9125 | [0.9062, 0.9187] | [+0.0029, +0.0101] beat the best single model |
| type:ASC | ASC of knn, xgb, mlp | 0.9150 | 0.9116 | [0.9050, 0.9176] | [+0.0021, +0.0093] beat the best single model |
| type:ARC | ARC of lr, knn, xgb, mlp | 0.9105 | 0.9070 | [0.9005, 0.9130] | [-0.0026, +0.0047] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9137 | 0.9118 | [0.9054, 0.9182] | [+0.0029, +0.0087] beat the best single model |
| type:WRCDS | WRCDS of knn, xgb, mlp | 0.9120 | 0.9086 | [0.9020, 0.9150] | [-0.0011, +0.0062] no gain shown |
| type:WSCP | WSCP of knn, xgb, mlp | 0.9150 | 0.9125 | [0.9062, 0.9187] | [+0.0029, +0.0101] beat the best single model |
| type:WRCP | WRCP of lr, xgb, mlp | 0.9102 | 0.9062 | [0.8997, 0.9124] | [-0.0033, +0.0038] no gain shown |
| k2 | ASC of xgb, mlp | 0.9143 | 0.9113 | [0.9049, 0.9176] | [+0.0021, +0.0086] beat the best single model |
| k3 | WSCP of knn, xgb, mlp | 0.9150 | 0.9125 | [0.9062, 0.9187] | [+0.0029, +0.0101] beat the best single model |
| k4 | ASC of lr, knn, xgb, mlp | 0.9138 | 0.9099 | [0.9036, 0.9162] | [+0.0001, +0.0075] beat the best single model |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9123 | 0.9076 | [0.9009, 0.9138] | [-0.0024, +0.0057] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8980 | 0.8980 | 0.8962 | 0.8962 | yes | A | 35.2 |
| nearest neighbours | neighbours | 0.8154 | 0.8154 | 0.8205 | 0.8205 | yes | B | 5.2 |
| SVM (RBF kernel) | kernel | 0.8912 | 0.8912 | 0.8880 | 0.8880 | yes | C | 86.6 |
| XGBoost | boosted trees | 0.9047 | 0.9047 | 0.9017 | 0.9017 | yes | D | 237.1 |
| neural network (MLP) | neural network | 0.9080 | 0.9080 | 0.9061 | 0.9061 | yes | E | 14.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9059 | WSCP of knn+xgb+mlp: 0.9123 | [+0.0029, +0.0101] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.3076 | WSCP | +0.0007 |
| BD | knn, xgb | 0.2633 | WSCP | +0.0004 |
| AB | lr, knn | 0.2591 | WSCP | +0.0017 |
| CE | svm, mlp | 0.1891 | WSCP | -0.0007 |
| CD | svm, xgb | 0.1442 | WSCP | -0.0007 |
| AC | lr, svm | 0.1410 | WSCP | +0.0014 |
| BC | knn, svm | 0.1238 | WSCP | +0.0018 |
| AE | lr, mlp | 0.0546 | WSCDS | +0.0003 |
| DE | xgb, mlp | 0.0486 | ASC | +0.0053 |
| AD | lr, xgb | 0.0099 | WSCP | +0.0039 |

## Notes

- The paper's own character networks are beaten on AG News by a plain bag of word n-grams with TF-IDF (7.64% error against 8.55% for their best network and 12.82% for the large character network): on 120,000 short news items the classical representation wins, which is why the n-gram view is one of the four here.
- The paper reports test error; it is turned into accuracy above by subtracting from one, so that every number in this report reads the same way.
- All three vocabularies and all three latent spaces are fitted on the 120,000 choosing articles only and applied unchanged to the 7,600 test articles.
- Each item is the title and description joined, as in the paper; the HTML escapes the collection carries (&#39; and \\ for a line break) are left as they are, and the apostrophe count in the surface view picks some of them up.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# TXT-07: Hate speech vs offensive language, all inputs pooled (five models)

Run 2026-12-16 15:54 (112.42 min). 24,783 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Davidson T., Warmsley D., Macy M., Weber I. (2017). Automated hate speech detection and the problem of offensive language. ICWSM 2017, 512-515 (arXiv:1703.04009)

## What was done, in order

1. **Split.** One stratified 80/20 split fixed before the representations are built (19,826 tweets choose, 4,957 test), so the vocabulary never sees a test tweet: 19,826 training items and 4,957 test items (612 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.6759; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.8889, test **0.8910**.
- CFA's choice (chosen on training): **WSCDS of AE** (logistic regression, neural network (MLP)): training 0.8900, test **0.8891**.
- No skill on the test part (the training class shares): 0.6757.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0061, +0.0023]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8910 (logistic regression), best combination 0.8914 (WRCDS of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+mlp, test 0.8891; difference [-0.0061, +0.0023]: no gain shown.

On the test part, 2 of 156 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 2 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Davidson et al. 2017, their logistic regression on TF-IDF, part-of-speech n-grams, readability and sentiment features, overall precision | 0.91 |
| ... overall recall | 0.9 |
| ... overall F1 | 0.9 |
| ... precision for the hate class alone | 0.44 |
| ... recall for the hate class alone | 0.61 |
| Ours: best single, chosen on training (test part) | 0.8910 |
| Ours: CFA's choice, chosen on training (test part) | 0.8891 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8889 | 0.8910 | [0.8813, 0.8998] | - |
| cfa | WSCDS of lr, mlp | 0.8900 | 0.8891 | [0.8786, 0.8984] | [-0.0061, +0.0023] no gain shown |
| type:ASC | ASC of lr, mlp | 0.8898 | 0.8891 | [0.8786, 0.8984] | [-0.0061, +0.0023] no gain shown |
| type:ARC | ARC of lr, xgb, mlp | 0.8891 | 0.8900 | [0.8795, 0.8990] | [-0.0052, +0.0030] no gain shown |
| type:WSCDS | WSCDS of lr, mlp | 0.8900 | 0.8891 | [0.8786, 0.8984] | [-0.0061, +0.0023] no gain shown |
| type:WRCDS | WRCDS of lr, knn | 0.8889 | 0.8910 | [0.8813, 0.8998] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of lr, mlp | 0.8899 | 0.8891 | [0.8786, 0.8984] | [-0.0061, +0.0023] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.8882 | 0.8908 | [0.8805, 0.8999] | [-0.0043, +0.0040] no gain shown |
| k2 | WSCDS of lr, mlp | 0.8900 | 0.8891 | [0.8786, 0.8984] | [-0.0061, +0.0023] no gain shown |
| k3 | WSCP of lr, xgb, mlp | 0.8894 | 0.8889 | [0.8786, 0.8981] | [-0.0068, +0.0025] no gain shown |
| k4 | WRCDS of lr, knn, xgb, mlp | 0.8878 | 0.8901 | [0.8797, 0.8990] | [-0.0049, +0.0032] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8814 | 0.8836 | [0.8725, 0.8934] | [-0.0128, -0.0016] worse than the best single model |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8889 | 0.8889 | 0.8910 | 0.8910 | yes | A | 273.1 |
| nearest neighbours | neighbours | 0.8140 | 0.8140 | 0.8169 | 0.8169 | yes | B | 1.6 |
| SVM (RBF kernel) | kernel | 0.8338 | 0.8338 | 0.8451 | 0.8451 | yes | C | 324.1 |
| XGBoost | boosted trees | 0.8774 | 0.8774 | 0.8772 | 0.8772 | yes | D | 6120.0 |
| neural network (MLP) | neural network | 0.8790 | 0.8790 | 0.8876 | 0.8876 | yes | E | 5.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | lr (ASC): 0.6993 | ARC of lr+mlp: 0.7065 | [-0.0042, +0.0195] no gain shown |
| accuracy | lr, knn, svm, xgb, mlp | lr (ASC): 0.9003 | ASC of lr+xgb: 0.9005 | [-0.0046, +0.0050] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.3266 | WRCDS | -0.0018 |
| AB | lr, knn | 0.2975 | WRCDS | +0.0000 |
| BE | knn, mlp | 0.2811 | WRCDS | +0.0000 |
| CD | svm, xgb | 0.1774 | WRCDS | -0.0004 |
| BC | knn, svm | 0.1573 | WSCP | +0.0016 |
| AC | lr, svm | 0.1469 | WRCDS | +0.0003 |
| CE | svm, mlp | 0.1268 | WRCDS | +0.0008 |
| DE | xgb, mlp | 0.0597 | ASC | -0.0004 |
| AD | lr, xgb | 0.0322 | WSCP | -0.0040 |
| AE | lr, mlp | 0.0310 | WSCDS | -0.0020 |

## Notes

- The paper's numbers come from 5-fold cross-validation over all 24,802 of their labelled tweets (the public file has 24,783); ours come from one 80/20 split, so they are close but not the same set-up. Their overall F1 is the share-weighted F1 used here as the measure.
- Almost 40% of hate-speech tweets were misclassified by the paper's best model: its precision and recall for that class alone were 0.44 and 0.61 while the overall F1 was 0.90, because the offensive class is 77% of the data. Macro F1, which counts the three classes equally, is reported beside the weighted one for that reason.
- The split is drawn here rather than inside the project, so that both TF-IDF vocabularies and both latent spaces could be fitted on the 19,826 training tweets alone. A random split repeated eleven times would have required one representation built over all the tweets, which would have let the test tweets help choose the vocabulary.
- The tweets are quoted verbatim in the data, slurs included; nothing is censored or filtered here, since the character n-grams are precisely what carries the signal the paper is about.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

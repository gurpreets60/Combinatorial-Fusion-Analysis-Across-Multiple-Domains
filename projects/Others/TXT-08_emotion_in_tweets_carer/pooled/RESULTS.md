# TXT-08: Emotion in tweets (CARER), all inputs pooled (five models)

Run 2026-12-16 16:20 (2.7 min). 20,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Saravia E., Liu H.-C.T., Huang Y.-H., Wu J., Chen Y.-S. (2018). CARER: contextualized affect representations for emotion recognition. EMNLP 2018, 3687-3697

## What was done, in order

1. **Split.** The collection's own split: its 16,000 training and 2,000 validation tweets choose, its 2,000 test tweets test: 18,000 training items and 2,000 test items (610 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3370; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7879, test **0.7905**.
- CFA's choice (chosen on training): **WSCDS of ABE** (logistic regression, nearest neighbours, neural network (MLP)): training 0.7967, test **0.7965**.
- No skill on the test part (the training class shares): 0.3475.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0040, +0.0150]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7905 (neural network (MLP)), best combination 0.8000 (WSCP of ACE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+mlp, test 0.7965; difference [-0.0040, +0.0150]: no gain shown.

On the test part, 19 of 156 combinations score better than the best single model, and 30 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 0 of 26 |
| Diversity strength | 6 of 26 | 0 of 26 |
| Performance | 7 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Saravia et al. 2018, CARER (their enriched patterns), accuracy -- on their own data, not this split | 0.81 |
| ... their best comparison model (a word-vector CNN), same data | 0.69 |
| ... DeepMoji and a character CNN, same data | 0.63 |
| Ours: best single, chosen on training (test part) | 0.7905 |
| Ours: CFA's choice, chosen on training (test part) | 0.7965 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7879 | 0.7905 | [0.7720, 0.8065] | - |
| cfa | WSCDS of lr, knn, mlp | 0.7967 | 0.7965 | [0.7785, 0.8135] | [-0.0040, +0.0150] no gain shown |
| type:ASC | ASC of lr, knn, mlp | 0.7965 | 0.7960 | [0.7780, 0.8130] | [-0.0045, +0.0145] no gain shown |
| type:ARC | ARC of lr, mlp | 0.7844 | 0.7870 | [0.7695, 0.8030] | [-0.0125, +0.0055] no gain shown |
| type:WSCDS | WSCDS of lr, knn, mlp | 0.7967 | 0.7965 | [0.7785, 0.8135] | [-0.0040, +0.0150] no gain shown |
| type:WRCDS | WRCDS of lr, knn, mlp | 0.7818 | 0.7765 | [0.7580, 0.7940] | [-0.0260, -0.0025] worse than the best single model |
| type:WSCP | WSCP of lr, knn, mlp | 0.7955 | 0.7970 | [0.7785, 0.8135] | [-0.0030, +0.0155] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.7809 | 0.7815 | [0.7620, 0.7990] | [-0.0205, +0.0020] no gain shown |
| k2 | WSCP of lr, mlp | 0.7922 | 0.7990 | [0.7805, 0.8155] | [-0.0010, +0.0175] no gain shown |
| k3 | WSCDS of lr, knn, mlp | 0.7967 | 0.7965 | [0.7785, 0.8135] | [-0.0040, +0.0150] no gain shown |
| k4 | WSCDS of lr, knn, xgb, mlp | 0.7952 | 0.7980 | [0.7810, 0.8150] | [-0.0025, +0.0175] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7927 | 0.7885 | [0.7705, 0.8060] | [-0.0135, +0.0085] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7719 | 0.7719 | 0.7775 | 0.7775 | yes | A | 343.2 |
| nearest neighbours | neighbours | 0.6473 | 0.6473 | 0.6320 | 0.6320 | yes | B | 1.1 |
| SVM (RBF kernel) | kernel | 0.6773 | 0.6773 | 0.6935 | 0.6935 | yes | C | 537.2 |
| XGBoost | boosted trees | 0.7237 | 0.7237 | 0.7175 | 0.7175 | yes | D | 155.1 |
| neural network (MLP) | neural network | 0.7879 | 0.7879 | 0.7905 | 0.7905 | yes | E | 2.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.7366 | ASC of lr+knn+mlp: 0.7381 | [-0.0156, +0.0186] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.4296 | WSCP | -0.0085 |
| AC | lr, svm | 0.4188 | WSCP | -0.0025 |
| BE | knn, mlp | 0.3834 | WSCP | +0.0015 |
| AB | lr, knn | 0.3722 | WSCDS | +0.0025 |
| CD | svm, xgb | 0.2403 | WSCP | +0.0025 |
| DE | xgb, mlp | 0.2037 | WSCDS | -0.0030 |
| AD | lr, xgb | 0.1924 | WSCP | +0.0045 |
| BD | knn, xgb | 0.1870 | WSCP | -0.0055 |
| BC | knn, svm | 0.0821 | WSCDS | -0.0015 |
| AE | lr, mlp | 0.0120 | WSCP | +0.0085 |

## Notes

- The paper's numbers are quoted for context only and are not a benchmark our test part can be set against: its Table 5 uses Ekman's six emotions (sadness, disgust, anger, joy, surprise, fear) over a collection of more than two million tweets, while this public set is 20,000 tweets with love in place of disgust. The comparison is between its models, not with ours.
- The labels come from the hashtags the writers chose, so they record how a person labelled their own tweet, not an outside judgement of it; the hashtag itself is not in the text.
- Both TF-IDF vocabularies and both latent spaces are fitted on the 18,000 choosing tweets only and applied unchanged to the 2,000 test tweets.
- Class sizes in the whole collection: joy 6,761, sadness 5,797, anger 2,709, fear 2,373, love 1,641, surprise 719. Surprise is the class every model finds hardest.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

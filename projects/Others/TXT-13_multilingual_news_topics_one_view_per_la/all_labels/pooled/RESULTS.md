# TXT-13: Reuters news topic in five languages, plenty of labels, all inputs pooled (five models)

Run 2026-12-16 19:23 (6.13 min). 18,758 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Amini M.R., Usunier N., Goutte C. (2009). Learning from multiple partially observed views - an application to multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36

## What was done, in order

1. **Split.** A stratified split: 15,006 stories choose, 3,752 test: 15,006 training items and 3,752 test items (1500 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2720; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8854, test **0.8814**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.8904, test **0.8838**.
- No skill on the test part (the training class shares): 0.2721.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0029, +0.0075]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8814 (XGBoost), best combination 0.8838 (WSCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.8838; difference [-0.0029, +0.0075]: no gain shown.

On the test part, 12 of 156 combinations score better than the best single model, and 18 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 0 of 26 |
| Diversity strength | 2 of 26 | 1 of 26 |
| Performance | 5 of 26 | 0 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8854 | 0.8814 | [0.8718, 0.8923] | - |
| cfa | WSCDS of xgb, mlp | 0.8904 | 0.8838 | [0.8737, 0.8945] | [-0.0029, +0.0075] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.8902 | 0.8835 | [0.8734, 0.8942] | [-0.0032, +0.0072] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.8853 | 0.8809 | [0.8707, 0.8918] | [-0.0061, +0.0051] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.8904 | 0.8838 | [0.8737, 0.8945] | [-0.0029, +0.0075] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.8850 | 0.8763 | [0.8657, 0.8870] | [-0.0107, +0.0008] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.8902 | 0.8835 | [0.8734, 0.8942] | [-0.0032, +0.0072] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.8833 | 0.8785 | [0.8686, 0.8889] | [-0.0104, +0.0043] no gain shown |
| k2 | WSCDS of xgb, mlp | 0.8904 | 0.8838 | [0.8737, 0.8945] | [-0.0029, +0.0075] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 0.8890 | 0.8819 | [0.8718, 0.8921] | [-0.0056, +0.0059] no gain shown |
| k4 | WSCP of knn, svm, xgb, mlp | 0.8880 | 0.8814 | [0.8710, 0.8923] | [-0.0059, +0.0053] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8866 | 0.8819 | [0.8718, 0.8923] | [-0.0059, +0.0069] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8374 | 0.8374 | 0.8372 | 0.8372 | yes | A | 27.2 |
| nearest neighbours | neighbours | 0.6062 | 0.6062 | 0.5973 | 0.5973 | yes | B | 0.4 |
| SVM (RBF kernel) | kernel | 0.8381 | 0.8381 | 0.8459 | 0.8459 | yes | C | 41.8 |
| XGBoost | boosted trees | 0.8854 | 0.8854 | 0.8814 | 0.8814 | yes | D | 285.8 |
| neural network (MLP) | neural network | 0.8795 | 0.8795 | 0.8737 | 0.8737 | yes | E | 3.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8638 | WSCP of xgb+mlp: 0.8655 | [-0.0046, +0.0079] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.5183 | WSCDS | +0.0051 |
| AC | lr, svm | 0.4810 | WRCDS | -0.0016 |
| BD | knn, xgb | 0.4675 | WSCP | -0.0032 |
| BE | knn, mlp | 0.4319 | WSCP | -0.0008 |
| CD | svm, xgb | 0.4273 | WSCP | -0.0040 |
| CE | svm, mlp | 0.3901 | WSCDS | -0.0029 |
| AE | lr, mlp | 0.1321 | WRCDS | -0.0019 |
| AD | lr, xgb | 0.0816 | WRCDS | -0.0051 |
| BC | knn, svm | 0.0801 | WSCP | -0.0069 |
| DE | xgb, mlp | 0.0521 | WSCDS | +0.0024 |

## Notes

- 18,758 stories written in English, each indexed in five languages after machine translation; the topics are C15 (5,102), CCAT (4,331), E21 (1,234), ECAT (2,055), GCAT (4,829), M11 (1,207).
- Each language's own vocabulary is reduced to a latent space fitted on the training stories only, so the test stories shape neither the vocabulary nor the space.
- The paper's own numbers are not a benchmark for this project: it classifies one topic against the rest, with ten labelled stories per view, and reports accuracies from 0.559 (one language) to 0.860 (majority voting over the five). Its finding is about when the views help: 'when there are enough labeled examples (around 500 for these 3 classes), the artificial views do not provide any additional useful information over the original-language examples'. That is why this project is run twice.
- The translated views are not independent information in the usual sense: they are the same story seen through a translation system. What differs between them is the indexing and the vocabulary of each language.
- This run has the usual training part, the regime in which the paper reports that the translated views add nothing.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

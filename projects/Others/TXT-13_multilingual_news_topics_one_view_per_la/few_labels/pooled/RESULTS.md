# TXT-13: Reuters news topic in five languages, 500 labels, all inputs pooled (five models)

Run 2026-12-16 19:34 (0.44 min). 18,758 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Amini M.R., Usunier N., Goutte C. (2009). Learning from multiple partially observed views - an application to multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36

## What was done, in order

1. **Split.** A stratified split with few labels: 500 stories choose, 18,258 test: 500 training items and 18,258 test items (500 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2720; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.7540, test **0.7708**.
- CFA's choice (chosen on training): **WSCP of BD** (nearest neighbours, XGBoost): training 0.7680, test **0.7647**.
- No skill on the test part (the training class shares): 0.2720.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0083, -0.0040]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7809 (neural network (MLP)), best combination 0.7897 (WRCDS of ADE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb, test 0.7647; difference [-0.0083, -0.0040]: worse than the best single model.

On the test part, 43 of 156 combinations score better than the best single model, and 30 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 10 of 26 | 5 of 26 |
| Diversity strength | 6 of 26 | 7 of 26 |
| Performance | 10 of 26 | 5 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7540 | 0.7708 | [0.7648, 0.7768] | - |
| cfa | WSCP of knn, xgb | 0.7680 | 0.7647 | [0.7585, 0.7709] | [-0.0083, -0.0040] worse than the best single model |
| type:ASC | ASC of knn, xgb, mlp | 0.7640 | 0.7769 | [0.7711, 0.7828] | [+0.0028, +0.0089] beat the best single model |
| type:ARC | ARC of lr, knn, svm, xgb, mlp | 0.7580 | 0.7467 | [0.7409, 0.7530] | [-0.0286, -0.0199] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.7640 | 0.7863 | [0.7805, 0.7922] | [+0.0125, +0.0183] beat the best single model |
| type:WRCDS | WRCDS of lr, knn, svm, xgb, mlp | 0.7660 | 0.7759 | [0.7702, 0.7819] | [+0.0014, +0.0088] beat the best single model |
| type:WSCP | WSCP of knn, xgb | 0.7680 | 0.7647 | [0.7585, 0.7709] | [-0.0083, -0.0040] worse than the best single model |
| type:WRCP | WRCP of lr, knn, svm, xgb, mlp | 0.7560 | 0.7362 | [0.7302, 0.7428] | [-0.0394, -0.0298] worse than the best single model |
| k2 | WSCP of knn, xgb | 0.7680 | 0.7647 | [0.7585, 0.7709] | [-0.0083, -0.0040] worse than the best single model |
| k3 | WSCP of knn, xgb, mlp | 0.7660 | 0.7784 | [0.7725, 0.7843] | [+0.0045, +0.0103] beat the best single model |
| k4 | ASC of lr, knn, svm, xgb | 0.7600 | 0.7674 | [0.7613, 0.7734] | [-0.0073, +0.0004] no gain shown |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.7660 | 0.7759 | [0.7702, 0.7819] | [+0.0014, +0.0088] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7060 | 0.7060 | 0.7765 | 0.7765 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.5340 | 0.5340 | 0.5243 | 0.5243 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6940 | 0.6940 | 0.5222 | 0.5222 | yes | C | 1.6 |
| XGBoost | boosted trees | 0.7540 | 0.7540 | 0.7708 | 0.7708 | yes | D | 22.3 |
| neural network (MLP) | neural network | 0.6940 | 0.6940 | 0.7809 | 0.7809 | yes | E | 0.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7218 | WSCP of knn+xgb: 0.7147 | [-0.0099, -0.0043] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.6238 | WSCDS | +0.0076 |
| AB | lr, knn | 0.5312 | WSCP | -0.0063 |
| BD | knn, xgb | 0.4770 | WSCP | -0.0062 |
| CE | svm, mlp | 0.4121 | WRCDS | -0.0524 |
| BE | knn, mlp | 0.3259 | ASC | -0.0312 |
| CD | svm, xgb | 0.2605 | WRCDS | -0.0413 |
| AE | lr, mlp | 0.2477 | WSCDS | +0.0022 |
| AC | lr, svm | 0.2389 | WRCDS | -0.0505 |
| DE | xgb, mlp | 0.1851 | WSCDS | +0.0054 |
| AD | lr, xgb | 0.0752 | WRCDS | +0.0016 |

## Notes

- 18,758 stories written in English, each indexed in five languages after machine translation; the topics are C15 (5,102), CCAT (4,331), E21 (1,234), ECAT (2,055), GCAT (4,829), M11 (1,207).
- Each language's own vocabulary is reduced to a latent space fitted on the training stories only, so the test stories shape neither the vocabulary nor the space.
- The paper's own numbers are not a benchmark for this project: it classifies one topic against the rest, with ten labelled stories per view, and reports accuracies from 0.559 (one language) to 0.860 (majority voting over the five). Its finding is about when the views help: 'when there are enough labeled examples (around 500 for these 3 classes), the artificial views do not provide any additional useful information over the original-language examples'. That is why this project is run twice.
- The translated views are not independent information in the usual sense: they are the same story seen through a translation system. What differs between them is the indexing and the vocabulary of each language.
- This run keeps only 500 labelled stories, the number at which the paper says the views stop helping, so it sits at the crossover the paper describes.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

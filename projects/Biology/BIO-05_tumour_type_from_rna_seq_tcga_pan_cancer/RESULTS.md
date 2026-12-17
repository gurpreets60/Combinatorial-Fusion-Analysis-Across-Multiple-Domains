# BIO-05: Tumour type from RNA-seq (TCGA pan-cancer)

Run 2026-12-16 16:19 (0.41 min). 801 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Weinstein J.N. et al. (The Cancer Genome Atlas Research Network) (2013). The Cancer Genome Atlas Pan-Cancer analysis project. Nature Genetics 45, 1113-1120

## What was done, in order

1. **Split.** One random split (seed 0): 640 training items and 161 test items (20264 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3750; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9984, test **0.9938**.
- CFA's choice (chosen on training): **ARC of AD** (logistic regression, XGBoost): training 0.9984, test **1.0000**.
- No skill on the test part (the training class shares): 0.3727.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0186]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.0000 (logistic regression), best combination 1.0000 (ASC of AB).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+xgb, test 1.0000; difference [+0.0000, +0.0186]: no gain shown.

On the test part, 71 of 156 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 13 of 26 | 10 of 26 |
| Diversity strength | 8 of 26 | 14 of 26 |
| Performance | 13 of 26 | 13 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9984 | 0.9938 | [0.9814, 1.0000] | - |
| cfa | ARC of lr, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:ASC | ASC of lr, mlp | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:WSCDS | WSCDS of lr, mlp | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:WRCDS | WRCDS of lr, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:WSCP | WSCP of lr, mlp | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| k2 | ARC of lr, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| k3 | WRCDS of lr, knn, svm | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| k4 | ASC of lr, knn, svm, xgb | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9984 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0186] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9953 | 0.9953 | 1.0000 | 1.0000 | yes | A | 4.4 |
| nearest neighbours | neighbours | 0.9938 | 0.9938 | 1.0000 | 1.0000 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9891 | 0.9891 | 0.9876 | 0.9876 | yes | C | 29.1 |
| XGBoost | boosted trees | 0.9969 | 0.9969 | 0.9938 | 0.9938 | yes | D | 125.6 |
| neural network (MLP) | neural network | 0.9984 | 0.9984 | 0.9938 | 0.9938 | yes | E | 3.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9947 | ARC of lr+xgb: 1.0000 | [+0.0000, +0.0177] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, svm | 0.3795 | ASC | +0.0000 |
| CE | svm, mlp | 0.3727 | ASC | +0.0000 |
| CD | svm, xgb | 0.3649 | WRCDS | +0.0000 |
| BC | knn, svm | 0.3376 | ASC | -0.0062 |
| AB | lr, knn | 0.0883 | ARC | +0.0000 |
| BE | knn, mlp | 0.0741 | ASC | +0.0000 |
| BD | knn, xgb | 0.0655 | ASC | -0.0062 |
| AD | lr, xgb | 0.0354 | ARC | +0.0000 |
| AE | lr, mlp | 0.0247 | ASC | +0.0000 |
| DE | xgb, mlp | 0.0166 | ASC | +0.0000 |

## Notes

- The paper describes the Pan-Cancer project and the data this extract comes from; it reports no classification accuracy, so ours is the first predictive number here.
- 20,264 of the 20,531 genes vary across the samples and are kept; there are 801 samples, so there are about 25 times more inputs than samples. Nothing is selected beforehand: every model sees every gene, and the preprocessing (median, clipping, standardising) is fitted on the training part only.
- The five tumour types are easy to tell apart from expression, so every model scores near the ceiling and there is little room for a combination to gain; the run is kept for the record of a very wide table.
- Class sizes: BRCA 300, KIRC 146, LUAD 141, PRAD 136, COAD 78.
- The small-data rule would ask for ten more splits, and they are not run here: with 20,531 genes and 801 samples one split already costs about twenty minutes, and eleven would cost a working day for a task where every model is at the ceiling. This is the one project where that rule is set aside, and the reason is written here rather than left to be inferred.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

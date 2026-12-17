# TRN-04: Air-pressure system failures (Scania trucks)

Run 2026-12-13 06:53 (1.41 min). 76,000 rows. Measure: cost per truck (10 a false alarm, 500 a missed failure; IDA 2016 challenge) (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Gondek C., Hafner D., Sampson O.R. (2016). Prediction of failures in the air pressure system of Scania trucks using a random forest and feature engineering. Advances in Intelligent Data Analysis XV (IDA 2016), Lecture Notes in Computer Science 9897, 398-402

## What was done, in order

1. **Split.** The challenge's official split (60,000 training trucks, 16,000 test trucks): 60,000 training items and 16,000 test items (170 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of cost per truck (10 a false alarm, 500 a missed failure; IDA 2016 challenge): 8.3333; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.5510, test **0.6019**.
- CFA's choice (chosen on training): **WRCDS of BD** (nearest neighbours, XGBoost): training 0.5373, test **0.6181**.
- No skill on the test part (the training class shares): 11.7188.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0231, -0.0100]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6019 (XGBoost), best combination 0.5600 (ARC of CDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of knn+xgb, test 0.6181; difference [-0.0231, -0.0100]: worse than the best single model.

On the test part, 8 of 156 combinations score better than the best single model, and 52 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 3 of 26 |
| Diversity strength | 0 of 26 | 2 of 26 |
| Performance | 0 of 26 | 3 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Gondek et al. 2016 and the challenge's ranking: total cost on these 16,000 test trucks; the numbers could not be checked here | not checked |
| for scale, on the test part: calling no truck faulty costs (per truck) | 11.7188 (total 187,500) |
| ... calling every truck faulty costs (per truck) | 9.7656 (total 156,250) |
| Ours: best single, chosen on training (test part) | 0.6019 |
| Ours: CFA's choice, chosen on training (test part) | 0.6181 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.5510 | 0.6019 | [0.3968, 0.8320] | - |
| cfa | WRCDS of knn, xgb | 0.5373 | 0.6181 | [0.4131, 0.8481] | [-0.0231, -0.0100] worse than the best single model |
| type:ASC | ASC of lr, xgb, mlp | 0.5763 | 0.7006 | [0.4837, 0.9396] | [-0.2588, +0.0456] no gain shown |
| type:ARC | ARC of knn, xgb | 0.5382 | 0.6188 | [0.4137, 0.8482] | [-0.0231, -0.0106] worse than the best single model |
| type:WSCDS | WSCDS of lr, xgb, mlp | 0.5783 | 0.6919 | [0.4750, 0.9284] | [-0.2494, +0.0563] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.5373 | 0.6181 | [0.4131, 0.8481] | [-0.0231, -0.0100] worse than the best single model |
| type:WSCP | WSCP of lr, knn, xgb, mlp | 0.5725 | 0.7594 | [0.5256, 0.9969] | [-0.3100, -0.0118] worse than the best single model |
| type:WRCP | WRCP of knn, xgb | 0.5465 | 0.6256 | [0.4193, 0.8569] | [-0.0312, -0.0169] worse than the best single model |
| k2 | WRCDS of knn, xgb | 0.5373 | 0.6181 | [0.4131, 0.8481] | [-0.0231, -0.0100] worse than the best single model |
| k3 | WSCP of lr, xgb, mlp | 0.5748 | 0.7212 | [0.4975, 0.9577] | [-0.2575, +0.0188] no gain shown |
| k4 | WSCP of lr, knn, xgb, mlp | 0.5725 | 0.7594 | [0.5256, 0.9969] | [-0.3100, -0.0118] worse than the best single model |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.6780 | 0.6388 | [0.4625, 0.8620] | [-0.2007, +0.1450] no gain shown |

## Every model

Training = out-of-fold cost per truck (10 a false alarm, 500 a missed failure; IDA 2016 challenge); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8587 | 0.8587 | 0.8044 | 0.8044 | yes | A | 14.9 |
| nearest neighbours | neighbours | 0.9377 | 0.9377 | 1.2756 | 1.2750 | yes | B | 1.0 |
| SVM (RBF kernel) | kernel | 0.9723 | 0.9723 | 0.8000 | 0.8000 | yes | C | 30.8 |
| XGBoost | boosted trees | 0.5510 | 0.5510 | 0.6019 | 0.6019 | yes | D | 11.2 |
| neural network (MLP) | neural network | 0.8080 | 0.8080 | 0.8100 | 0.8100 | yes | E | 14.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9955 | WSCDS of lr+xgb+mlp: 0.9960 | [-0.0012, +0.0030] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.0983 | WRCDS | -0.0400 |
| AC | lr, svm | 0.0902 | WRCDS | +0.0613 |
| BC | knn, svm | 0.0884 | ASC | +0.0500 |
| CE | svm, mlp | 0.0875 | WRCDS | +0.1119 |
| BD | knn, xgb | 0.0286 | WRCDS | -0.0162 |
| BE | knn, mlp | 0.0278 | WSCP | -0.1406 |
| AB | lr, knn | 0.0226 | WSCP | -0.0875 |
| DE | xgb, mlp | 0.0178 | WSCP | -0.0900 |
| AD | lr, xgb | 0.0125 | WSCP | -0.0181 |
| AE | lr, mlp | 0.0086 | ASC | +0.0025 |

## Notes

- The cut that turns scores into 'check this truck' is the one with the lowest cost on the training part's out-of-fold scores, for each model and each combination.
- Missing counters (8% of values) get the training median.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

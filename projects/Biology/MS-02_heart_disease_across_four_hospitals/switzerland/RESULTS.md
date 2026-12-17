# MS-02: Heart disease: trained in Cleveland, tested in Zurich and Basel

Run 2026-12-13 07:50 (0.03 min). 426 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Detrano R., Janosi A., Steinbrunn W., Pfisterer M., Schmid J.J., Sandhu S., Guppy K.H., Lee S., Froelicher V. (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. The American Journal of Cardiology 64(5), 304-310

## What was done, in order

1. **Split.** Train on Cleveland (303 patients), test once on Zurich and Basel (123): 303 training items and 123 test items (11 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.8777, test **0.7413**.
- CFA's choice (chosen on training): **WSCP of ABCD** (nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.8606, test **0.7826**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0342, +0.1394]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7913 (SVM (RBF kernel)), best combination 0.8000 (ASC of BC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+mlp, test 0.7511; difference [-0.0185, +0.0427]: no gain shown.

On the test part, 66 of 66 combinations score better than the best single model, and 25 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 11 of 11 |
| Diversity strength | 11 of 11 | 11 of 11 |
| Performance | 11 of 11 | 11 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7413 |
| Ours: CFA's choice, chosen on training (test part) | 0.7826 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8777 | 0.7413 | [0.5542, 0.9127] | - |
| cfa | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7826 | [0.6160, 0.9223] | [-0.0342, +0.1394] no gain shown |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.8605 | 0.7837 | [0.6179, 0.9244] | [-0.0342, +0.1394] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.8591 | 0.7804 | [0.6071, 0.9222] | [-0.0308, +0.1139] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.8588 | 0.7870 | [0.6386, 0.9170] | [-0.0256, +0.1238] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.8603 | 0.7772 | [0.6045, 0.9220] | [-0.0320, +0.1108] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7826 | [0.6160, 0.9223] | [-0.0342, +0.1394] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.8591 | 0.7804 | [0.6071, 0.9222] | [-0.0308, +0.1139] no gain shown |
| k2 | WRCDS of xgb, mlp | 0.8594 | 0.7674 | [0.5779, 0.9215] | [-0.0416, +0.1092] no gain shown |
| k3 | WRCDS of svm, xgb, mlp | 0.8603 | 0.7772 | [0.6045, 0.9220] | [-0.0320, +0.1108] no gain shown |
| k4 | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7826 | [0.6160, 0.9223] | [-0.0342, +0.1394] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8777 | 0.8777 | 0.7413 | 0.7440 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.8463 | 0.8463 | 0.7674 | 0.7652 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.8488 | 0.8488 | 0.7913 | 0.7891 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8329 | 0.8329 | 0.7674 | 0.7701 | yes | C | 0.8 |
| neural network (MLP) | neural network | 0.8551 | 0.8551 | 0.7424 | 0.7446 | yes | D | 0.6 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1756 | WRCDS | -0.0033 |
| AC | knn, xgb | 0.1355 | WRCDS | +0.0076 |
| CD | xgb, mlp | 0.1132 | WRCDS | +0.0000 |
| BD | svm, mlp | 0.0766 | WSCDS | -0.0043 |
| AB | knn, svm | 0.0610 | WSCDS | -0.0098 |
| AD | knn, mlp | 0.0268 | WRCDS | -0.0011 |

## Notes

- Missing values at the other hospitals get Cleveland's median (fitted on Cleveland only).
- Fixed test sets, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

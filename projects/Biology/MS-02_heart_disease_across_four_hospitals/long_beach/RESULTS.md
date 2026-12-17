# MS-02: Heart disease: trained in Cleveland, tested in Long Beach VA

Run 2026-12-13 07:50 (0.03 min). 503 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Detrano R., Janosi A., Steinbrunn W., Pfisterer M., Schmid J.J., Sandhu S., Guppy K.H., Lee S., Froelicher V. (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. The American Journal of Cardiology 64(5), 304-310

## What was done, in order

1. **Split.** Train on Cleveland (303 patients), test once on Long Beach VA (200): 303 training items and 200 test items (11 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **logistic regression** (score form): training 0.8777, test **0.7405**.
- CFA's choice (chosen on training): **WSCP of ABCD** (nearest neighbours, SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.8606, test **0.7309**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0482, +0.0301]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7405 (logistic regression), best combination 0.7335 (WRCDS of BD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+mlp, test 0.7381; difference [-0.0143, +0.0091]: no gain shown.

On the test part, 0 of 66 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 0 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7405 |
| Ours: CFA's choice, chosen on training (test part) | 0.7309 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.8777 | 0.7405 | [0.6564, 0.8146] | - |
| cfa | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7309 | [0.6440, 0.8119] | [-0.0482, +0.0301] no gain shown |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.8605 | 0.7304 | [0.6433, 0.8123] | [-0.0487, +0.0301] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.8591 | 0.7296 | [0.6443, 0.8069] | [-0.0419, +0.0224] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.8588 | 0.7286 | [0.6443, 0.8051] | [-0.0469, +0.0248] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.8603 | 0.7294 | [0.6474, 0.8052] | [-0.0392, +0.0195] no gain shown |
| type:WSCP | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7309 | [0.6440, 0.8119] | [-0.0482, +0.0301] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.8591 | 0.7304 | [0.6452, 0.8072] | [-0.0412, +0.0236] no gain shown |
| k2 | WRCDS of xgb, mlp | 0.8594 | 0.7306 | [0.6490, 0.8046] | [-0.0353, +0.0160] no gain shown |
| k3 | WRCDS of svm, xgb, mlp | 0.8603 | 0.7294 | [0.6474, 0.8052] | [-0.0392, +0.0195] no gain shown |
| k4 | WSCP of knn, svm, xgb, mlp | 0.8606 | 0.7309 | [0.6440, 0.8119] | [-0.0482, +0.0301] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8777 | 0.8777 | 0.7405 | 0.7399 | yes |  | 0.3 |
| nearest neighbours | neighbours | 0.8463 | 0.8463 | 0.6965 | 0.6971 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.8488 | 0.8488 | 0.7331 | 0.7327 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8329 | 0.8329 | 0.7060 | 0.7064 | yes | C | 0.7 |
| neural network (MLP) | neural network | 0.8551 | 0.8551 | 0.7286 | 0.7290 | yes | D | 0.5 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1756 | WRCDS | -0.0075 |
| AC | knn, xgb | 0.1355 | WRCDS | +0.0049 |
| CD | xgb, mlp | 0.1132 | WRCDS | +0.0019 |
| BD | svm, mlp | 0.0766 | WSCDS | -0.0045 |
| AB | knn, svm | 0.0610 | WSCDS | -0.0108 |
| AD | knn, mlp | 0.0268 | WRCDS | -0.0075 |

## Notes

- Missing values at the other hospitals get Cleveland's median (fitted on Cleveland only).
- Fixed test sets, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

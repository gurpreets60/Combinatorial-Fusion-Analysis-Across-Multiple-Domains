# CYB-07: Phishing websites

Run 2026-12-13 04:51 (0.58 min). 11,055 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Mohammad R.M., Thabtah F., McCluskey L. (2014). Intelligent rule-based phishing websites classification. IET Information Security 8(3), 153-160 (accepted manuscript: eprints.hud.ac.uk/id/eprint/17994)

## What was done, in order

1. **Split.** One random split (seed 0): 8,844 training items and 2,211 test items (30 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5570; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 18 of 45; 10 candidates; kept (the best performers of the candidates): A = nearest neighbours, B = SVM (RBF kernel), C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (extra trees) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **extra trees** (score form): training 0.9720, test **0.9765**.
- CFA's choice (chosen on training): **ASC of CDE** (random forest, extra trees, XGBoost): training 0.9727, test **0.9738**.
- No skill on the test part (the training class shares): 0.5568.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0063, +0.0005]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9765 (extra trees), best combination 0.9751 (ARC of CD).

On the test part, 0 of 342 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| Mohammad et al. 2014, C4.5 (best of four rule learners), average error rate over feature groups, on their earlier 2,500 websites | 5.76% (accuracy 94.24%) |
| Mohammad et al. 2014, CBA on their nine chosen features, error rate | 4.75% (accuracy 95.25%) |
| Reproduced here: our decision tree (as C4.5), 10-fold cross-validation, UCI release | accuracy 0.9463 (sd 0.0074) |
| Ours: best single, chosen on training (test part) | 0.9765 |
| Ours: CFA's choice, chosen on training (test part) | 0.9738 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of et | 0.9720 | 0.9765 | [0.9706, 0.9828] | - |
| cfa | ASC of rf, et, xgb | 0.9727 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| type:ASC | ASC of rf, et, xgb | 0.9727 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| type:ARC | ARC of et, xgb | 0.9725 | 0.9742 | [0.9674, 0.9806] | [-0.0054, +0.0005] no gain shown |
| type:WSCDS | WSCDS of rf, et, xgb | 0.9727 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| type:WRCDS | WRCDS of et, xgb | 0.9725 | 0.9742 | [0.9674, 0.9806] | [-0.0054, +0.0005] no gain shown |
| type:WSCP | WSCP of rf, et, xgb | 0.9727 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| type:WRCP | WRCP of et, xgb | 0.9725 | 0.9742 | [0.9674, 0.9806] | [-0.0054, +0.0005] no gain shown |
| k2 | ARC of et, xgb | 0.9725 | 0.9742 | [0.9674, 0.9806] | [-0.0054, +0.0005] no gain shown |
| k3 | ASC of rf, et, xgb | 0.9727 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| k4 | ASC of svm, rf, et, xgb | 0.9726 | 0.9738 | [0.9670, 0.9797] | [-0.0063, +0.0005] no gain shown |
| k5 | ASC of knn, rf, et, xgb, mlp | 0.9722 | 0.9738 | [0.9670, 0.9806] | [-0.0059, +0.0005] no gain shown |
| k6 | WSCP of knn, svm, rf, et, xgb, mlp | 0.9720 | 0.9733 | [0.9665, 0.9797] | [-0.0068, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9282 | 0.9282 | 0.9290 | 0.9290 | yes |  | 0.1 |
| linear discriminant | linear | 0.9227 | 0.9227 | 0.9272 | 0.9272 | yes |  | 0.1 |
| naive Bayes | probabilistic | 0.9074 | 0.9074 | 0.9046 | 0.9046 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.9587 | 0.9587 | 0.9570 | 0.9570 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.9522 | 0.9522 | 0.9521 | 0.9521 | yes | B | 4.0 |
| decision tree | single tree | 0.9440 | 0.9440 | 0.9462 | 0.9462 | yes |  | 0.1 |
| random forest | bagged trees | 0.9709 | 0.9709 | 0.9738 | 0.9738 | yes | C | 5.8 |
| extra trees | bagged trees | 0.9720 | 0.9720 | 0.9765 | 0.9765 | yes | D | 4.6 |
| XGBoost | boosted trees | 0.9688 | 0.9688 | 0.9742 | 0.9738 | yes | E | 1.3 |
| neural network (MLP) | neural network | 0.9595 | 0.9595 | 0.9733 | 0.9733 | yes | F | 16.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | knn, svm, rf, et, xgb, mlp | xgb (ASC): 0.9972 | WSCDS of et+xgb: 0.9977 | [-0.0001, +0.0013] no gain shown |
| F1 | knn, svm, rf, et, xgb, mlp | et (ASC): 0.9735 | ASC of rf+et+xgb: 0.9702 | [-0.0073, +0.0004] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BF | svm, mlp | 0.2924 | ASC | -0.0009 |
| BE | svm, xgb | 0.2872 | WSCP | -0.0032 |
| BD | svm, et | 0.2863 | WSCP | -0.0036 |
| BC | svm, rf | 0.2738 | ASC | -0.0032 |
| AB | knn, svm | 0.2729 | WSCDS | +0.0081 |
| AF | knn, mlp | 0.0520 | ARC | -0.0036 |
| AE | knn, xgb | 0.0412 | ASC | -0.0032 |
| AD | knn, et | 0.0384 | ASC | -0.0050 |
| CF | rf, mlp | 0.0346 | WRCDS | +0.0005 |
| AC | knn, rf | 0.0275 | ASC | -0.0023 |
| DF | et, mlp | 0.0220 | WRCDS | -0.0032 |
| CE | rf, xgb | 0.0206 | ASC | -0.0009 |
| CD | rf, et | 0.0178 | ARC | -0.0014 |
| EF | xgb, mlp | 0.0178 | WRCDS | -0.0005 |
| DE | et, xgb | 0.0066 | ARC | -0.0023 |

## Notes

- The paper's experiments use the authors' first collection of 2,500 websites; the UCI data set (11,055 websites, 30 features) is their later, larger release, so the numbers are close in kind but not the same experiment.
- Which UCI code means phishing: -1 (the data set's documentation: Result -1 = phishing, 1 = legitimate). The answer does not change accuracy or AUC.
- 11,055 rows: one split, no extra splits (the rule is at most 5,000 rows).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

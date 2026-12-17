# TXT-06: Sustainable Development Goal of a text, all inputs pooled (five models)

Run 2026-12-16 16:48 (7.09 min). 17,852 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: OSDG, UNDP IICPSD SDG AI Lab, PPMI (2021). OSDG Community Dataset (OSDG-CD), Zenodo, 10.5281/zenodo.5550238. The lab's own CFA work on this problem: Hsu D.F., LaFleur M.T., Orazbek I. (2022). Improving SDG classification precision using combinatorial fusion. Sensors 22, 1067; Xu J., LaFleur M.L., Schweikert C., Hsu D.F. (2025). Enhancing SDG-text classification with combinatorial fusion analysis and generative AI. IEEE PICom 2025

## What was done, in order

1. **Split.** One stratified 80/20 split fixed before the representations are built, so no vocabulary sees a test paragraph: 14,281 training items and 3,571 test items (912 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1372; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.8537, test **0.8521**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.8721, test **0.8720**.
- No skill on the test part (the training class shares): 0.1372.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0137, +0.0260]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8603 (neural network (MLP)), best combination 0.8740 (WSCP of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.8720; difference [+0.0137, +0.0260]: beat the best single model.

On the test part, 75 of 156 combinations score better than the best single model, and 73 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 18 of 26 | 8 of 26 |
| Diversity strength | 15 of 26 | 10 of 26 |
| Performance | 18 of 26 | 6 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8537 | 0.8521 | [0.8407, 0.8639] | - |
| cfa | WSCP of xgb, mlp | 0.8721 | 0.8720 | [0.8605, 0.8832] | [+0.0137, +0.0260] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.8719 | 0.8720 | [0.8605, 0.8832] | [+0.0137, +0.0260] beat the best single model |
| type:ARC | ARC of lr, xgb, mlp | 0.8643 | 0.8650 | [0.8535, 0.8760] | [+0.0048, +0.0210] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.8718 | 0.8720 | [0.8608, 0.8832] | [+0.0140, +0.0260] beat the best single model |
| type:WRCDS | WRCDS of lr, svm, xgb, mlp | 0.8667 | 0.8636 | [0.8519, 0.8748] | [+0.0042, +0.0196] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.8721 | 0.8720 | [0.8605, 0.8832] | [+0.0137, +0.0260] beat the best single model |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.8634 | 0.8650 | [0.8535, 0.8759] | [+0.0053, +0.0213] beat the best single model |
| k2 | WSCP of xgb, mlp | 0.8721 | 0.8720 | [0.8605, 0.8832] | [+0.0137, +0.0260] beat the best single model |
| k3 | ASC of svm, xgb, mlp | 0.8714 | 0.8726 | [0.8608, 0.8835] | [+0.0143, +0.0266] beat the best single model |
| k4 | WSCP of knn, svm, xgb, mlp | 0.8717 | 0.8726 | [0.8614, 0.8838] | [+0.0143, +0.0272] beat the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8672 | 0.8689 | [0.8580, 0.8799] | [+0.0092, +0.0252] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8131 | 0.8131 | 0.8211 | 0.8211 | yes | A | 23.8 |
| nearest neighbours | neighbours | 0.5496 | 0.5496 | 0.4853 | 0.4853 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8153 | 0.8153 | 0.8339 | 0.8339 | yes | C | 70.9 |
| XGBoost | boosted trees | 0.8537 | 0.8537 | 0.8521 | 0.8521 | yes | D | 321.6 |
| neural network (MLP) | neural network | 0.8522 | 0.8522 | 0.8603 | 0.8603 | yes | E | 2.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.8112 | WSCP of knn+svm+xgb+mlp: 0.8220 | [+0.0010, +0.0202] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, svm | 0.6182 | WRCDS | +0.0076 |
| AB | lr, knn | 0.6098 | WSCDS | +0.0062 |
| CD | svm, xgb | 0.5890 | WSCDS | +0.0050 |
| BD | knn, xgb | 0.5818 | WSCP | +0.0056 |
| CE | svm, mlp | 0.5407 | WSCDS | +0.0045 |
| BE | knn, mlp | 0.5357 | WSCP | -0.0028 |
| AE | lr, mlp | 0.1196 | WRCDS | -0.0090 |
| DE | xgb, mlp | 0.0733 | WSCP | +0.0118 |
| AD | lr, xgb | 0.0483 | WSCP | +0.0059 |
| BC | knn, svm | 0.0449 | WSCP | -0.0675 |

## Notes

- The lab's own CFA papers are on this problem but not on this measure, so no number of theirs is quoted as a benchmark. The 2022 Sensors paper reports precision at k (k = 1, 3, 5, 8) for ranking documents under each goal, not accuracy over the goals; the 2025 PICom paper's abstract states 96.73%, but it is behind a paywall, so which goals, which split and which models that refers to could not be checked. Both are recorded here so the comparison can be made when the set-up is known.
- Of the 32,120 rows in the file, 17,852 are kept by the collection's own acceptance rule (agreement above 0.5 and more positive than negative votes). Each kept paragraph is counted as being about the goal it was shown with.
- The goals are very unevenly represented, so macro F1, which counts every goal the same, is reported beside accuracy. SDG 17 (partnerships) is not in the collection, which is why there are 16 classes and not 17.
- All three vocabularies and all three latent spaces are fitted on the training paragraphs only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

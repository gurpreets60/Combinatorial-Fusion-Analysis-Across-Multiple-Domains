# MED-06: Early readmission of diabetic patients

Run 2026-12-16 13:48 (0.62 min). 69,973 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Strack B., DeShazo J.P., Gennings C., Olmo J.L., Ventura S., Cios K.J., Clore J.N. (2014). Impact of HbA1c measurement on hospital readmission rates: analysis of 70,000 clinical database patient records. BioMed Research International 2014, 781670 (open access)

## What was done, in order

1. **Split.** One random split (seed 0): 55,978 training items and 13,995 test items (46 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.6448, test **0.6555**.
- CFA's choice (chosen on training): **ASC of CD** (SVM (RBF kernel), XGBoost): training 0.6539, test **0.6651**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0043, +0.0146]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6557 (XGBoost), best combination 0.6651 (ASC of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb, test 0.6651; difference [+0.0043, +0.0146]: beat the best single model.

On the test part, 89 of 156 combinations score better than the best single model, and 89 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 15 of 26 | 15 of 26 |
| Diversity strength | 13 of 26 | 16 of 26 |
| Performance | 15 of 26 | 15 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.6448 | 0.6555 | [0.6407, 0.6718] | - |
| cfa | ASC of svm, xgb | 0.6539 | 0.6651 | [0.6493, 0.6812] | [+0.0043, +0.0146] beat the best single model |
| type:ASC | ASC of svm, xgb | 0.6539 | 0.6651 | [0.6493, 0.6812] | [+0.0043, +0.0146] beat the best single model |
| type:ARC | ARC of svm, xgb | 0.6528 | 0.6648 | [0.6487, 0.6803] | [+0.0028, +0.0151] beat the best single model |
| type:WSCDS | WSCDS of svm, xgb | 0.6539 | 0.6651 | [0.6493, 0.6812] | [+0.0044, +0.0145] beat the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.6528 | 0.6647 | [0.6487, 0.6802] | [+0.0027, +0.0151] beat the best single model |
| type:WSCP | WSCP of svm, xgb | 0.6539 | 0.6651 | [0.6493, 0.6812] | [+0.0043, +0.0146] beat the best single model |
| type:WRCP | WRCP of svm, xgb | 0.6528 | 0.6648 | [0.6487, 0.6803] | [+0.0028, +0.0151] beat the best single model |
| k2 | ASC of svm, xgb | 0.6539 | 0.6651 | [0.6493, 0.6812] | [+0.0043, +0.0146] beat the best single model |
| k3 | WSCDS of lr, svm, xgb | 0.6534 | 0.6641 | [0.6485, 0.6799] | [+0.0041, +0.0131] beat the best single model |
| k4 | ASC of lr, svm, xgb, mlp | 0.6521 | 0.6626 | [0.6468, 0.6785] | [+0.0024, +0.0120] beat the best single model |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.6503 | 0.6606 | [0.6455, 0.6763] | [-0.0004, +0.0105] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6433 | 0.6433 | 0.6520 | 0.6520 | yes | A | 6.6 |
| nearest neighbours | neighbours | 0.5651 | 0.5651 | 0.5661 | 0.5661 | yes | B | 0.8 |
| SVM (RBF kernel) | kernel | 0.6448 | 0.6448 | 0.6555 | 0.6555 | yes | C | 9.4 |
| XGBoost | boosted trees | 0.6432 | 0.6432 | 0.6557 | 0.6557 | yes | D | 3.4 |
| neural network (MLP) | neural network | 0.6431 | 0.6431 | 0.6536 | 0.6536 | yes | E | 5.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.1833 | WSCDS of lr+xgb: 0.1853 | [-0.0047, +0.0084] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.0993 | WSCDS | -0.0089 |
| DE | xgb, mlp | 0.0878 | WSCP | +0.0055 |
| AE | lr, mlp | 0.0727 | ARC | +0.0025 |
| BC | knn, svm | 0.0655 | WRCDS | -0.0142 |
| CD | svm, xgb | 0.0526 | ASC | +0.0094 |
| AB | lr, knn | 0.0383 | WRCDS | -0.0096 |
| AC | lr, svm | 0.0380 | WSCP | +0.0005 |
| CE | svm, mlp | 0.0356 | WSCP | +0.0023 |
| BD | knn, xgb | 0.0295 | WRCDS | -0.0152 |
| AD | lr, xgb | 0.0168 | WSCP | +0.0077 |

## Notes

- The paper reports odds ratios from a multinomial logistic model (readmitted early, late or not), not a predictive measure, so there is no number of theirs to beat: ours is the first predictive number on this data. Its finding is that measuring HbA1c is associated with fewer early readmissions, so the A1C result is kept here as a category with 'not measured' as one of its levels (83% of encounters), as in the paper.
- Inclusion: 101,766 encounters in the file; the first encounter of each patient and no death or hospice discharge leaves 69,973 (the paper reports 69,984, 11 more: the set of discharge codes counted as death or hospice is not listed there). Early readmissions: 6,277 (9.0%).
- The three diagnosis columns hold 716 ICD-9 codes; they are grouped into the paper's nine groups (circulatory, respiratory, digestive, diabetes, injury, musculoskeletal, genitourinary, neoplasms, other).
- Age is kept as the middle of its ten-year bracket, so its order is used; the admission type, discharge disposition and admission source are code numbers and are kept as categories.
- Late readmissions (after 30 days, 34% of encounters) count as not readmitted here, as in the paper's early-readmission comparison.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

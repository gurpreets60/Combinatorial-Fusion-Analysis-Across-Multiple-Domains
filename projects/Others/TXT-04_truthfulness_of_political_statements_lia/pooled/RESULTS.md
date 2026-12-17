# TXT-04: Truthfulness of political statements (LIAR), all inputs pooled (five models)

Run 2026-12-16 16:32 (5.02 min). 12,836 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wang W.Y. (2017). "Liar, liar pants on fire": a new benchmark dataset for fake news detection. ACL 2017, 422-426, Table 2

## What was done, in order

1. **Split.** The collection's own split: 10,269 training and 1,284 validation statements choose, 1,283 test statements test: 11,553 training items and 1,283 test items (503 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2052; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.4420, test **0.4716**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.4370, test **0.4692**.
- No skill on the test part (the training class shares): 0.2081.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0171, +0.0125]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.4716 (XGBoost), best combination 0.4692 (WSCP of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.4692; difference [-0.0171, +0.0125]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 19 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang 2017, hybrid CNN on text and all meta-data (the paper's best), test accuracy | 0.274 |
| Wang 2017, CNN on the text alone (best text-only model) | 0.27 |
| Wang 2017, hybrid CNN on text and job title | 0.258 |
| Wang 2017, SVM on the text | 0.255 |
| Wang 2017, logistic regression on the text | 0.247 |
| Wang 2017, bi-directional LSTM on the text | 0.233 |
| Wang 2017, always answering the commonest grade | 0.208 |
| Ours: best single, chosen on training (test part) | 0.4716 |
| Ours: CFA's choice, chosen on training (test part) | 0.4692 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.4420 | 0.4716 | [0.4451, 0.4973] | - |
| cfa | WSCP of xgb, mlp | 0.4370 | 0.4692 | [0.4419, 0.4965] | [-0.0171, +0.0125] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.4324 | 0.4505 | [0.4240, 0.4778] | [-0.0398, -0.0016] worse than the best single model |
| type:ARC | ARC of svm, xgb | 0.3429 | 0.3624 | [0.3352, 0.3920] | [-0.1325, -0.0850] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.4306 | 0.4482 | [0.4224, 0.4747] | [-0.0429, -0.0031] worse than the best single model |
| type:WRCDS | WRCDS of svm, xgb | 0.4127 | 0.4357 | [0.4092, 0.4622] | [-0.0476, -0.0242] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.4370 | 0.4692 | [0.4419, 0.4965] | [-0.0171, +0.0125] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.3070 | 0.3133 | [0.2884, 0.3383] | [-0.1840, -0.1302] worse than the best single model |
| k2 | WSCP of xgb, mlp | 0.4370 | 0.4692 | [0.4419, 0.4965] | [-0.0171, +0.0125] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 0.4266 | 0.4521 | [0.4240, 0.4793] | [-0.0382, -0.0008] worse than the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.4075 | 0.4388 | [0.4123, 0.4653] | [-0.0530, -0.0117] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.3454 | 0.4263 | [0.4014, 0.4536] | [-0.0663, -0.0242] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.2596 | 0.2596 | 0.2650 | 0.2650 | yes | A | 50.9 |
| nearest neighbours | neighbours | 0.2177 | 0.2177 | 0.2128 | 0.2128 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.2604 | 0.2604 | 0.2619 | 0.2619 | yes | C | 161.7 |
| XGBoost | boosted trees | 0.4420 | 0.4420 | 0.4716 | 0.4716 | yes | D | 82.5 |
| neural network (MLP) | neural network | 0.2476 | 0.2476 | 0.2712 | 0.2712 | yes | E | 3.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.4660 | WSCP of xgb+mlp: 0.4614 | [-0.0180, +0.0076] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.6266 | WSCDS | +0.0031 |
| BC | knn, svm | 0.5295 | WSCDS | -0.0156 |
| AC | lr, svm | 0.4816 | ARC | -0.0008 |
| CD | svm, xgb | 0.4804 | WRCDS | -0.0359 |
| DE | xgb, mlp | 0.2631 | WSCP | -0.0023 |
| BD | knn, xgb | 0.1873 | WSCP | -0.0140 |
| AE | lr, mlp | 0.1694 | ASC | +0.0062 |
| AD | lr, xgb | 0.1249 | WSCP | -0.0195 |
| BE | knn, mlp | 0.1058 | WRCP | -0.0179 |
| AB | lr, knn | 0.0742 | WRCDS | -0.0195 |

## Notes

- Every published model on this collection sits between 0.21 and 0.28, so the task is close to the floor: six grades of a short sentence, with no evidence beyond who said it. The paper's gain from adding meta-data to the text is +0.004 (0.270 to 0.274), which is the margin a combination has to improve on.
- The credit-history counts in the file include the statement's own grading, which would hand the answer to any model that reads them. One is subtracted from the matching count here, so the history view holds only the speaker's earlier record. Note that the counts cover five of the six grades: PolitiFact's 'true' has no column, so a speaker's true statements are visible only as the gap between the total and the other grades.
- The statement's own TF-IDF vocabulary and latent space are fitted on the 11,553 choosing statements only.
- The views are the paper's own division of the evidence: text, speaker, record, subject and venue. The pooled design gives the five models all of it at once, which is the usual way to use meta-data.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

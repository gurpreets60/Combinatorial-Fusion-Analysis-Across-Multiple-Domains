# MED-05: Diabetes from a health survey (BRFSS)

Run 2026-12-13 06:23 (1.32 min). 253,680 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Xie Z., Nikolayeva O., Luo J., Li D. (2019). Building risk prediction models for type 2 diabetes using machine learning techniques. Preventing Chronic Disease 16, E130

## What was done, in order

1. **Split.** One random split (seed 0): 202,944 training items and 50,736 test items (21 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel). The best single model (neural network (MLP)) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.8299, test **0.8277**.
- CFA's choice (chosen on training): **ARC of AB** (nearest neighbours, SVM (RBF kernel)): training 0.8189, test **0.8174**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0120, -0.0084]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8277 (neural network (MLP)), best combination 0.8174 (ARC of AB).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of svm+xgb+mlp, test 0.8287; difference [+0.0004, +0.0016]: beat the best single model.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## Beside the paper's numbers

| | Value |
|---|---|
| Xie et al. 2019 (abstract): six models on BRFSS 2014 (138,146 people), AUC from | 0.7182 |
| ... to | 0.7949 |
| Ours: best single, chosen on training (test part) | 0.8277 |
| Ours: CFA's choice, chosen on training (test part) | 0.8174 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.8299 | 0.8277 | [0.8232, 0.8322] | - |
| cfa | ARC of knn, svm | 0.8189 | 0.8174 | [0.8128, 0.8221] | [-0.0120, -0.0084] worse than the best single model |
| type:ASC | ASC of knn, svm | 0.8176 | 0.8161 | [0.8114, 0.8209] | [-0.0133, -0.0098] worse than the best single model |
| type:ARC | ARC of knn, svm | 0.8189 | 0.8174 | [0.8128, 0.8221] | [-0.0120, -0.0084] worse than the best single model |
| type:WSCDS | WSCDS of knn, svm | 0.8176 | 0.8161 | [0.8114, 0.8209] | [-0.0133, -0.0098] worse than the best single model |
| type:WRCDS | WRCDS of knn, svm | 0.8189 | 0.8174 | [0.8128, 0.8221] | [-0.0120, -0.0084] worse than the best single model |
| type:WSCP | WSCP of knn, svm | 0.8183 | 0.8167 | [0.8120, 0.8215] | [-0.0127, -0.0092] worse than the best single model |
| type:WRCP | WRCP of knn, svm | 0.8182 | 0.8168 | [0.8122, 0.8215] | [-0.0126, -0.0090] worse than the best single model |
| k2 | ARC of knn, svm | 0.8189 | 0.8174 | [0.8128, 0.8221] | [-0.0120, -0.0084] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8240 | 0.8240 | 0.8208 | 0.8208 | yes |  | 1.1 |
| nearest neighbours | neighbours | 0.7775 | 0.7775 | 0.7762 | 0.7762 | yes | A | 7.7 |
| SVM (RBF kernel) | kernel | 0.8282 | 0.8282 | 0.8257 | 0.8257 | yes | B | 21.2 |
| XGBoost | boosted trees | 0.8293 | 0.8293 | 0.8271 | 0.8271 | yes |  | 3.8 |
| neural network (MLP) | neural network | 0.8299 | 0.8299 | 0.8277 | 0.8277 | yes |  | 15.5 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | knn, svm | 0.0379 | ARC | -0.0083 |

## Notes

- Approximate comparison: Xie et al. used the 2014 survey and type 2 diabetes only; this file is the 2015 survey with diabetes and prediabetes together, and fewer inputs.
- 253,680 rows: one split. The SVM is replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

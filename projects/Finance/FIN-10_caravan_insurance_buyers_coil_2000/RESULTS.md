# FIN-10: Caravan insurance buyers (CoIL 2000)

Run 2026-12-13 05:33 (0.05 min). 9,822 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: van der Putten P., van Someren M. (2004). A bias-variance analysis of a real world learning problem: the CoIL Challenge 2000. Machine Learning 57, 177-195; the challenge's numbers from the organisers' report (van der Putten P., de Ruiter M., van Someren M., CoIL Challenge 2000 Tasks and Results, liacs.leidenuniv.nl/~puttenpwhvander/library/cc2000)

## What was done, in order

1. **Split.** The data set's official split: 5,822 training items and 4,000 test items (85 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (neural network (MLP)) is **not** among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7310, test **0.7001**.
- CFA's choice (chosen on training): **ARC of AD** (logistic regression, XGBoost): training 0.7422, test **0.7383**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0179, +0.0597]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7276 (logistic regression), best combination 0.7418 (WRCDS of ABD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCP of lr+xgb+mlp, test 0.7313; difference [+0.0185, +0.0450]: beat the best single model.

On the test part, 51 of 66 combinations score better than the best single model, and 28 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 9 of 11 | 8 of 11 |
| Diversity strength | 8 of 11 | 9 of 11 |
| Performance | 9 of 11 | 8 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| CoIL 2000: owners among the 800 top-scored test customers, winner (Elkan, naive Bayes) | 121 |
| ... the organisers' benchmarks: linear model / neural network / naive Bayes / k nearest neighbours | 118 / 105 / 102 / 94 |
| ... random selection | 42 |
| ... the most possible (all owners in the test part) | 238 |
| Reproduced here: owners in the top 800, our lr (fitted on the challenge's training part) | 111 |
| Reproduced here: owners in the top 800, our knn (fitted on the challenge's training part) | 100 |
| Reproduced here: owners in the top 800, our svm (fitted on the challenge's training part) | 89 |
| Reproduced here: owners in the top 800, our xgb (fitted on the challenge's training part) | 102 |
| Reproduced here: owners in the top 800, our mlp (fitted on the challenge's training part) | 102 |
| Reproduced here: owners in the top 800, best single model (chosen on training) | 102 |
| Reproduced here: owners in the top 800, CFA's choice (chosen on training) | 122 |
| Ours: best single, chosen on training (test part) | 0.7001 |
| Ours: CFA's choice, chosen on training (test part) | 0.7383 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7310 | 0.7001 | [0.6653, 0.7339] | - |
| cfa | ARC of lr, xgb | 0.7422 | 0.7383 | [0.7051, 0.7695] | [+0.0179, +0.0597] beat the best single model |
| type:ASC | ASC of lr, xgb | 0.7356 | 0.7356 | [0.7026, 0.7671] | [+0.0145, +0.0580] beat the best single model |
| type:ARC | ARC of lr, xgb | 0.7422 | 0.7383 | [0.7051, 0.7695] | [+0.0179, +0.0597] beat the best single model |
| type:WSCDS | WSCDS of lr, xgb | 0.7355 | 0.7346 | [0.7016, 0.7663] | [+0.0132, +0.0574] beat the best single model |
| type:WRCDS | WRCDS of lr, xgb | 0.7420 | 0.7390 | [0.7059, 0.7704] | [+0.0198, +0.0600] beat the best single model |
| type:WSCP | WSCP of lr, xgb | 0.7356 | 0.7356 | [0.7026, 0.7670] | [+0.0145, +0.0580] beat the best single model |
| type:WRCP | WRCP of lr, xgb | 0.7422 | 0.7383 | [0.7051, 0.7695] | [+0.0178, +0.0596] beat the best single model |
| k2 | ARC of lr, xgb | 0.7422 | 0.7383 | [0.7051, 0.7695] | [+0.0179, +0.0597] beat the best single model |
| k3 | ARC of lr, knn, xgb | 0.7384 | 0.7410 | [0.7098, 0.7707] | [+0.0192, +0.0641] beat the best single model |
| k4 | WRCDS of lr, knn, svm, xgb | 0.7312 | 0.7326 | [0.6989, 0.7642] | [+0.0101, +0.0562] beat the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7242 | 0.7242 | 0.7276 | 0.7276 | yes | A | 4.9 |
| nearest neighbours | neighbours | 0.6507 | 0.6507 | 0.6667 | 0.6667 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.6327 | 0.6327 | 0.6360 | 0.6360 | yes | C | 3.7 |
| XGBoost | boosted trees | 0.7188 | 0.7188 | 0.7086 | 0.7086 | yes | D | 1.3 |
| neural network (MLP) | neural network | 0.7310 | 0.7310 | 0.7001 | 0.7001 | yes |  | 3.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb | mlp (ASC): 0.1353 | WRCDS of lr+xgb: 0.1849 | [+0.0235, +0.0775] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1162 | WRCDS | -0.0126 |
| BC | knn, svm | 0.1005 | ASC | +0.0115 |
| AC | lr, svm | 0.0765 | WSCP | -0.0114 |
| AD | lr, xgb | 0.0550 | ARC | +0.0107 |
| BD | knn, xgb | 0.0452 | ARC | +0.0079 |
| AB | lr, knn | 0.0415 | WRCDS | +0.0078 |

## Notes

- The challenge's split is used (test_index): the test part is the 4,000 evaluation customers, so no extra splits.
- Customer subtype and main type are codes, one-hot encoded; every other input is a coded level, kept as a number.
- The owners-in-the-top-800 count was not used for any choice: models and CFA's combination were chosen by AUC on the training part's out-of-fold scores, and the test part was scored once. The challenge's 43 entrants saw only the training part too.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

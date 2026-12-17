# ENV-04: Forest-fire burned area (Portugal)

Run 2026-12-13 07:33 (0.0 min). 517 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cortez P., Morais A. (2007). A data mining approach to predict forest fires using meteorological data. Proceedings of the 13th Portuguese Conference on Artificial Intelligence (EPIA 2007), 512-523

## What was done, in order

1. **Split.** One random split (seed 0): 413 training items and 104 test items (12 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 1.0578; 0 of 5 models beat it. Cognitive diversity of the 0 pairs, sorted: the knee is at pair 0 of 0; 0 candidates; kept (the candidates (knee only, no performance cut)): . The best single model (SVR (RBF kernel)) is **not** among them.
   Every group of two or more of them x 6 types = 0 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- **CFA not possible.** Only 0 of 5 models beat the no-skill level of MAE on the training part (1.0578). CFA needs at least two models with skill, so there is nothing to combine, and no extra splits were run.
- Best single model (chosen on training): SVR (RBF kernel) (score form): training 1.1192, test 1.2252.
- No skill on the test part (the training median): 1.2789.

## Beside the paper's numbers

| | Value |
|---|---|
| Cortez & Morais 2007 (as summarised in the data set's description): Gaussian SVM on temp, RH, wind and rain, 10-fold cross-validation x 30 runs, MAD in hectares | 12.71 |
| Reproduced here: our SVR on the same 4 inputs, the same set-up: MAD in hectares | 12.74 (sd 8.51) |
| Reproduced here: the training mean of the area, the same set-up: MAD in hectares | 18.60 (sd 7.65) |
| Reproduced here: the training median of the area (no model at all), the same set-up: MAD in hectares | 12.85 (sd 8.53) |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 1.1195 | 1.1238 | 1.2339 | 1.2353 | no |  | 0.0 |
| nearest neighbours | neighbours | 1.1222 | 1.1274 | 1.2157 | 1.2225 | no |  | 0.2 |
| SVR (RBF kernel) | kernel | 1.1192 | 1.1231 | 1.2252 | 1.2273 | no |  | 0.0 |
| XGBoost | boosted trees | 1.1279 | 1.1283 | 1.2216 | 1.2235 | no |  | 0.9 |
| neural network (MLP) | neural network | 1.1283 | 1.1283 | 1.2242 | 1.2234 | no |  | 1.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, knn, svr, xgb, mlp | ridge (ASC): 1.5858 | WSCDS of knn+svr: 1.5744 | [-0.0214, +0.0436] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|

## Notes

- Errors in the CFA run are in ln(area + 1) units; a few large fires dominate errors in hectares.
- The paper's baseline is the mean; the median, which needs no model at all, is the fairer no-skill level for an absolute error and is shown beside it.
- 517 rows: small, so extra splits are planned; they run only when CFA is possible on the main split.

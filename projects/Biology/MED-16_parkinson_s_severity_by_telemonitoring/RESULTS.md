# MED-16: Parkinson's severity by telemonitoring

Run 2026-12-13 06:10 (0.0 min). 5,875 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tsanas A., Little M.A., McSharry P.E., Ramig L.O. (2010). Accurate telemonitoring of Parkinson's disease progression by noninvasive speech tests. IEEE Transactions on Biomedical Engineering 57(4), 884-893

## What was done, in order

1. **Split.** One random split (seed 0): 4,623 training items and 1,252 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 9.0959; 0 of 5 models beat it. Cognitive diversity of the 0 pairs, sorted: the knee is at pair 0 of 0; 0 candidates; kept (the candidates (knee only, no performance cut)): . The best single model (SVR (RBF kernel)) is **not** among them.
   Every group of two or more of them x 6 types = 0 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- **CFA not possible.** Only 0 of 5 models beat the no-skill level of MAE on the training part (9.0959). CFA needs at least two models with skill, so there is nothing to combine, and no extra splits were run.
- Best single model (chosen on training): SVR (RBF kernel) (score form): training 9.1302, test 6.6486.
- No skill on the test part (the training median): 6.8955.

## Beside the paper's numbers

| | Value |
|---|---|
| Tsanas et al. 2010 (abstract): about 7.5 UPDRS points from the clinicians' estimates | 7.5 |
| Reproduced here: our tree on the 16 voice measures, recordings split at random, 10-fold CV (their set-up): MAE | MAE 8.2649 (sd 0.2777) |
| Reproduced here: our xgb on the 16 voice measures, recordings split at random, 10-fold CV (their set-up): MAE | MAE 6.4939 (sd 0.1794) |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 9.2609 | 9.2578 | 6.3183 | 6.2803 | no |  | 0.0 |
| nearest neighbours | neighbours | 9.2240 | 9.2328 | 6.3619 | 6.2951 | no |  | 0.3 |
| SVR (RBF kernel) | kernel | 9.1302 | 9.1357 | 6.6486 | 6.5513 | no |  | 2.8 |
| XGBoost | boosted trees | 9.3110 | 9.3258 | 6.2604 | 6.4074 | no |  | 4.1 |
| neural network (MLP) | neural network | 9.2293 | 9.2280 | 6.2431 | 6.2417 | no |  | 26.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | ridge, svr, xgb, mlp | xgb (ARC): 8.5384 | WRCDS of ridge+xgb: 8.4123 | [+0.0766, +0.1786] beat the best single model |
| R2 | ridge, svr, xgb, mlp | xgb (ARC): -0.4310 | WRCP of ridge+xgb: -0.4170 | [+0.0021, +0.0268] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|

## Notes

- Tsanas et al. split recordings at random (people appear on both sides); here each person is on one side only, a harder and more honest test, so a larger error is expected.
- 42 people: few independent units, so 10 extra splits are run although the file has 5,875 rows.

# MFG-09: Naval propulsion decay (compressor)

Run 2026-12-13 08:21 (0.74 min). 11,934 rows. Measure: MAE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Coraddu A., Oneto L., Ghio A., Savio S., Anguita D., Figari M. (2016). Machine learning approaches for improving condition-based maintenance of naval propulsion plants. Proceedings of the IMechE, Part M: Journal of Engineering for the Maritime Environment 230(1), 136-153

## What was done, in order

1. **Split.** One random split (seed 0): 9,547 training items and 2,387 test items (16 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MAE: 12.7361; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (rank form): training 0.5380, test **0.4982**.
- CFA's choice (chosen on training): **WRCDS of DE** (XGBoost, neural network (MLP)): training 0.4836, test **0.4624**.
- No skill on the test part (the training median): 12.7809.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0181, +0.0528]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.4982 (neural network (MLP)), best combination 0.4624 (WRCDS of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of xgb+mlp, test 0.4624; difference [+0.0181, +0.0528]: beat the best single model.

On the test part, 5 of 156 combinations score better than the best single model, and 5 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 1 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 1 of 26 | 1 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Coraddu et al. 2016: errors of several learners; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.4982 |
| Ours: CFA's choice, chosen on training (test part) | 0.4624 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of mlp | 0.5380 | 0.4982 | [0.4711, 0.5274] | - |
| cfa | WRCDS of xgb, mlp | 0.4836 | 0.4624 | [0.4402, 0.4886] | [+0.0181, +0.0528] beat the best single model |
| type:ASC | ASC of xgb, mlp | 0.5328 | 0.4933 | [0.4712, 0.5184] | [-0.0150, +0.0240] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.4881 | 0.4681 | [0.4460, 0.4939] | [+0.0112, +0.0478] beat the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.5364 | 0.4988 | [0.4764, 0.5240] | [-0.0211, +0.0192] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.4836 | 0.4624 | [0.4402, 0.4886] | [+0.0181, +0.0528] beat the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.5274 | 0.4837 | [0.4613, 0.5094] | [-0.0040, +0.0328] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.4985 | 0.4811 | [0.4593, 0.5065] | [-0.0035, +0.0362] no gain shown |
| k2 | WRCDS of xgb, mlp | 0.4836 | 0.4624 | [0.4402, 0.4886] | [+0.0181, +0.0528] beat the best single model |
| k3 | WSCP of ridge, xgb, mlp | 0.5682 | 0.5259 | [0.5023, 0.5512] | [-0.0470, -0.0088] worse than the best single model |
| k4 | WSCP of ridge, knn, xgb, mlp | 0.6179 | 0.5856 | [0.5520, 0.6214] | [-0.1130, -0.0641] worse than the best single model |
| k5 | WSCP of ridge, knn, svr, xgb, mlp | 0.6925 | 0.6528 | [0.6180, 0.6904] | [-0.1827, -0.1303] worse than the best single model |

## Every model

Training = out-of-fold MAE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 4.5686 | 4.1675 | 4.6883 | 4.2798 | yes | A | 0.1 |
| nearest neighbours | neighbours | 1.0402 | 1.0241 | 1.0295 | 1.0164 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 2.8664 | 2.8087 | 2.5946 | 2.5310 | yes | C | 10.7 |
| XGBoost | boosted trees | 0.7223 | 0.7090 | 0.7161 | 0.7101 | yes | D | 1.6 |
| neural network (MLP) | neural network | 0.6066 | 0.5380 | 0.5132 | 0.4982 | yes | E | 31.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| R2 | ridge, knn, svr, xgb, mlp | mlp (ARC): 0.9966 | WRCDS of xgb+mlp: 0.9973 | [+0.0002, +0.0013] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | ridge, xgb | 0.1134 | WSCP | -0.0992 |
| AE | ridge, mlp | 0.1117 | WSCP | -0.1277 |
| AB | ridge, knn | 0.1105 | WSCP | -0.2338 |
| CE | svr, mlp | 0.0607 | WSCP | -0.1418 |
| BC | knn, svr | 0.0606 | WSCP | -0.2367 |
| CD | svr, xgb | 0.0590 | WSCP | -0.0857 |
| AC | ridge, svr | 0.0554 | WRCDS | -0.3357 |
| BD | knn, xgb | 0.0267 | ARC | -0.0133 |
| DE | xgb, mlp | 0.0228 | WRCDS | +0.0358 |
| BE | knn, mlp | 0.0080 | WRCDS | -0.1605 |

## Notes

- The decay coefficient is written in thousandths (950-1000): an MAE of 0.5 is 0.0005 of the coefficient. The models are unaffected (targets are standardised where a model needs it).
- The turbine's decay coefficient, the data set's second target, is left out of the inputs.
- Two inputs (compressor inlet temperature and pressure) are constant in the simulation.
- 11,934 rows: one split.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

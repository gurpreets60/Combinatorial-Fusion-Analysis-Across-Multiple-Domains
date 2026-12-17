# MS-07: Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 2 of 4: floor

Run 2026-12-13 08:08 (0.05 min). 21,048 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four months later by other users, as the test part); the same test part in every step: 19,937 training items and 1,111 test items (523 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2532; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9965, test **0.9073**.
- CFA's choice (chosen on training): **WSCP of BD** (nearest neighbours, XGBoost): training 0.9971, test **0.8848**.
- No skill on the test part (the training class shares): 0.1548.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0342, -0.0117]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9073 (XGBoost), best combination 0.9091 (WRCDS of AD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb, test 0.8848; difference [-0.0342, -0.0117]: worse than the best single model.

On the test part, 3 of 156 combinations score better than the best single model, and 36 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 1 of 26 | 0 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9965 | 0.9073 | [0.8902, 0.9244] | - |
| cfa | WSCP of knn, xgb | 0.9971 | 0.8848 | [0.8668, 0.9028] | [-0.0342, -0.0117] worse than the best single model |
| type:ASC | ASC of knn, xgb | 0.9969 | 0.8830 | [0.8650, 0.9019] | [-0.0360, -0.0126] worse than the best single model |
| type:ARC | ARC of knn, xgb, mlp | 0.9959 | 0.8839 | [0.8650, 0.9010] | [-0.0360, -0.0099] worse than the best single model |
| type:WSCDS | WSCDS of knn, xgb | 0.9967 | 0.8740 | [0.8542, 0.8938] | [-0.0468, -0.0207] worse than the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9967 | 0.9028 | [0.8857, 0.9208] | [-0.0099, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.9971 | 0.8848 | [0.8668, 0.9028] | [-0.0342, -0.0117] worse than the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9956 | 0.8839 | [0.8659, 0.9019] | [-0.0360, -0.0108] worse than the best single model |
| k2 | WSCP of knn, xgb | 0.9971 | 0.8848 | [0.8668, 0.9028] | [-0.0342, -0.0117] worse than the best single model |
| k3 | ASC of knn, xgb, mlp | 0.9965 | 0.8965 | [0.8776, 0.9136] | [-0.0243, +0.0027] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9963 | 0.8929 | [0.8731, 0.9100] | [-0.0288, -0.0018] worse than the best single model |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9960 | 0.8911 | [0.8722, 0.9091] | [-0.0315, -0.0027] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9903 | 0.9903 | 0.8713 | 0.8713 | yes | A | 55.1 |
| nearest neighbours | neighbours | 0.9827 | 0.9827 | 0.8254 | 0.8254 | yes | B | 0.1 |
| SVM (RBF kernel) | kernel | 0.9735 | 0.9735 | 0.6841 | 0.6841 | yes | C | 113.8 |
| XGBoost | boosted trees | 0.9965 | 0.9965 | 0.9073 | 0.9073 | yes | D | 63.4 |
| neural network (MLP) | neural network | 0.9939 | 0.9939 | 0.8740 | 0.8740 | yes | E | 5.5 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2519 | ASC | +0.0018 |
| AC | lr, svm | 0.2385 | ASC | +0.0045 |
| CD | svm, xgb | 0.2335 | ASC | +0.0009 |
| BC | knn, svm | 0.1625 | WSCP | +0.0153 |
| BE | knn, mlp | 0.1208 | WSCDS | -0.0045 |
| AB | lr, knn | 0.1034 | WSCDS | +0.0000 |
| BD | knn, xgb | 0.1019 | WSCP | -0.0225 |
| DE | xgb, mlp | 0.0248 | WRCDS | -0.0045 |
| AE | lr, mlp | 0.0213 | WSCP | +0.0036 |
| AD | lr, xgb | 0.0173 | WRCDS | +0.0018 |

## In the chain

Step 2 of 4. Scores passed on from earlier steps: 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2.

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCP of knn+xgb | 0.8848 |
| best single passed on, best single here | XGBoost (ASC) | 0.9028 |

Difference (+ = the CFA chain better), 95% interval [-0.0306, -0.0045]: **worse than the best single model**.

## Notes

- Step 2 of a 4-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_building score (CFA): building 0, 1_building score (CFA): building 1, 1_building score (CFA): building 2. On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- 1-nearest neighbour on the official split (our run of the paper's baseline): building 0.9964, floor 0.8857, both 0.8857, mean position error 10.08 m. ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).
- Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.
- Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

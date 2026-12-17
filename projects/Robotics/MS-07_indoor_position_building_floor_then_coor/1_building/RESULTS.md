# MS-07: Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 1 of 4: building

Run 2026-12-13 08:08 (0.05 min). 21,048 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four months later by other users, as the test part); the same test part in every step: 19,937 training items and 1,111 test items (520 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4761; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9982, test **0.9991**.
- CFA's choice (chosen on training): **ASC of CE** (SVM (RBF kernel), neural network (MLP)): training 0.9982, test **0.9991**.
- No skill on the test part (the training class shares): 0.2412.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 1.0000 (logistic regression), best combination 1.0000 (ASC of AB).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+mlp, test 0.9991; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 63 of 156 combinations score better than the best single model, and 20 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 16 of 26 | 7 of 26 |
| Diversity strength | 14 of 26 | 6 of 26 |
| Performance | 16 of 26 | 4 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | - |
| cfa | ASC of svm, mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of svm, mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.9980 | 0.9982 | [0.9955, 1.0000] | [-0.0045, +0.0027] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.9980 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0027] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, svm, xgb, mlp | 0.9978 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k2 | ASC of svm, mlp | 0.9982 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of lr, knn, svm | 0.9978 | 0.9973 | [0.9937, 1.0000] | [-0.0045, +0.0000] no gain shown |
| k4 | ASC of lr, knn, svm, mlp | 0.9978 | 0.9991 | [0.9973, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9975 | 1.0000 | [1.0000, 1.0000] | [+0.0000, +0.0027] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9974 | 0.9974 | 1.0000 | 1.0000 | yes | A | 11.6 |
| nearest neighbours | neighbours | 0.9970 | 0.9970 | 0.9901 | 0.9901 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9881 | 0.9881 | 0.8920 | 0.8920 | yes | C | 61.1 |
| XGBoost | boosted trees | 0.9974 | 0.9974 | 0.9982 | 0.9982 | yes | D | 28.8 |
| neural network (MLP) | neural network | 0.9982 | 0.9982 | 0.9991 | 0.9991 | yes | E | 7.1 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.1386 | ASC | +0.0000 |
| AC | lr, svm | 0.1355 | ASC | +0.0000 |
| CD | svm, xgb | 0.1335 | WRCDS | +0.0000 |
| BC | knn, svm | 0.1249 | ASC | +0.0054 |
| BE | knn, mlp | 0.0384 | WRCDS | +0.0000 |
| AB | lr, knn | 0.0317 | WRCDS | +0.0000 |
| BD | knn, xgb | 0.0312 | WRCDS | -0.0018 |
| AE | lr, mlp | 0.0137 | ASC | +0.0000 |
| DE | xgb, mlp | 0.0129 | ASC | +0.0009 |
| AD | lr, xgb | 0.0117 | ARC | -0.0018 |

## In the chain

Step 1 of 4. Scores passed on from earlier steps: none (first step).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | ASC of svm+mlp | 0.9991 |
| best single passed on, best single here | neural network (MLP) (ASC) | 0.9991 |

Difference (+ = the CFA chain better), 95% interval [+0.0000, +0.0000]: **no gain shown**.

## Notes

- Step 1 of a 4-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): none (first step). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- 1-nearest neighbour on the official split (our run of the paper's baseline): building 0.9964, floor 0.8857, both 0.8857, mean position error 10.08 m. ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).
- Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.
- Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# ROB-08: Building and floor from Wi-Fi fingerprints (UJIIndoorLoc)

Run 2026-12-13 06:47 (5.98 min). 21,048 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints, 1,111 validation fingerprints as the test part): 19,937 training items and 1,111 test items (520 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1359; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9960, test **0.9001**.
- CFA's choice (chosen on training): **WSCP of BD** (nearest neighbours, XGBoost): training 0.9966, test **0.8965**.
- No skill on the test part (the training class shares): 0.0360.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0144, +0.0063]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9001 (XGBoost), best combination 0.9100 (WSCP of CD).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb, test 0.8965; difference [-0.0144, +0.0063]: no gain shown.

On the test part, 14 of 156 combinations score better than the best single model, and 35 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 26 | 1 of 26 |
| Diversity strength | 6 of 26 | 0 of 26 |
| Performance | 4 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Torres-Sospedra et al. 2014: 1-nearest neighbour, building and floor both right, on the validation set (as cited by later papers; the original could not be checked) | 0.8992 |
| Reproduced here: our 1-nearest neighbour (Euclidean) on the official split: building-floor hit rate | 0.8857 |
| Ours: best single, chosen on training (test part) | 0.9001 |
| Ours: CFA's choice, chosen on training (test part) | 0.8965 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9960 | 0.9001 | [0.8830, 0.9181] | - |
| cfa | WSCP of knn, xgb | 0.9966 | 0.8965 | [0.8794, 0.9145] | [-0.0144, +0.0063] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.9966 | 0.8983 | [0.8812, 0.9145] | [-0.0162, +0.0117] no gain shown |
| type:ARC | ARC of knn, xgb, mlp | 0.9956 | 0.8821 | [0.8632, 0.9010] | [-0.0324, -0.0045] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9965 | 0.9055 | [0.8893, 0.9226] | [-0.0063, +0.0171] no gain shown |
| type:WRCDS | WRCDS of knn, xgb, mlp | 0.9958 | 0.8839 | [0.8650, 0.9028] | [-0.0306, -0.0027] worse than the best single model |
| type:WSCP | WSCP of knn, xgb | 0.9966 | 0.8965 | [0.8794, 0.9145] | [-0.0144, +0.0063] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb, mlp | 0.9955 | 0.8839 | [0.8650, 0.9010] | [-0.0306, -0.0036] worse than the best single model |
| k2 | WSCP of knn, xgb | 0.9966 | 0.8965 | [0.8794, 0.9145] | [-0.0144, +0.0063] no gain shown |
| k3 | ASC of lr, knn, xgb | 0.9965 | 0.9001 | [0.8830, 0.9181] | [-0.0117, +0.0108] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9961 | 0.8956 | [0.8776, 0.9127] | [-0.0162, +0.0072] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9959 | 0.8974 | [0.8794, 0.9136] | [-0.0162, +0.0108] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9925 | 0.9925 | 0.8803 | 0.8803 | yes | A | 49.0 |
| nearest neighbours | neighbours | 0.9824 | 0.9824 | 0.8227 | 0.8227 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9672 | 0.9672 | 0.6472 | 0.6472 | yes | C | 178.3 |
| XGBoost | boosted trees | 0.9960 | 0.9960 | 0.9001 | 0.9001 | yes | D | 118.6 |
| neural network (MLP) | neural network | 0.9938 | 0.9938 | 0.8794 | 0.8794 | yes | E | 7.1 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2552 | ASC | +0.0090 |
| CE | svm, mlp | 0.2529 | WSCP | +0.0000 |
| AC | lr, svm | 0.2435 | ASC | +0.0009 |
| BC | knn, svm | 0.1544 | WSCDS | +0.0189 |
| BD | knn, xgb | 0.1309 | WSCP | -0.0036 |
| BE | knn, mlp | 0.1274 | WSCDS | -0.0063 |
| AB | lr, knn | 0.1160 | WSCDS | -0.0036 |
| AD | lr, xgb | 0.0208 | WSCDS | +0.0027 |
| AE | lr, mlp | 0.0136 | ASC | +0.0081 |
| DE | xgb, mlp | 0.0090 | ASC | -0.0018 |

## Notes

- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- The folds inside the training part are random, so the same spots appear in several folds; the official test part is new users months later.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

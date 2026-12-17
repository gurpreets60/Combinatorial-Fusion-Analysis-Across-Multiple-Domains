# MS-07: Indoor position: building, floor, then coordinates (UJIIndoorLoc)

Run 2026-12-13 08:08 (17.17 min). A chain of 4 steps; each step is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) with its own folder and RESULTS.md.

Paper to compare with: Torres-Sospedra J., Montoliu R., Martínez-Usó A., Avariento J.P., Arnau T.J., Benedito-Bordonau M., Huerta J. (2014). UJIIndoorLoc: a new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. International Conference on Indoor Positioning and Indoor Navigation (IPIN 2014)

## What was done, in order

1. **Split.** The data set's official split (19,937 training fingerprints; 1,111 validation fingerprints, taken four months later by other users, as the test part); the same test part in every step.
2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's choice and the best single model chosen on the training part.
3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on the whole training part (stacked generalisation, Wolpert 1992).
4. **Later steps.** Ordinary projects with these extra inputs.
5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, 1,000 resamples).

## Each step (CFA's choice passed on)

| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|---|---|
| [1. building](1_building/RESULTS.md) | 19,937 / 1,111 | accuracy | neural network (MLP) (ASC) 0.9991 | ASC of svm+mlp 0.9991 | [+0.0000, +0.0000] | no gain shown | one split only |
| [2. floor](2_floor/RESULTS.md) | 19,937 / 1,111 | accuracy | XGBoost (ASC) 0.9073 | WSCP of knn+xgb 0.8848 | [-0.0342, -0.0117] | worse than the best single model | one split only |
| [3. longitude (m)](3_longitude/RESULTS.md) | 19,937 / 1,111 | MAE | nearest neighbours (ASC) 7.9237 | WSCP of knn+xgb 8.8086 | [-1.3954, -0.3816] | worse than the best single model | one split only |
| [4. latitude (m)](4_latitude/RESULTS.md) | 19,937 / 1,111 | MAE | nearest neighbours (ASC) 7.2038 | WSCP of knn+mlp 8.1414 | [-1.3215, -0.5486] | worse than the best single model | one split only |

## End to end: the chain passing CFA's choice on against the chain passing the best single model on

| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|
| 1. building | ASC of svm+mlp 0.9991 | neural network (MLP) (ASC) 0.9991 | [+0.0000, +0.0000] | no gain shown | one split only |
| 2. floor | WSCP of knn+xgb 0.8848 | XGBoost (ASC) 0.9028 | [-0.0306, -0.0045] | worse than the best single model | one split only |
| 3. longitude (m) | WSCP of knn+xgb 8.8086 | nearest neighbours (ASC) 7.8926 | [-1.4269, -0.3797] | worse than the best single model | one split only |
| 4. latitude (m) | WSCP of knn+mlp 8.1414 | nearest neighbours (ASC) 7.1503 | [-1.3832, -0.5996] | worse than the best single model | one split only |

Step 1 is the same in both chains, so its end-to-end row repeats its own comparison.

## End to end: position error in metres

| On the test part (1,111 fingerprints) | Building hit rate | Floor hit rate | Both right | Mean position error (m) | Median (m) |
|---|---|---|---|---|---|
| CFA's choice at every step | 0.9991 | 0.8848 | 0.8848 | 13.27 | 9.19 |
| best single model at every step | 0.9991 | 0.9028 | 0.9028 | 11.67 | 7.20 |
| 1-nearest neighbour (the paper's baseline, our run) | 0.9964 | 0.8857 | 0.8857 | 10.08 | 6.37 |

Mean position error, single chain minus CFA chain (+ = the CFA chain closer), 95% bootstrap interval [-2.18, -0.99] m: **the CFA chain farther**.

## Notes

- A strength of 100 in the file means 'not heard'; it is set to -110 dBm, below the weakest signal heard.
- 1-nearest neighbour on the official split (our run of the paper's baseline): building 0.9964, floor 0.8857, both 0.8857, mean position error 10.08 m. ROB-08 quotes 0.8992 for building and floor both right, as cited by later papers (the original could not be checked).
- Longitude and latitude are in metres (the file's projected coordinates), so the position error is a distance in metres.
- Steps 3 and 4 each get the scores of steps 1 and 2 (not of each other).

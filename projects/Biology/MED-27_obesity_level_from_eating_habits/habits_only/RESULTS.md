# MED-27: Obesity level (habits and condition only)

Run 2026-12-13 06:21 (1.88 min). 2,111 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: De-La-Hoz-Correa E., Mendoza-Palechor F.E., De-La-Hoz-Manotas A., Morales-Ortega R.C., Sánchez Hernández B.A. (2019). Obesity level estimation software based on decision trees. Journal of Computer Science 15(1), 67-77 (the data: Palechor F.M., de la Hoz Manotas A. (2019), Data in Brief 25, 104344)

## What was done, in order

1. **Split.** One random split (seed 0): 1,688 training items and 423 test items (14 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1665; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 3 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8371, test **0.8416**.
- CFA's choice (chosen on training): **WSCP of BD** (nearest neighbours, XGBoost): training 0.8371, test **0.8558**.
- No skill on the test part (the training class shares): 0.1655.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0095, +0.0378]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8416 (XGBoost), best combination 0.8605 (WSCP of ABD).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 1, behind in 9; mean difference **-0.0064** (sd 0.0085); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.30, p = 0.222: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.8487; difference [-0.0165, +0.0307]: no gain shown.

On the test part, 9 of 66 combinations score better than the best single model, and 19 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 11 | 0 of 11 |
| Diversity strength | 3 of 11 | 0 of 11 |
| Performance | 3 of 11 | 0 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8416 (xgb (ASC)) | mean 0.8528, range 0.8392 to 0.8747 |
| CFA's choice, test | 0.8558 (WSCP of knn+xgb) | mean 0.8463, range 0.8345 to 0.8629 |
| CFA minus best single | +0.0142, 95% CI [-0.0095, +0.0378] | mean -0.0064, sd 0.0085, range -0.0165 to +0.0142 |
| Verdict | no gain shown | CFA ahead in 1, tied in 1, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.30, p = 0.222: no gain shown |

Between splits the best single model's test accuracy moved over 0.0355 and the difference over 0.0307 (one split's 95% interval is 0.0337 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8416 | yes | WSCP of knn+xgb | 0.8558 | +0.0142 [-0.0095, +0.0378] | no gain shown | 3 of 10 | 14% |
| 1 | xgb (ASC): 0.8463 | yes | WSCP of lr+xgb | 0.8345 | -0.0118 [-0.0260, +0.0024] | no gain shown | 2 of 10 | 0% |
| 2 | xgb (ASC): 0.8629 | yes | WSCP of lr+xgb | 0.8511 | -0.0118 [-0.0307, +0.0071] | no gain shown | 8 of 10 | 0% |
| 3 | xgb (ASC): 0.8440 | yes | WSCP of lr+xgb | 0.8392 | -0.0047 [-0.0189, +0.0071] | no gain shown | 3 of 10 | 0% |
| 4 | xgb (ASC): 0.8582 | yes | WSCDS of knn+xgb | 0.8487 | -0.0095 [-0.0260, +0.0095] | no gain shown | 4 of 10 | 0% |
| 5 | xgb (ASC): 0.8747 | yes | WSCP of lr+xgb | 0.8582 | -0.0165 [-0.0307, -0.0047] | worse than the best single model | 2 of 10 | 0% |
| 6 | xgb (ASC): 0.8487 | yes | WSCP of lr+xgb | 0.8487 | +0.0000 [-0.0118, +0.0118] | no gain shown | 3 of 10 | 11% |
| 7 | xgb (ASC): 0.8392 | yes | WSCDS of knn+xgb | 0.8345 | -0.0047 [-0.0236, +0.0142] | no gain shown | 3 of 10 | 0% |
| 8 | xgb (ASC): 0.8652 | yes | WSCP of lr+xgb | 0.8629 | -0.0024 [-0.0213, +0.0142] | no gain shown | 2 of 10 | 0% |
| 9 | xgb (ASC): 0.8511 | yes | WSCP of lr+xgb | 0.8392 | -0.0118 [-0.0331, +0.0071] | no gain shown | 3 of 10 | 0% |
| 10 | xgb (ASC): 0.8487 | yes | WSCP of lr+xgb | 0.8369 | -0.0118 [-0.0284, +0.0047] | no gain shown | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| no published number for this version | - |
| Reproduced here: our decision tree, 10-fold cross-validation: accuracy | accuracy 0.7485 (sd 0.0291) |
| Ours: best single, chosen on training (test part) | 0.8416 |
| Ours: CFA's choice, chosen on training (test part) | 0.8558 |
| Ours over 11 splits: best single, mean | 0.8528 |
| Ours over 11 splits: CFA's choice, mean | 0.8463 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8371 | 0.8416 | [0.8061, 0.8771] | - |
| cfa | WSCP of knn, xgb | 0.8371 | 0.8558 | [0.8227, 0.8913] | [-0.0095, +0.0378] no gain shown |
| type:ASC | ASC of knn, xgb | 0.8335 | 0.8511 | [0.8179, 0.8865] | [-0.0165, +0.0331] no gain shown |
| type:ARC | ARC of svm, xgb | 0.8181 | 0.8203 | [0.7849, 0.8582] | [-0.0520, +0.0071] no gain shown |
| type:WSCDS | WSCDS of knn, xgb | 0.8353 | 0.8582 | [0.8274, 0.8913] | [-0.0071, +0.0402] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.7932 | 0.8156 | [0.7801, 0.8534] | [-0.0615, +0.0047] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.8371 | 0.8558 | [0.8227, 0.8913] | [-0.0095, +0.0378] no gain shown |
| type:WRCP | WRCP of knn, svm, xgb | 0.7944 | 0.8109 | [0.7754, 0.8487] | [-0.0662, +0.0024] no gain shown |
| k2 | WSCP of knn, xgb | 0.8371 | 0.8558 | [0.8227, 0.8913] | [-0.0095, +0.0378] no gain shown |
| k3 | WSCP of lr, knn, xgb | 0.8229 | 0.8605 | [0.8274, 0.8960] | [-0.0047, +0.0426] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.8039 | 0.8227 | [0.7849, 0.8605] | [-0.0520, +0.0118] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5995 | 0.5995 | 0.6265 | 0.6265 | yes | A | 0.3 |
| nearest neighbours | neighbours | 0.7198 | 0.7198 | 0.7329 | 0.7329 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.7613 | 0.7613 | 0.7612 | 0.7612 | yes | C | 0.4 |
| XGBoost | boosted trees | 0.8371 | 0.8371 | 0.8416 | 0.8416 | yes | D | 5.9 |
| neural network (MLP) | neural network | 0.7618 | 0.7618 | 0.7518 | 0.7518 | yes |  | 3.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb | xgb (ASC): 0.8373 | WSCP of lr+xgb: 0.8444 | [-0.0132, +0.0275] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, xgb | 0.3844 | WSCP | +0.0095 |
| AC | lr, svm | 0.3397 | WSCP | -0.0047 |
| BC | knn, svm | 0.2781 | ARC | +0.0142 |
| BD | knn, xgb | 0.2519 | WSCP | +0.0142 |
| CD | svm, xgb | 0.2176 | WSCP | +0.0000 |
| AB | lr, knn | 0.1574 | WSCP | +0.0284 |

## Notes

- Weka reports precision; accuracy is given here.
- 77% of the records are synthetic (SMOTE): many lie between two real records, so a random split puts close relatives on both sides and flatters every model.
- With height and weight the label is almost a formula of two inputs; without them it is a real prediction.
- 2,111 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

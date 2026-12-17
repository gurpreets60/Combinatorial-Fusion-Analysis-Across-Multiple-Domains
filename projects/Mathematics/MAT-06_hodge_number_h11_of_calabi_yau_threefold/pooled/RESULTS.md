# MAT-06: Hodge number h11 of Calabi-Yau threefolds (CICY), all inputs pooled (five models)

Run 2026-12-16 18:39 (12.87 min). 7,809 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Erbin H., Finotello R. (2021). Machine learning for complete intersection Calabi-Yau manifolds: a methodological study. Physical Review D 103, 126014; the list and the task are from Bull K., He Y.-H., Jejjala V., Mishra C. (2018). Machine learning CICY threefolds. Physics Letters B 785, 65-72

## What was done, in order

1. **Split.** One random split (seed 0): 6,247 training items and 1,562 test items (212 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1873; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8337, test **0.8399**.
- CFA's choice (chosen on training): **WRCDS of DE** (XGBoost, neural network (MLP)): training 0.8324, test **0.8438**.
- No skill on the test part (the training class shares): 0.1876.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0026, +0.0102]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8399 (XGBoost), best combination 0.8438 (WRCDS of DE).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 1, behind in 9; mean difference **-0.0079** (sd 0.0084); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.60, p = 0.140: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of xgb+mlp, test 0.8438; difference [-0.0026, +0.0102]: no gain shown.

On the test part, 1 of 156 combinations score better than the best single model, and 16 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8399 (xgb (ASC)) | mean 0.8496, range 0.8399 to 0.8656 |
| CFA's choice, test | 0.8438 (WRCDS of xgb+mlp) | mean 0.8417, range 0.8233 to 0.8521 |
| CFA minus best single | +0.0038, 95% CI [-0.0026, +0.0102] | mean -0.0079, sd 0.0084, range -0.0230 to +0.0038 |
| Verdict | no gain shown | CFA ahead in 1, tied in 1, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 6, worse: 5 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.60, p = 0.140: no gain shown |

Between splits the best single model's test accuracy moved over 0.0256 and the difference over 0.0269 (one split's 95% interval is 0.0199 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8399 | yes | WRCDS of xgb+mlp | 0.8438 | +0.0038 [-0.0026, +0.0102] | no gain shown | 9 of 10 | 1% |
| 1 | xgb (ASC): 0.8451 | yes | WSCDS of xgb+mlp | 0.8348 | -0.0102 [-0.0218, +0.0013] | no gain shown | 9 of 10 | 0% |
| 2 | xgb (ASC): 0.8521 | yes | WSCP of xgb+mlp | 0.8521 | +0.0000 [-0.0109, +0.0109] | no gain shown | 9 of 10 | 1% |
| 3 | xgb (ASC): 0.8489 | yes | WRCDS of xgb+mlp | 0.8412 | -0.0077 [-0.0141, -0.0019] | worse than the best single model | 9 of 10 | 0% |
| 4 | xgb (ASC): 0.8489 | yes | WSCP of xgb+mlp | 0.8470 | -0.0019 [-0.0128, +0.0090] | no gain shown | 9 of 10 | 0% |
| 5 | xgb (ASC): 0.8656 | yes | WSCP of xgb+mlp | 0.8476 | -0.0179 [-0.0294, -0.0064] | worse than the best single model | 9 of 10 | 0% |
| 6 | xgb (ASC): 0.8464 | yes | WSCP of xgb+mlp | 0.8233 | -0.0230 [-0.0346, -0.0115] | worse than the best single model | 9 of 10 | 0% |
| 7 | xgb (ASC): 0.8464 | yes | WRCDS of xgb+mlp | 0.8451 | -0.0013 [-0.0070, +0.0038] | no gain shown | 9 of 10 | 0% |
| 8 | xgb (ASC): 0.8476 | yes | WSCP of xgb+mlp | 0.8348 | -0.0128 [-0.0243, -0.0013] | worse than the best single model | 9 of 10 | 0% |
| 9 | xgb (ASC): 0.8496 | yes | WSCDS of xgb+mlp | 0.8476 | -0.0019 [-0.0122, +0.0090] | no gain shown | 9 of 10 | 0% |
| 10 | xgb (ASC): 0.8553 | yes | WSCDS of xgb+mlp | 0.8412 | -0.0141 [-0.0269, -0.0013] | worse than the best single model | 9 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Erbin & Finotello 2021, inception-like network, 70% of the list to train | 0.99 |
| Erbin & Finotello 2021, inception-like network, 30% of the list to train | 0.97 |
| Reproduced here: our mlp, 30% of the list to train (their set-up), 5 random splits: accuracy, macro F1 | accuracy 0.7271 (sd 0.0084), macro F1 0.6425 (sd 0.0197) |
| Reproduced here: our mlp, 70% of the list to train (their set-up), 5 random splits: accuracy, macro F1 | accuracy 0.7927 (sd 0.0122), macro F1 0.7342 (sd 0.0089) |
| Ours: best single, chosen on training (test part) | 0.8399 |
| Ours: CFA's choice, chosen on training (test part) | 0.8438 |
| Ours over 11 splits: best single, mean | 0.8496 |
| Ours over 11 splits: CFA's choice, mean | 0.8417 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8337 | 0.8399 | [0.8227, 0.8585] | - |
| cfa | WRCDS of xgb, mlp | 0.8324 | 0.8438 | [0.8265, 0.8630] | [-0.0026, +0.0102] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.8223 | 0.8374 | [0.8195, 0.8560] | [-0.0160, +0.0096] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.8050 | 0.8278 | [0.8099, 0.8476] | [-0.0237, +0.0000] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.8215 | 0.8355 | [0.8163, 0.8540] | [-0.0173, +0.0071] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.8324 | 0.8438 | [0.8265, 0.8630] | [-0.0026, +0.0102] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.8230 | 0.8361 | [0.8182, 0.8547] | [-0.0160, +0.0077] no gain shown |
| type:WRCP | WRCP of knn, xgb, mlp | 0.7985 | 0.8207 | [0.8028, 0.8412] | [-0.0307, -0.0077] worse than the best single model |
| k2 | WRCDS of xgb, mlp | 0.8324 | 0.8438 | [0.8265, 0.8630] | [-0.0026, +0.0102] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 0.8121 | 0.8310 | [0.8124, 0.8489] | [-0.0218, +0.0032] no gain shown |
| k4 | WSCP of lr, knn, xgb, mlp | 0.8010 | 0.8233 | [0.8041, 0.8431] | [-0.0301, -0.0026] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7818 | 0.7971 | [0.7772, 0.8175] | [-0.0583, -0.0275] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6979 | 0.6979 | 0.7093 | 0.7093 | yes | A | 36.6 |
| nearest neighbours | neighbours | 0.7152 | 0.7152 | 0.7119 | 0.7119 | yes | B | 0.1 |
| SVM (RBF kernel) | kernel | 0.7216 | 0.7216 | 0.7279 | 0.7279 | yes | C | 9.2 |
| XGBoost | boosted trees | 0.8337 | 0.8337 | 0.8399 | 0.8399 | yes | D | 22.1 |
| neural network (MLP) | neural network | 0.7892 | 0.7892 | 0.8111 | 0.8111 | yes | E | 3.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7971 | WRCDS of xgb+mlp: 0.8005 | [-0.0045, +0.0117] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2834 | WRCDS | -0.0090 |
| CD | svm, xgb | 0.2758 | WRCDS | -0.0205 |
| AC | lr, svm | 0.2403 | WSCP | +0.0051 |
| BC | knn, svm | 0.2333 | ASC | +0.0000 |
| AE | lr, mlp | 0.1708 | WSCP | -0.0064 |
| BE | knn, mlp | 0.1676 | WSCP | +0.0013 |
| AD | lr, xgb | 0.1513 | WSCP | -0.0256 |
| BD | knn, xgb | 0.1485 | WSCP | -0.0173 |
| DE | xgb, mlp | 0.0210 | WRCDS | +0.0038 |
| AB | lr, knn | 0.0153 | WRCDS | +0.0224 |

## Notes

- 7,890 manifolds in the list; the 22 whose Hodge numbers are not recorded and the 59 whose Hodge number is seen fewer than 25 times (h11 of 1, 14, 15, 16 or 19) are left out, which leaves 7,809 manifolds and 12 values of h11, about 1% of the list set aside.
- The published numbers come from training on 30% and on 70% of the list; both are reproduced above with our neural network on all four descriptions pooled, so the paper's figure and ours are on the same footing before CFA is brought in.
- h^(1,1) equals the number of projective spaces for 62% of the list, so the size view alone is a strong scoring system; this is why the published work treats the matrix itself as the interesting input.
- The rows and columns of a configuration matrix can be permuted without changing the manifold, so the padded matrix holds one arbitrary ordering of each; the row and column degree views are sorted, and so do not depend on the ordering.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

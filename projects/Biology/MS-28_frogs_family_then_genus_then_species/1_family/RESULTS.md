# MS-28: Frogs: family, then genus, then species, step 1 of 3: family

Run 2026-12-13 08:28 (0.01 min). 7,195 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a hierarchical classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by species), whole groups on one side; the same items are test items in every step: 5,737 training items and 1,458 test items (22 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6040; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.8412, test **0.9458**.
- CFA's choice (chosen on training): **WSCDS of ABCD** (logistic regression, nearest neighbours, SVM (RBF kernel), XGBoost): training 0.8423, test **0.9417**.
- No skill on the test part (the training class shares): 0.6550.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0082, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9465 (neural network (MLP)), best combination 0.9582 (WSCDS of ACE).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.0188** (sd 0.0276); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.16, p = 0.272: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+knn+svm+xgb, test 0.9417; difference [-0.0082, +0.0000]: no gain shown.

On the test part, 23 of 156 combinations score better than the best single model, and 27 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 26 | 4 of 26 |
| Diversity strength | 7 of 26 | 2 of 26 |
| Performance | 4 of 26 | 2 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9458 (svm (ASC)) | mean 0.9330, range 0.8736 to 0.9465 |
| CFA's choice, test | 0.9417 (WSCDS of lr+knn+svm+xgb) | mean 0.9141, range 0.8743 to 0.9417 |
| CFA minus best single | -0.0041, 95% CI [-0.0082, +0.0000] | mean -0.0188, sd 0.0276, range -0.0542 to +0.0232 |
| Verdict | no gain shown | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 4, worse: 6 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.16, p = 0.272: no gain shown |

Between splits the best single model's test accuracy moved over 0.0728 and the difference over 0.0774 (one split's 95% interval is 0.0153 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9458 | yes | WSCDS of lr+knn+svm+xgb | 0.9417 | -0.0041 [-0.0082, +0.0000] | no gain shown | 5 of 10 | 15% |
| 1 | svm (ASC): 0.9458 | yes | ARC of knn+svm | 0.8971 | -0.0487 [-0.0624, -0.0363] | worse than the best single model | 5 of 10 | 4% |
| 2 | svm (ASC): 0.9458 | yes | WSCDS of lr+knn+svm+xgb | 0.9417 | -0.0041 [-0.0089, +0.0007] | no gain shown | 5 of 10 | 5% |
| 3 | svm (ASC): 0.9465 | yes | ARC of knn+svm | 0.8936 | -0.0528 [-0.0666, -0.0398] | worse than the best single model | 5 of 10 | 13% |
| 4 | svm (ASC): 0.9465 | yes | WSCDS of lr+knn+svm+xgb | 0.9417 | -0.0048 [-0.0096, -0.0007] | worse than the best single model | 5 of 10 | 24% |
| 5 | svm (ASC): 0.9465 | yes | WRCDS of knn+svm+mlp | 0.8922 | -0.0542 [-0.0673, -0.0412] | worse than the best single model | 5 of 10 | 1% |
| 6 | knn (ASC): 0.8736 | yes | ARC of knn+svm | 0.8969 | +0.0232 [+0.0157, +0.0314] | beat the best single model | 5 of 10 | 93% |
| 7 | knn (ASC): 0.8736 | yes | WRCDS of knn+svm | 0.8743 | +0.0007 [+0.0000, +0.0020] | no gain shown | 5 of 10 | 88% |
| 8 | svm (ASC): 0.9465 | yes | ARC of knn+svm | 0.8936 | -0.0528 [-0.0666, -0.0391] | worse than the best single model | 5 of 10 | 1% |
| 9 | svm (ASC): 0.9465 | yes | WSCDS of lr+knn+svm+xgb | 0.9410 | -0.0055 [-0.0103, -0.0014] | worse than the best single model | 5 of 10 | 3% |
| 10 | svm (ASC): 0.9458 | yes | WSCDS of lr+knn+svm+xgb | 0.9417 | -0.0041 [-0.0089, +0.0000] | no gain shown | 5 of 10 | 6% |

## Beside the paper's numbers

| | Value |
|---|---|
| Colonna et al. 2016: family level of their hierarchical classifier; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9458 |
| Ours: CFA's choice, chosen on training (test part) | 0.9417 |
| Ours over 11 splits: best single, mean | 0.9330 |
| Ours over 11 splits: CFA's choice, mean | 0.9141 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.8412 | 0.9458 | [0.9342, 0.9582] | - |
| cfa | WSCDS of lr, knn, svm, xgb | 0.8423 | 0.9417 | [0.9294, 0.9534] | [-0.0082, +0.0000] no gain shown |
| type:ASC | ASC of knn, svm, xgb | 0.8409 | 0.8930 | [0.8772, 0.9074] | [-0.0652, -0.0412] worse than the best single model |
| type:ARC | ARC of svm, xgb | 0.8417 | 0.9033 | [0.8875, 0.9177] | [-0.0549, -0.0322] worse than the best single model |
| type:WSCDS | WSCDS of lr, knn, svm, xgb | 0.8423 | 0.9417 | [0.9294, 0.9534] | [-0.0082, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb | 0.8388 | 0.8861 | [0.8690, 0.9012] | [-0.0727, -0.0466] worse than the best single model |
| type:WSCP | WSCP of knn, svm, xgb | 0.8410 | 0.8930 | [0.8772, 0.9074] | [-0.0652, -0.0412] worse than the best single model |
| type:WRCP | WRCP of knn, svm, xgb | 0.8388 | 0.8861 | [0.8690, 0.9012] | [-0.0727, -0.0466] worse than the best single model |
| k2 | ARC of svm, xgb | 0.8417 | 0.9033 | [0.8875, 0.9177] | [-0.0549, -0.0322] worse than the best single model |
| k3 | WSCDS of knn, svm, xgb | 0.8417 | 0.9307 | [0.9177, 0.9431] | [-0.0226, -0.0089] worse than the best single model |
| k4 | WSCDS of lr, knn, svm, xgb | 0.8423 | 0.9417 | [0.9294, 0.9534] | [-0.0082, +0.0000] no gain shown |
| k5 | WSCDS of lr, knn, svm, xgb, mlp | 0.8388 | 0.9479 | [0.9355, 0.9595] | [-0.0007, +0.0055] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7964 | 0.7964 | 0.8985 | 0.8985 | yes | A | 1.0 |
| nearest neighbours | neighbours | 0.8285 | 0.8285 | 0.8772 | 0.8772 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8412 | 0.8412 | 0.9458 | 0.9458 | yes | C | 0.7 |
| XGBoost | boosted trees | 0.8313 | 0.8313 | 0.8436 | 0.8436 | yes | D | 8.5 |
| neural network (MLP) | neural network | 0.8250 | 0.8250 | 0.9465 | 0.9465 | yes | E | 8.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | knn (ASC): 0.5485 | ARC of knn+svm: 0.6004 | [+0.0338, +0.0718] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.2216 | WSCDS | -0.0089 |
| CD | svm, xgb | 0.2193 | ARC | -0.0425 |
| CE | svm, mlp | 0.2154 | WSCDS | +0.0014 |
| AC | lr, svm | 0.1871 | WSCDS | +0.0041 |
| BE | knn, mlp | 0.0800 | ASC | -0.0508 |
| AE | lr, mlp | 0.0663 | ASC | -0.0027 |
| AB | lr, knn | 0.0546 | WSCDS | -0.0123 |
| DE | xgb, mlp | 0.0464 | WSCP | -0.0151 |
| AD | lr, xgb | 0.0461 | WRCDS | -0.0446 |
| BD | knn, xgb | 0.0422 | ARC | +0.0048 |

## In the chain

Step 1 of 3. Scores passed on from earlier steps: none (first step).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCDS of lr+knn+svm+xgb | 0.9417 |
| best single passed on, best single here | SVM (RBF kernel) (ASC) | 0.9458 |

Difference (+ = the CFA chain better), 95% interval [-0.0082, +0.0000]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 2, behind in 9, mean difference -0.0188; corrected resampled t-test p = 0.272: **no gain shown**.

## Notes

- Step 1 of a 3-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): none (first step). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- 60 recordings; some genera and species have only 3 to 5, so a class can be missing from a training fold (the models then give it 0) or from the test part.
- Papers that split syllables at random report accuracies near 99%; splits by recording are much harder and not comparable with them (see BIO-08).
- Each step predicts its own level; the steps' answers are not forced to agree (a species may be predicted under another genus than the one step 2 chose).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

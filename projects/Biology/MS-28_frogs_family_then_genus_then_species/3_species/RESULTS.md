# MS-28: Frogs: family, then genus, then species, step 3 of 3: species

Run 2026-12-13 08:28 (0.01 min). 7,195 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a hierarchical classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by species), whole groups on one side; the same items are test items in every step: 5,737 training items and 1,458 test items (34 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4872; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (nearest neighbours) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **nearest neighbours** (score form): training 0.8400, test **0.8937**.
- CFA's choice (chosen on training): **WRCDS of BE** (nearest neighbours, neural network (MLP)): training 0.8428, test **0.9163**.
- No skill on the test part (the training class shares): 0.4684.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0137, +0.0322]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9280 (SVM (RBF kernel)), best combination 0.9300 (ARC of BC).
- Over all 11 splits: CFA's choice ahead in **8**, tied in 0, behind in 3; mean difference **+0.0033** (sd 0.0216); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.26, p = 0.800: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of knn+mlp, test 0.9163; difference [+0.0137, +0.0322]: beat the best single model.

On the test part, 133 of 156 combinations score better than the best single model, and 42 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 22 of 26 | 22 of 26 |
| Diversity strength | 22 of 26 | 21 of 26 |
| Performance | 23 of 26 | 23 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8937 (knn (ASC)) | mean 0.8686, range 0.8429 to 0.8937 |
| CFA's choice, test | 0.9163 (WRCDS of knn+mlp) | mean 0.8719, range 0.8258 to 0.9163 |
| CFA minus best single | +0.0226, 95% CI [+0.0137, +0.0322] | mean +0.0033, sd 0.0216, range -0.0391 to +0.0444 |
| Verdict | beat the best single model | CFA ahead in 8, tied in 0, behind in 3 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 5, no gain shown: 3, worse: 3 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.26, p = 0.800: no gain shown |

Between splits the best single model's test accuracy moved over 0.0508 and the difference over 0.0835 (one split's 95% interval is 0.0204 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | knn (ASC): 0.8937 | yes | WRCDS of knn+mlp | 0.9163 | +0.0226 [+0.0137, +0.0322] | beat the best single model | 5 of 10 | 85% |
| 1 | knn (ASC): 0.8546 | yes | WSCP of knn+xgb+mlp | 0.8656 | +0.0110 [+0.0027, +0.0192] | beat the best single model | 5 of 10 | 97% |
| 2 | knn (ASC): 0.8649 | yes | WRCDS of lr+knn | 0.8663 | +0.0014 [-0.0158, +0.0199] | no gain shown | 5 of 10 | 78% |
| 3 | knn (ASC): 0.8572 | yes | WRCDS of knn+mlp | 0.8662 | +0.0089 [+0.0027, +0.0151] | beat the best single model | 6 of 10 | 89% |
| 4 | knn (ASC): 0.8895 | yes | WRCDS of knn+mlp | 0.8950 | +0.0055 [-0.0027, +0.0137] | no gain shown | 5 of 10 | 21% |
| 5 | knn (ASC): 0.8566 | yes | WRCDS of knn+xgb | 0.8627 | +0.0062 [-0.0034, +0.0165] | no gain shown | 6 of 10 | 96% |
| 6 | knn (ASC): 0.8593 | yes | WRCDS of lr+knn+mlp | 0.9037 | +0.0444 [+0.0301, +0.0601] | beat the best single model | 6 of 10 | 91% |
| 7 | svm (ASC): 0.8429 | yes | WRCDS of lr+knn+xgb | 0.8258 | -0.0171 [-0.0280, -0.0082] | worse than the best single model | 5 of 10 | 51% |
| 8 | knn (ASC): 0.8579 | yes | WRCDS of knn+mlp | 0.8634 | +0.0055 [+0.0014, +0.0096] | beat the best single model | 6 of 10 | 68% |
| 9 | knn (ASC): 0.8868 | yes | WRCP of lr+knn | 0.8476 | -0.0391 [-0.0556, -0.0220] | worse than the best single model | 5 of 10 | 48% |
| 10 | knn (ASC): 0.8909 | yes | WRCDS of knn+mlp | 0.8779 | -0.0130 [-0.0199, -0.0069] | worse than the best single model | 5 of 10 | 7% |

## Beside the paper's numbers

| | Value |
|---|---|
| Colonna et al. 2016: species level of their hierarchical classifier; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.8937 |
| Ours: CFA's choice, chosen on training (test part) | 0.9163 |
| Ours over 11 splits: best single, mean | 0.8686 |
| Ours over 11 splits: CFA's choice, mean | 0.8719 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of knn | 0.8400 | 0.8937 | [0.8779, 0.9081] | - |
| cfa | WRCDS of knn, mlp | 0.8428 | 0.9163 | [0.9019, 0.9300] | [+0.0137, +0.0322] beat the best single model |
| type:ASC | ASC of knn, xgb | 0.8386 | 0.9108 | [0.8951, 0.9252] | [+0.0062, +0.0281] beat the best single model |
| type:ARC | ARC of knn, mlp | 0.8377 | 0.9198 | [0.9053, 0.9335] | [+0.0144, +0.0371] beat the best single model |
| type:WSCDS | WSCDS of knn, xgb | 0.8363 | 0.9053 | [0.8889, 0.9211] | [-0.0007, +0.0247] no gain shown |
| type:WRCDS | WRCDS of knn, mlp | 0.8428 | 0.9163 | [0.9019, 0.9300] | [+0.0137, +0.0322] beat the best single model |
| type:WSCP | WSCP of knn, xgb | 0.8389 | 0.9095 | [0.8937, 0.9246] | [+0.0055, +0.0267] beat the best single model |
| type:WRCP | WRCP of knn, svm, mlp | 0.8334 | 0.9239 | [0.9102, 0.9390] | [+0.0185, +0.0432] beat the best single model |
| k2 | WRCDS of knn, mlp | 0.8428 | 0.9163 | [0.9019, 0.9300] | [+0.0137, +0.0322] beat the best single model |
| k3 | ASC of knn, svm, xgb | 0.8367 | 0.9239 | [0.9102, 0.9376] | [+0.0185, +0.0432] beat the best single model |
| k4 | ARC of lr, knn, svm, xgb | 0.8355 | 0.9143 | [0.8992, 0.9301] | [+0.0069, +0.0350] beat the best single model |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.8323 | 0.9156 | [0.8999, 0.9314] | [+0.0089, +0.0364] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8046 | 0.8046 | 0.8477 | 0.8477 | yes | A | 3.5 |
| nearest neighbours | neighbours | 0.8400 | 0.8400 | 0.8937 | 0.8937 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.8294 | 0.8294 | 0.9280 | 0.9280 | yes | C | 1.1 |
| XGBoost | boosted trees | 0.8172 | 0.8172 | 0.8903 | 0.8903 | yes | D | 17.3 |
| neural network (MLP) | neural network | 0.8152 | 0.8152 | 0.8999 | 0.8999 | yes | E | 7.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | knn (ASC): 0.5984 | WRCDS of knn+mlp: 0.6149 | [+0.0055, +0.0278] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.3254 | WSCDS | -0.0027 |
| CD | svm, xgb | 0.3236 | WSCDS | -0.0021 |
| BC | knn, svm | 0.3236 | WRCDS | -0.0350 |
| AC | lr, svm | 0.3154 | WSCDS | -0.0027 |
| DE | xgb, mlp | 0.0762 | WSCDS | +0.0014 |
| AD | lr, xgb | 0.0618 | WSCP | -0.0123 |
| BD | knn, xgb | 0.0489 | WSCP | +0.0158 |
| BE | knn, mlp | 0.0305 | WRCDS | +0.0165 |
| AB | lr, knn | 0.0226 | ARC | -0.0048 |
| AE | lr, mlp | 0.0214 | ARC | -0.0123 |

## In the chain

Step 3 of 3. Scores passed on from earlier steps: 1_family score (CFA): Leptodactylidae, 1_family score (CFA): Hylidae, 1_family score (CFA): Dendrobatidae, 1_family score (CFA): Bufonidae, 2_genus score (CFA): Adenomera, 2_genus score (CFA): Hypsiboas, 2_genus score (CFA): Ameerega, 2_genus score (CFA): Dendropsophus, 2_genus score (CFA): Leptodactylus, 2_genus score (CFA): Scinax, 2_genus score (CFA): Osteocephalus, 2_genus score (CFA): Rhinella.

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WRCDS of knn+mlp | 0.9163 |
| best single passed on, best single here | nearest neighbours (ASC) | 0.8868 |

Difference (+ = the CFA chain better), 95% interval [+0.0185, +0.0405]: **beat the best single model**.

Over 11 splits (each with its own chain): the CFA chain ahead in 3, behind in 8, mean difference -0.0077; corrected resampled t-test p = 0.768: **no gain shown**.

## Notes

- Step 3 of a 3-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): 1_family score (CFA): Leptodactylidae, 1_family score (CFA): Hylidae, 1_family score (CFA): Dendrobatidae, 1_family score (CFA): Bufonidae, 2_genus score (CFA): Adenomera, 2_genus score (CFA): Hypsiboas, 2_genus score (CFA): Ameerega, 2_genus score (CFA): Dendropsophus, 2_genus score (CFA): Leptodactylus, 2_genus score (CFA): Scinax, 2_genus score (CFA): Osteocephalus, 2_genus score (CFA): Rhinella. On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- 60 recordings; some genera and species have only 3 to 5, so a class can be missing from a training fold (the models then give it 0) or from the test part.
- Papers that split syllables at random report accuracies near 99%; splits by recording are much harder and not comparable with them (see BIO-08).
- Each step predicts its own level; the steps' answers are not forced to agree (a species may be predicted under another genus than the one step 2 chose).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

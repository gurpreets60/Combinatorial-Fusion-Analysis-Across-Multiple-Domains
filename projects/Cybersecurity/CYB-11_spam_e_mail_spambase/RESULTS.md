# CYB-11: Spam e-mail (Spambase)

Run 2026-12-13 06:31 (1.47 min). 4,601 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Xu et al. (2026). Diversity-aware ensemble of quantum-classical models via combinatorial fusion. arXiv:2610.13808 (the data: Hopkins M., Reeber E., Forman G., Suermondt J. (1999), Spambase, UCI)

## What was done, in order

1. **Split.** One random split (seed 0): 3,680 training items and 921 test items (57 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6060; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.
7. **Xu et al.'s protocol** replicated on 10 random 70/15/15 splits (below).

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9557, test **0.9587**.
- CFA's choice (chosen on training): **WSCDS of BD** (nearest neighbours, XGBoost): training 0.9592, test **0.9587**.
- No skill on the test part (the training class shares): 0.6059.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0076, +0.0076]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9587 (XGBoost), best combination 0.9620 (WSCP of CDE).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 1, behind in 4; mean difference **-0.0004** (sd 0.0042); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.16, p = 0.874: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+xgb, test 0.9587; difference [-0.0076, +0.0076]: no gain shown.

On the test part, 13 of 156 combinations score better than the best single model, and 23 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 26 | 1 of 26 |
| Diversity strength | 2 of 26 | 1 of 26 |
| Performance | 4 of 26 | 2 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9587 (xgb (ASC)) | mean 0.9551, range 0.9479 to 0.9620 |
| CFA's choice, test | 0.9587 (WSCDS of knn+xgb) | mean 0.9547, range 0.9446 to 0.9642 |
| CFA minus best single | +0.0000, 95% CI [-0.0076, +0.0076] | mean -0.0004, sd 0.0042, range -0.0098 to +0.0043 |
| Verdict | no gain shown | CFA ahead in 6, tied in 1, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.16, p = 0.874: no gain shown |

Between splits the best single model's test accuracy moved over 0.0141 and the difference over 0.0141 (one split's 95% interval is 0.0175 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9587 | yes | WSCDS of knn+xgb | 0.9587 | +0.0000 [-0.0076, +0.0076] | no gain shown | 5 of 10 | 8% |
| 1 | xgb (ASC): 0.9544 | yes | WSCP of svm+xgb+mlp | 0.9511 | -0.0033 [-0.0130, +0.0065] | no gain shown | 5 of 10 | 10% |
| 2 | xgb (ASC): 0.9501 | yes | WSCP of knn+xgb | 0.9544 | +0.0043 [-0.0054, +0.0141] | no gain shown | 5 of 10 | 32% |
| 3 | xgb (ASC): 0.9544 | yes | WSCDS of knn+xgb | 0.9566 | +0.0022 [-0.0054, +0.0098] | no gain shown | 5 of 10 | 24% |
| 4 | xgb (ASC): 0.9479 | yes | ASC of knn+xgb | 0.9501 | +0.0022 [-0.0076, +0.0141] | no gain shown | 5 of 10 | 8% |
| 5 | xgb (ASC): 0.9533 | yes | WSCDS of svm+xgb | 0.9566 | +0.0033 [-0.0033, +0.0098] | no gain shown | 5 of 10 | 8% |
| 6 | xgb (ASC): 0.9609 | yes | ASC of knn+xgb | 0.9587 | -0.0022 [-0.0109, +0.0054] | no gain shown | 5 of 10 | 0% |
| 7 | xgb (ASC): 0.9577 | yes | WSCDS of knn+xgb | 0.9587 | +0.0011 [-0.0065, +0.0087] | no gain shown | 5 of 10 | 6% |
| 8 | xgb (ASC): 0.9620 | yes | WSCDS of knn+xgb | 0.9642 | +0.0022 [-0.0054, +0.0109] | no gain shown | 5 of 10 | 1% |
| 9 | xgb (ASC): 0.9490 | yes | WSCDS of knn+xgb | 0.9446 | -0.0043 [-0.0152, +0.0065] | no gain shown | 5 of 10 | 0% |
| 10 | xgb (ASC): 0.9577 | yes | WSCDS of knn+xgb | 0.9479 | -0.0098 [-0.0195, -0.0011] | worse than the best single model | 5 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Xu et al. 2026: best single model (MLP), one stratified 70/15/15 split, accuracy | 0.9349 |
| ... best CFA combination (MLP + a quantum circuit) | 0.9407 |
| Ours: best single, chosen on training (test part) | 0.9587 |
| Ours: CFA's choice, chosen on training (test part) | 0.9587 |
| Ours over 11 splits: best single, mean | 0.9551 |
| Ours over 11 splits: CFA's choice, mean | 0.9547 |

## Xu et al.'s protocol with our classical models (10 random 70/15/15 splits)

Each model fitted once on 70%; scales, ranks, cognitive diversity, performance and the five selected models from the 15% validation part; the 156 combinations scored on the 15% test part (691 items).

| | mean accuracy (sd) |
|---|---|
| Best of the five selected models, found on the test part | 0.9521 (0.0083) |
| Best of the combinations, found on the test part | 0.9557 (0.0070) |
| Best single model chosen on the validation part | 0.9498 (0.0125) |
| CFA's combination chosen on the validation part | 0.9543 (0.0079) |

Found on the test part, the best combination beat the best selected model in 9 of 10 splits (mean gain +0.0036). Chosen honestly on the validation part, CFA's combination beat the best single model in 9 of 10 splits (mean gain +0.0045, sd 0.0050). The best combination found on the test part ranged from 0.9407 to 0.9638 across splits. The first comparison favours the combinations: 156 tries against 5.

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9557 | 0.9587 | [0.9457, 0.9696] | - |
| cfa | WSCDS of knn, xgb | 0.9592 | 0.9587 | [0.9468, 0.9707] | [-0.0076, +0.0076] no gain shown |
| type:ASC | ASC of knn, xgb | 0.9571 | 0.9577 | [0.9446, 0.9696] | [-0.0098, +0.0065] no gain shown |
| type:ARC | ARC of knn, xgb, mlp | 0.9516 | 0.9566 | [0.9435, 0.9696] | [-0.0130, +0.0087] no gain shown |
| type:WSCDS | WSCDS of knn, xgb | 0.9592 | 0.9587 | [0.9468, 0.9707] | [-0.0076, +0.0076] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.9522 | 0.9555 | [0.9425, 0.9685] | [-0.0109, +0.0043] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.9579 | 0.9577 | [0.9446, 0.9696] | [-0.0098, +0.0065] no gain shown |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9516 | 0.9566 | [0.9435, 0.9696] | [-0.0130, +0.0087] no gain shown |
| k2 | WSCDS of knn, xgb | 0.9592 | 0.9587 | [0.9468, 0.9707] | [-0.0076, +0.0076] no gain shown |
| k3 | WSCP of knn, svm, xgb | 0.9546 | 0.9577 | [0.9446, 0.9696] | [-0.0098, +0.0076] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9508 | 0.9598 | [0.9468, 0.9729] | [-0.0087, +0.0109] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9486 | 0.9587 | [0.9457, 0.9718] | [-0.0098, +0.0098] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9307 | 0.9307 | 0.9349 | 0.9349 | yes | A | 0.1 |
| nearest neighbours | neighbours | 0.9242 | 0.9242 | 0.9229 | 0.9229 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.9337 | 0.9337 | 0.9457 | 0.9457 | yes | C | 0.9 |
| XGBoost | boosted trees | 0.9557 | 0.9557 | 0.9587 | 0.9587 | yes | D | 2.3 |
| neural network (MLP) | neural network | 0.9408 | 0.9408 | 0.9522 | 0.9522 | yes | E | 5.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9891 | ARC of knn+xgb+mlp: 0.9889 | [-0.0024, +0.0023] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2938 | ASC | +0.0000 |
| CE | svm, mlp | 0.2848 | WSCDS | +0.0033 |
| AC | lr, svm | 0.2472 | ARC | -0.0087 |
| BC | knn, svm | 0.2359 | WSCDS | -0.0109 |
| BD | knn, xgb | 0.0985 | WSCDS | +0.0000 |
| BE | knn, mlp | 0.0827 | WSCDS | -0.0033 |
| AD | lr, xgb | 0.0769 | WSCDS | -0.0011 |
| AE | lr, mlp | 0.0604 | WSCDS | -0.0043 |
| AB | lr, knn | 0.0237 | WSCDS | +0.0011 |
| DE | xgb, mlp | 0.0215 | WSCDS | +0.0022 |

## Notes

- Xu et al.'s pool has 29 classical models and quantum circuits; ours has five classical models, so their protocol below is replicated with ours.
- 4,601 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

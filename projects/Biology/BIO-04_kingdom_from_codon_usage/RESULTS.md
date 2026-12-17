# BIO-04: Kingdom from codon usage

Run 2026-12-13 06:01 (10.61 min). 12,962 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Khomtchouk B.B. (2020). Codon usage bias levels predict taxonomic identity and genetic composition. bioRxiv 2020.10.26.356295 (5-fold cross-validation on an 80% training part)

## What was done, in order

1. **Split.** One random split (seed 0): 10,369 training items and 2,593 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5298; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9654, test **0.9680**.
- CFA's choice (chosen on training): **WSCDS of BDE** (nearest neighbours, XGBoost, neural network (MLP)): training 0.9684, test **0.9757**.
- No skill on the test part (the training class shares): 0.5299.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0035, +0.0120]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9680 (neural network (MLP)), best combination 0.9757 (ASC of BDE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0155** (sd 0.0125); corrected resampled t-test (Nadeau & Bengio 2003): t = 2.13, p = 0.059: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of knn+xgb+mlp, test 0.9757; difference [+0.0035, +0.0120]: beat the best single model.

On the test part, 23 of 156 combinations score better than the best single model, and 38 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 1 of 26 |
| Diversity strength | 5 of 26 | 3 of 26 |
| Performance | 5 of 26 | 3 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9680 (mlp (ASC)) | mean 0.9545, range 0.9398 to 0.9688 |
| CFA's choice, test | 0.9757 (WSCDS of knn+xgb+mlp) | mean 0.9700, range 0.9661 to 0.9757 |
| CFA minus best single | +0.0077, 95% CI [+0.0035, +0.0120] | mean +0.0155, sd 0.0125, range +0.0012 to +0.0347 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 8, no gain shown: 3, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 2.13, p = 0.059: no gain shown |

Between splits the best single model's test accuracy moved over 0.0289 and the difference over 0.0336 (one split's 95% interval is 0.0112 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.9680 | yes | WSCDS of knn+xgb+mlp | 0.9757 | +0.0077 [+0.0035, +0.0120] | beat the best single model | 5 of 10 | 15% |
| 1 | mlp (ASC): 0.9622 | yes | WSCDS of knn+xgb+mlp | 0.9661 | +0.0039 [-0.0015, +0.0096] | no gain shown | 9 of 10 | 11% |
| 2 | mlp (ASC): 0.9645 | yes | WSCDS of knn+mlp | 0.9707 | +0.0062 [+0.0023, +0.0100] | beat the best single model | 5 of 10 | 27% |
| 3 | svm (ASC): 0.9414 | yes | ASC of knn+svm+xgb+mlp | 0.9661 | +0.0247 [+0.0185, +0.0309] | beat the best single model | 5 of 10 | 94% |
| 4 | mlp (ASC): 0.9583 | yes | ASC of knn+xgb+mlp | 0.9664 | +0.0081 [+0.0031, +0.0131] | beat the best single model | 5 of 10 | 39% |
| 5 | mlp (ASC): 0.9661 | yes | WSCDS of knn+xgb+mlp | 0.9691 | +0.0031 [-0.0019, +0.0081] | no gain shown | 5 of 10 | 17% |
| 6 | svm (ASC): 0.9398 | yes | WSCDS of knn+xgb+mlp | 0.9745 | +0.0347 [+0.0266, +0.0420] | beat the best single model | 5 of 10 | 93% |
| 7 | svm (ASC): 0.9414 | yes | ASC of knn+xgb+mlp | 0.9711 | +0.0297 [+0.0239, +0.0363] | beat the best single model | 5 of 10 | 92% |
| 8 | svm (ASC): 0.9441 | yes | ASC of knn+svm+xgb+mlp | 0.9695 | +0.0255 [+0.0185, +0.0320] | beat the best single model | 5 of 10 | 93% |
| 9 | svm (ASC): 0.9449 | yes | WSCDS of knn+xgb+mlp | 0.9707 | +0.0258 [+0.0185, +0.0328] | beat the best single model | 5 of 10 | 92% |
| 10 | mlp (ASC): 0.9688 | yes | WSCDS of knn+xgb+mlp | 0.9699 | +0.0012 [-0.0027, +0.0050] | no gain shown | 5 of 10 | 6% |

## Beside the paper's numbers

| | Value |
|---|---|
| Khomtchouk 2020, 1-nearest neighbour (best of five), accuracy | 0.966 |
| ... its macro F1 | 0.8611 |
| Khomtchouk 2020, random forest, accuracy | 0.9298 |
| Reproduced here: our knn, 5-fold cross-validation (their set-up, all rows) | accuracy 0.9504 (sd 0.0074), macro F1 0.8764 (sd 0.0254) |
| Reproduced here: our rf, 5-fold cross-validation (their set-up, all rows) | accuracy 0.9464 (sd 0.0046), macro F1 0.8218 (sd 0.0195) |
| Ours: best single, chosen on training (test part) | 0.9680 |
| Ours: CFA's choice, chosen on training (test part) | 0.9757 |
| Ours over 11 splits: best single, mean | 0.9545 |
| Ours over 11 splits: CFA's choice, mean | 0.9700 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9654 | 0.9680 | [0.9610, 0.9745] | - |
| cfa | WSCDS of knn, xgb, mlp | 0.9684 | 0.9757 | [0.9695, 0.9815] | [+0.0035, +0.0120] beat the best single model |
| type:ASC | ASC of knn, xgb, mlp | 0.9678 | 0.9757 | [0.9695, 0.9815] | [+0.0035, +0.0123] beat the best single model |
| type:ARC | ARC of svm, xgb, mlp | 0.9676 | 0.9661 | [0.9583, 0.9730] | [-0.0066, +0.0023] no gain shown |
| type:WSCDS | WSCDS of knn, xgb, mlp | 0.9684 | 0.9757 | [0.9695, 0.9815] | [+0.0035, +0.0120] beat the best single model |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.9675 | 0.9661 | [0.9583, 0.9730] | [-0.0066, +0.0023] no gain shown |
| type:WSCP | WSCP of knn, mlp | 0.9679 | 0.9718 | [0.9653, 0.9780] | [+0.0004, +0.0077] beat the best single model |
| type:WRCP | WRCP of svm, xgb, mlp | 0.9671 | 0.9653 | [0.9576, 0.9722] | [-0.0077, +0.0015] no gain shown |
| k2 | WSCDS of knn, mlp | 0.9679 | 0.9718 | [0.9653, 0.9780] | [+0.0004, +0.0077] beat the best single model |
| k3 | WSCDS of knn, xgb, mlp | 0.9684 | 0.9757 | [0.9695, 0.9815] | [+0.0035, +0.0120] beat the best single model |
| k4 | WSCP of knn, svm, xgb, mlp | 0.9672 | 0.9695 | [0.9626, 0.9757] | [-0.0031, +0.0058] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9665 | 0.9645 | [0.9572, 0.9715] | [-0.0089, +0.0015] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9206 | 0.9206 | 0.9294 | 0.9294 | yes | A | 7.2 |
| nearest neighbours | neighbours | 0.9432 | 0.9432 | 0.9533 | 0.9533 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.9630 | 0.9630 | 0.9437 | 0.9437 | yes | C | 11.0 |
| XGBoost | boosted trees | 0.9626 | 0.9626 | 0.9661 | 0.9661 | yes | D | 26.4 |
| neural network (MLP) | neural network | 0.9654 | 0.9654 | 0.9680 | 0.9680 | yes | E | 7.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.8916 | WSCDS of knn+xgb+mlp: 0.9091 | [-0.0011, +0.0358] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.2525 | ASC | -0.0015 |
| CD | svm, xgb | 0.2470 | ASC | -0.0062 |
| BC | knn, svm | 0.2417 | WSCDS | -0.0015 |
| AC | lr, svm | 0.2176 | WSCDS | -0.0004 |
| BE | knn, mlp | 0.1256 | WSCDS | +0.0039 |
| AE | lr, mlp | 0.1243 | WSCDS | -0.0042 |
| AD | lr, xgb | 0.1034 | WRCDS | -0.0023 |
| BD | knn, xgb | 0.1033 | WSCP | +0.0012 |
| AB | lr, knn | 0.0351 | WSCDS | +0.0027 |
| DE | xgb, mlp | 0.0244 | WSCDS | +0.0019 |

## Notes

- The paper's best nearest-neighbour model uses 1 neighbour; ours uses 15 (weighted by distance), as in every project.
- Two genomes with text in a codon column are left out (12,962 remain; the paper reports 12,964).
- 126 archaea: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

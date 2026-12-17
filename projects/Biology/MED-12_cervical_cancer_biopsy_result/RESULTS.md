# MED-12: Cervical-cancer biopsy result

Run 2026-12-13 05:57 (0.7 min). 858 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Fernandes K., Cardoso J.S., Fernandes J. (2017). Transfer learning with partial observability applied to cervical cancer screening. Pattern Recognition and Image Analysis (IbPRIA 2017), Lecture Notes in Computer Science 10255, 243-250

## What was done, in order

1. **Split.** One random split (seed 0): 686 training items and 172 test items (32 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 4 of 5 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.6344, test **0.5302**.
- CFA's choice (chosen on training): **ARC of BC** (nearest neighbours, SVM (RBF kernel)): training 0.6448, test **0.6293**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0221, +0.2251]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8602 (neural network (MLP)), best combination 0.8735 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **-0.0066** (sd 0.1230); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.09, p = 0.928: **no gain shown**.
- Reference without the selection (all 4 models, 66 combinations): CFA's choice ARC of knn+svm, test 0.6293; difference [-0.0221, +0.2251]: no gain shown.

On the test part, 66 of 66 combinations score better than the best single model, and 18 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 11 | 11 of 11 |
| Diversity strength | 11 of 11 | 11 of 11 |
| Performance | 11 of 11 | 11 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5302 (svm (ASC)) | mean 0.6615, range 0.5110 to 0.8391 |
| CFA's choice, test | 0.6293 (ARC of knn+svm) | mean 0.6548, range 0.4314 to 0.8125 |
| CFA minus best single | +0.0991, 95% CI [-0.0221, +0.2251] | mean -0.0066, sd 0.1230, range -0.3419 to +0.1287 |
| Verdict | no gain shown | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.09, p = 0.928: no gain shown |

Between splits the best single model's test AUC moved over 0.3281 and the difference over 0.4706 (one split's 95% interval is 0.2470 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.5302 | yes | ARC of knn+svm | 0.6293 | +0.0991 [-0.0221, +0.2251] | no gain shown | 4 of 6 | 100% |
| 1 | svm (ASC): 0.5375 | yes | ARC of knn+svm | 0.6002 | +0.0627 [-0.0156, +0.1516] | no gain shown | 1 of 10 | 100% |
| 2 | knn (ASC): 0.5819 | yes | WSCP of lr+knn+svm+xgb+mlp | 0.6008 | +0.0189 [-0.0823, +0.1298] | no gain shown | 5 of 10 | 69% |
| 3 | svm (ASC): 0.6234 | yes | WSCDS of svm+xgb+mlp | 0.7521 | +0.1287 [-0.0920, +0.3532] | no gain shown | 5 of 10 | 98% |
| 4 | knn (ASC): 0.7346 | yes | WSCDS of knn+svm | 0.7612 | +0.0265 [-0.0840, +0.1555] | no gain shown | 5 of 10 | 53% |
| 5 | knn (ASC): 0.8391 | yes | WSCDS of lr+knn+svm+mlp | 0.8125 | -0.0265 [-0.1030, +0.0411] | no gain shown | 4 of 10 | 12% |
| 6 | knn (ASC): 0.7733 | yes | ASC of lr+mlp | 0.4314 | -0.3419 [-0.5142, -0.1532] | worse than the best single model | 5 of 10 | 11% |
| 7 | svm (ASC): 0.7798 | yes | WSCDS of svm+xgb | 0.7945 | +0.0147 [-0.1360, +0.1643] | no gain shown | 3 of 6 | 100% |
| 8 | knn (ASC): 0.5110 | no | WSCDS of svm+xgb+mlp | 0.4625 | -0.0486 [-0.1953, +0.1294] | no gain shown | 2 of 10 | 25% |
| 9 | knn (ASC): 0.7007 | yes | WSCP of lr+knn+xgb+mlp | 0.7075 | +0.0068 [-0.0644, +0.0892] | no gain shown | 5 of 10 | 48% |
| 10 | knn (ASC): 0.6646 | yes | ASC of knn+svm | 0.6510 | -0.0136 [-0.0774, +0.0451] | no gain shown | 2 of 10 | 38% |

## Beside the paper's numbers

| | Value |
|---|---|
| Fernandes et al. 2017: AUC for each of the four screening outcomes; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.5302 |
| Ours: CFA's choice, chosen on training (test part) | 0.6293 |
| Ours over 11 splits: best single, mean | 0.6615 |
| Ours over 11 splits: CFA's choice, mean | 0.6548 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.6344 | 0.5302 | [0.3010, 0.7833] | - |
| cfa | ARC of knn, svm | 0.6448 | 0.6293 | [0.4467, 0.8092] | [-0.0221, +0.2251] no gain shown |
| type:ASC | ASC of lr, knn, svm | 0.6237 | 0.8498 | [0.7532, 0.9352] | [+0.1155, +0.5256] beat the best single model |
| type:ARC | ARC of knn, svm | 0.6448 | 0.6293 | [0.4467, 0.8092] | [-0.0221, +0.2251] no gain shown |
| type:WSCDS | WSCDS of knn, svm | 0.6442 | 0.7420 | [0.5835, 0.8735] | [+0.0396, +0.3888] beat the best single model |
| type:WRCDS | WRCDS of knn, svm | 0.6426 | 0.6798 | [0.5056, 0.8338] | [-0.0342, +0.3368] no gain shown |
| type:WSCP | WSCP of lr, knn, svm | 0.6263 | 0.8487 | [0.7489, 0.9342] | [+0.1157, +0.5199] beat the best single model |
| type:WRCP | WRCP of knn, svm | 0.6447 | 0.6330 | [0.4530, 0.8083] | [-0.0220, +0.2348] no gain shown |
| k2 | ARC of knn, svm | 0.6448 | 0.6293 | [0.4467, 0.8092] | [-0.0221, +0.2251] no gain shown |
| k3 | WSCDS of lr, knn, svm | 0.6402 | 0.8289 | [0.7173, 0.9255] | [+0.1065, +0.4928] beat the best single model |
| k4 | WSCDS of lr, knn, svm, xgb | 0.6293 | 0.8069 | [0.6760, 0.9273] | [+0.0753, +0.4940] beat the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5711 | 0.5711 | 0.8566 | 0.8571 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.6049 | 0.6049 | 0.7369 | 0.7352 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.6344 | 0.6344 | 0.5302 | 0.5311 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.5502 | 0.5502 | 0.6815 | 0.6810 | yes | D | 0.7 |
| neural network (MLP) | neural network | 0.4453 | 0.4453 | 0.8600 | 0.8602 | no |  | 2.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | knn (ASC): 0.2386 | WSCP of lr+knn: 0.2697 | [-0.0749, +0.1769] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2028 | WSCDS | +0.0407 |
| BC | knn, svm | 0.1913 | ARC | -0.1076 |
| AC | lr, svm | 0.1816 | WSCDS | -0.1937 |
| BD | knn, xgb | 0.0598 | WRCDS | -0.0271 |
| AD | lr, xgb | 0.0531 | WRCDS | -0.0582 |
| AB | lr, knn | 0.0328 | ASC | +0.0169 |

## Notes

- 12% of the values are missing (women declined some questions); two columns (time since the first and the last STD diagnosis) are 92% missing. Numbers get the training median.
- 55 positive biopsies: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

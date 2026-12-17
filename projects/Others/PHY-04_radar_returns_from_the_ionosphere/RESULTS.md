# PHY-04: Radar returns from the ionosphere

Run 2026-12-13 07:17 (0.38 min). 351 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Xu et al. (2026). Diversity-aware ensemble of quantum-classical models via combinatorial fusion. arXiv:2610.13808 (the data: Sigillito V.G., Wing S.P., Hutton L.V., Baker K.B. (1989), Johns Hopkins APL Technical Digest 10(3), 262-266)

## What was done, in order

1. **Split.** One random split (seed 0): 280 training items and 71 test items (33 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6393; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.
7. **Xu et al.'s protocol** replicated on 10 random 70/15/15 splits (below).

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.9536, test **0.9577**.
- CFA's choice (chosen on training): **ARC of CE** (SVM (RBF kernel), neural network (MLP)): training 0.9536, test **0.8873**.
- No skill on the test part (the training class shares): 0.6479.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1408, -0.0141]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9577 (SVM (RBF kernel)), best combination 0.9437 (ASC of AD).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 2, behind in 8; mean difference **-0.0179** (sd 0.0228); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.34, p = 0.210: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of svm+mlp, test 0.8873; difference [-0.1408, -0.0141]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9577 (svm (ASC)) | mean 0.9590, range 0.9155 to 1.0000 |
| CFA's choice, test | 0.8873 (ARC of svm+mlp) | mean 0.9411, range 0.8873 to 0.9859 |
| CFA minus best single | -0.0704, 95% CI [-0.1408, -0.0141] | mean -0.0179, sd 0.0228, range -0.0704 to +0.0141 |
| Verdict | worse than the best single model | CFA ahead in 1, tied in 2, behind in 8 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.34, p = 0.210: no gain shown |

Between splits the best single model's test accuracy moved over 0.0845 and the difference over 0.0845 (one split's 95% interval is 0.0730 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.9577 | yes | ARC of svm+mlp | 0.8873 | -0.0704 [-0.1408, -0.0141] | worse than the best single model | 5 of 10 | 0% |
| 1 | svm (ASC): 0.9577 | yes | ASC of svm+xgb+mlp | 0.9437 | -0.0141 [-0.0423, +0.0000] | no gain shown | 8 of 10 | 0% |
| 2 | svm (ASC): 0.9718 | yes | WSCDS of knn+svm | 0.9718 | +0.0000 [-0.0423, +0.0423] | no gain shown | 5 of 10 | 3% |
| 3 | svm (ASC): 0.9437 | yes | ARC of svm+xgb | 0.9437 | +0.0000 [-0.0423, +0.0423] | no gain shown | 4 of 10 | 13% |
| 4 | svm (ASC): 0.9577 | yes | WSCDS of svm+xgb+mlp | 0.9437 | -0.0141 [-0.0423, +0.0000] | no gain shown | 3 of 10 | 33% |
| 5 | svm (ASC): 0.9859 | yes | ARC of svm+xgb | 0.9577 | -0.0282 [-0.0845, +0.0282] | no gain shown | 5 of 10 | 6% |
| 6 | svm (ASC): 0.9296 | yes | WSCDS of svm+xgb | 0.9437 | +0.0141 [+0.0000, +0.0426] | no gain shown | 5 of 10 | 58% |
| 7 | svm (ASC): 0.9437 | yes | ASC of knn+svm | 0.9296 | -0.0141 [-0.0423, +0.0000] | no gain shown | 6 of 10 | 4% |
| 8 | svm (ASC): 1.0000 | yes | ARC of svm+xgb | 0.9859 | -0.0141 [-0.0423, +0.0000] | no gain shown | 6 of 10 | 0% |
| 9 | svm (ASC): 0.9859 | yes | ASC of xgb+mlp | 0.9437 | -0.0423 [-0.0986, +0.0000] | no gain shown | 9 of 10 | 0% |
| 10 | svm (ASC): 0.9155 | yes | WSCP of knn+svm | 0.9014 | -0.0141 [-0.0563, +0.0282] | no gain shown | 8 of 10 | 8% |

## Beside the paper's numbers

| | Value |
|---|---|
| Xu et al. 2026: best single model (GBM or SVM RBF), one stratified 70/15/15 split, accuracy | 0.9434 |
| ... best CFA combination (a quantum circuit + GBM + SVM RBF + AdaBoost, WSCDS) | 0.9811 |
| Ours: best single, chosen on training (test part) | 0.9577 |
| Ours: CFA's choice, chosen on training (test part) | 0.8873 |
| Ours over 11 splits: best single, mean | 0.9590 |
| Ours over 11 splits: CFA's choice, mean | 0.9411 |

## Xu et al.'s protocol with our classical models (10 random 70/15/15 splits)

Each model fitted once on 70%; scales, ranks, cognitive diversity, performance and the five selected models from the 15% validation part; the 156 combinations scored on the 15% test part (53 items).

| | mean accuracy (sd) |
|---|---|
| Best of the five selected models, found on the test part | 0.9453 (0.0288) |
| Best of the combinations, found on the test part | 0.9660 (0.0248) |
| Best single model chosen on the validation part | 0.9396 (0.0306) |
| CFA's combination chosen on the validation part | 0.9283 (0.0365) |

Found on the test part, the best combination beat the best selected model in 8 of 10 splits (mean gain +0.0208). Chosen honestly on the validation part, CFA's combination beat the best single model in 2 of 10 splits (mean gain -0.0113, sd 0.0298). The best combination found on the test part ranged from 0.9057 to 1.0000 across splits. The first comparison favours the combinations: 156 tries against 5.

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.9536 | 0.9577 | [0.9014, 1.0000] | - |
| cfa | ARC of svm, mlp | 0.9536 | 0.8873 | [0.8169, 0.9577] | [-0.1408, -0.0141] worse than the best single model |
| type:ASC | ASC of knn, svm, xgb, mlp | 0.9536 | 0.9155 | [0.8451, 0.9718] | [-0.0986, +0.0141] no gain shown |
| type:ARC | ARC of svm, mlp | 0.9536 | 0.8873 | [0.8169, 0.9577] | [-0.1408, -0.0141] worse than the best single model |
| type:WSCDS | WSCDS of svm, mlp | 0.9536 | 0.9155 | [0.8451, 0.9718] | [-0.0986, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, svm, xgb, mlp | 0.9536 | 0.9014 | [0.8310, 0.9577] | [-0.1127, -0.0141] worse than the best single model |
| type:WSCP | WSCP of knn, svm, xgb, mlp | 0.9536 | 0.9155 | [0.8451, 0.9718] | [-0.0986, +0.0141] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.9536 | 0.8873 | [0.8169, 0.9577] | [-0.1408, -0.0141] worse than the best single model |
| k2 | ARC of svm, mlp | 0.9536 | 0.8873 | [0.8169, 0.9577] | [-0.1408, -0.0141] worse than the best single model |
| k3 | WSCDS of knn, svm, mlp | 0.9536 | 0.9296 | [0.8592, 0.9859] | [-0.0704, +0.0000] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.9536 | 0.9155 | [0.8451, 0.9718] | [-0.0986, +0.0141] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.9500 | 0.9155 | [0.8451, 0.9718] | [-0.0986, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9036 | 0.9036 | 0.8451 | 0.8592 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.9286 | 0.9286 | 0.8169 | 0.8169 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.9536 | 0.9536 | 0.9577 | 0.9296 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9321 | 0.9321 | 0.9155 | 0.9296 | yes | D | 0.6 |
| neural network (MLP) | neural network | 0.9321 | 0.9321 | 0.9014 | 0.9014 | yes | E | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | svm (ASC): 0.9870 | WSCDS of knn+svm+mlp: 0.9722 | [-0.0357, -0.0008] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.2539 | WSCDS | +0.0000 |
| BD | knn, xgb | 0.2526 | ASC | -0.0141 |
| BC | knn, svm | 0.2227 | ASC | -0.0423 |
| AB | lr, knn | 0.2003 | ASC | +0.0141 |
| CD | svm, xgb | 0.1379 | ARC | -0.0563 |
| CE | svm, mlp | 0.1313 | ARC | -0.0704 |
| AC | lr, svm | 0.1104 | WSCDS | -0.0423 |
| AD | lr, xgb | 0.0823 | ASC | +0.0282 |
| AE | lr, mlp | 0.0772 | ASC | +0.0141 |
| DE | xgb, mlp | 0.0202 | WSCDS | +0.0000 |

## Notes

- Xu et al.'s pool has 29 classical models and quantum circuits; ours has five classical models, so their protocol below is replicated with ours. Their test part has 53 returns: one return is 1.9 points.
- 351 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

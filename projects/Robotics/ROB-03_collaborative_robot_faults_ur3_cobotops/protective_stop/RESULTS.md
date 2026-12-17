# ROB-03: Collaborative-robot faults: protective stop

Run 2026-12-13 06:31 (2.68 min). 7,355 rows. Measure: F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tyrovolas M., Aliev K., Antonelli D., Stylios C. (2024). Leveraging information flow-based fuzzy cognitive maps for interpretable fault diagnosis in industrial robotics. IFIP Advances in Information and Communication Technology (APMS 2024)

## What was done, in order

1. **Split.** One random split (seed 0): 5,884 training items and 1,471 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of F1: 0.0727; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.6490, test **0.6218**.
- CFA's choice (chosen on training): **WSCP of CD** (SVM (RBF kernel), XGBoost): training 0.6518, test **0.6333**.
- No skill on the test part (the training class shares): 0.0733.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0121, +0.0428]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6218 (XGBoost), best combination 0.6829 (WSCP of BDE).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 0, behind in 6; mean difference **-0.0096** (sd 0.0199); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.82, p = 0.430: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.6333; difference [-0.0121, +0.0428]: no gain shown.

On the test part, 49 of 156 combinations score better than the best single model, and 57 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 14 of 26 | 2 of 26 |
| Diversity strength | 15 of 26 | 2 of 26 |
| Performance | 14 of 26 | 2 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6218 (xgb (ASC)) | mean 0.6286, range 0.5833 to 0.6780 |
| CFA's choice, test | 0.6333 (WSCP of svm+xgb) | mean 0.6191, range 0.5739 to 0.6891 |
| CFA minus best single | +0.0115, 95% CI [-0.0121, +0.0428] | mean -0.0096, sd 0.0199, range -0.0399 to +0.0117 |
| Verdict | no gain shown | CFA ahead in 5, tied in 0, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.82, p = 0.430: no gain shown |

Between splits the best single model's test F1 moved over 0.0946 and the difference over 0.0517 (one split's 95% interval is 0.1098 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.6218 | yes | WSCP of svm+xgb | 0.6333 | +0.0115 [-0.0121, +0.0428] | no gain shown | 5 of 10 | 31% |
| 1 | xgb (ASC): 0.6143 | yes | ASC of xgb+mlp | 0.5758 | -0.0385 [-0.0934, +0.0114] | no gain shown | 4 of 10 | 6% |
| 2 | xgb (ASC): 0.6557 | yes | ASC of svm+xgb | 0.6372 | -0.0186 [-0.0795, +0.0442] | no gain shown | 5 of 10 | 0% |
| 3 | xgb (ASC): 0.6462 | yes | ASC of svm+xgb | 0.6370 | -0.0091 [-0.0383, +0.0238] | no gain shown | 4 of 10 | 4% |
| 4 | xgb (ASC): 0.6139 | yes | ASC of knn+svm+xgb | 0.5739 | -0.0399 [-0.1056, +0.0209] | no gain shown | 5 of 10 | 12% |
| 5 | xgb (ASC): 0.6400 | yes | WSCDS of knn+svm+xgb+mlp | 0.6250 | -0.0150 [-0.1129, +0.0819] | no gain shown | 4 of 10 | 9% |
| 6 | xgb (ASC): 0.6457 | yes | WRCP of xgb+mlp | 0.6176 | -0.0280 [-0.0756, +0.0234] | no gain shown | 4 of 10 | 4% |
| 7 | xgb (ASC): 0.5970 | yes | WSCP of svm+xgb | 0.6018 | +0.0048 [-0.0711, +0.0764] | no gain shown | 5 of 10 | 10% |
| 8 | xgb (ASC): 0.5833 | yes | WSCP of knn+xgb+mlp | 0.5950 | +0.0117 [-0.0616, +0.0841] | no gain shown | 5 of 10 | 13% |
| 9 | xgb (ASC): 0.6780 | yes | WSCP of svm+xgb | 0.6891 | +0.0111 [+0.0000, +0.0365] | no gain shown | 5 of 10 | 24% |
| 10 | xgb (ASC): 0.6190 | yes | WSCDS of knn+xgb | 0.6241 | +0.0051 [-0.0490, +0.0638] | no gain shown | 6 of 10 | 25% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tyrovolas et al. 2024: fuzzy cognitive maps; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6218 |
| Ours: CFA's choice, chosen on training (test part) | 0.6333 |
| Ours over 11 splits: best single, mean | 0.6286 |
| Ours over 11 splits: CFA's choice, mean | 0.6191 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.6490 | 0.6218 | [0.5057, 0.7143] | - |
| cfa | WSCP of svm, xgb | 0.6518 | 0.6333 | [0.5200, 0.7244] | [-0.0121, +0.0428] no gain shown |
| type:ASC | ASC of svm, xgb | 0.6502 | 0.6240 | [0.5172, 0.7154] | [-0.0345, +0.0464] no gain shown |
| type:ARC | ARC of knn, xgb | 0.6159 | 0.6471 | [0.5467, 0.7376] | [-0.0433, +0.1078] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.6491 | 0.6325 | [0.5217, 0.7244] | [-0.0297, +0.0495] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.6258 | 0.5841 | [0.4754, 0.6825] | [-0.1325, +0.0464] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.6518 | 0.6333 | [0.5200, 0.7244] | [-0.0121, +0.0428] no gain shown |
| type:WRCP | WRCP of knn, xgb | 0.6146 | 0.6567 | [0.5587, 0.7500] | [-0.0398, +0.1187] no gain shown |
| k2 | WSCP of svm, xgb | 0.6518 | 0.6333 | [0.5200, 0.7244] | [-0.0121, +0.0428] no gain shown |
| k3 | WSCDS of knn, svm, xgb | 0.6320 | 0.6446 | [0.5333, 0.7377] | [-0.0441, +0.0882] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.6258 | 0.6387 | [0.5227, 0.7302] | [-0.0473, +0.0769] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.6148 | 0.6667 | [0.5631, 0.7586] | [-0.0181, +0.1104] no gain shown |

## Every model

Training = out-of-fold F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.2453 | 0.2453 | 0.2366 | 0.2366 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5373 | 0.5373 | 0.5833 | 0.5833 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.4699 | 0.4699 | 0.4588 | 0.4643 | yes | C | 0.5 |
| XGBoost | boosted trees | 0.6490 | 0.6490 | 0.6218 | 0.6218 | yes | D | 1.3 |
| neural network (MLP) | neural network | 0.5180 | 0.5180 | 0.5714 | 0.5621 | yes | E | 11.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | knn, svm, xgb, mlp | xgb (ASC): 0.9714 | WSCDS of svm+xgb: 0.9714 | [-0.0048, +0.0048] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.1503 | WSCP | +0.0115 |
| BC | knn, svm | 0.1403 | WRCDS | -0.0167 |
| CE | svm, mlp | 0.1298 | WRCP | -0.0073 |
| AD | lr, xgb | 0.0970 | WSCP | -0.0065 |
| AB | lr, knn | 0.0788 | WSCP | -0.0329 |
| AC | lr, svm | 0.0720 | ARC | -0.0249 |
| AE | lr, mlp | 0.0704 | WSCP | -0.0054 |
| BD | knn, xgb | 0.0540 | WSCP | +0.0342 |
| DE | xgb, mlp | 0.0489 | WSCDS | +0.0145 |
| BE | knn, mlp | 0.0215 | WRCP | +0.0084 |

## Notes

- Inputs: the 19 joint and tool measurements; the row number, time stamp and cycle number are left out.
- The steps are a time series, so a random split puts neighbouring steps on both sides; CFA and the best single model share the split, so the comparison stays fair.
- 278 faults: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

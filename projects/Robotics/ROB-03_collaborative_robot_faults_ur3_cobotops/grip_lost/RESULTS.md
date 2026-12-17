# ROB-03: Collaborative-robot faults: grip lost

Run 2026-12-13 06:34 (3.13 min). 7,409 rows. Measure: F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tyrovolas M., Aliev K., Antonelli D., Stylios C. (2024). Leveraging information flow-based fuzzy cognitive maps for interpretable fault diagnosis in industrial robotics. IFIP Advances in Information and Communication Technology (APMS 2024)

## What was done, in order

1. **Split.** One random split (seed 0): 5,927 training items and 1,482 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of F1: 0.0634; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.5455, test **0.6207**.
- CFA's choice (chosen on training): **WSCP of CD** (SVM (RBF kernel), XGBoost): training 0.5444, test **0.6067**.
- No skill on the test part (the training class shares): 0.0640.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0419, +0.0118]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6207 (XGBoost), best combination 0.6136 (WSCP of DE).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.0211** (sd 0.0402); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.90, p = 0.391: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.6067; difference [-0.0419, +0.0118]: no gain shown.

On the test part, 0 of 156 combinations score better than the best single model, and 4 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6207 (xgb (ASC)) | mean 0.5647, range 0.4587 to 0.6582 |
| CFA's choice, test | 0.6067 (WSCP of svm+xgb) | mean 0.5436, range 0.3836 to 0.6494 |
| CFA minus best single | -0.0139, 95% CI [-0.0419, +0.0118] | mean -0.0211, sd 0.0402, range -0.0937 to +0.0476 |
| Verdict | no gain shown | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.90, p = 0.391: no gain shown |

Between splits the best single model's test F1 moved over 0.1995 and the difference over 0.1413 (one split's 95% interval is 0.1407 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.6207 | yes | WSCP of svm+xgb | 0.6067 | -0.0139 [-0.0419, +0.0118] | no gain shown | 5 of 10 | 0% |
| 1 | xgb (ASC): 0.5333 | yes | WSCP of svm+xgb | 0.5055 | -0.0278 [-0.1068, +0.0410] | no gain shown | 5 of 10 | 0% |
| 2 | xgb (ASC): 0.5593 | yes | WSCP of lr+xgb | 0.6000 | +0.0407 [-0.0513, +0.1283] | no gain shown | 5 of 10 | 17% |
| 3 | xgb (ASC): 0.5567 | yes | WSCP of svm+xgb | 0.5437 | -0.0130 [-0.0476, +0.0295] | no gain shown | 5 of 10 | 1% |
| 4 | xgb (ASC): 0.6582 | yes | WSCP of svm+xgb | 0.6494 | -0.0089 [-0.0581, +0.0211] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.4587 | yes | WSCP of svm+xgb | 0.5063 | +0.0476 [-0.0476, +0.1347] | no gain shown | 5 of 10 | 9% |
| 6 | xgb (ASC): 0.6538 | yes | WSCP of lr+xgb | 0.6304 | -0.0234 [-0.0997, +0.0462] | no gain shown | 5 of 10 | 2% |
| 7 | xgb (ASC): 0.5243 | yes | WSCP of svm+xgb | 0.4691 | -0.0551 [-0.1535, +0.0445] | no gain shown | 5 of 10 | 0% |
| 8 | xgb (ASC): 0.5806 | yes | WSCP of svm+xgb | 0.5393 | -0.0413 [-0.1010, +0.0062] | no gain shown | 5 of 10 | 1% |
| 9 | xgb (ASC): 0.4773 | yes | ASC of xgb+mlp | 0.3836 | -0.0937 [-0.2212, +0.0147] | no gain shown | 5 of 10 | 1% |
| 10 | xgb (ASC): 0.5882 | yes | WSCP of lr+xgb | 0.5455 | -0.0428 [-0.1134, +0.0272] | no gain shown | 5 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Tyrovolas et al. 2024: fuzzy cognitive maps; no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6207 |
| Ours: CFA's choice, chosen on training (test part) | 0.6067 |
| Ours over 11 splits: best single, mean | 0.5647 |
| Ours over 11 splits: CFA's choice, mean | 0.5436 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.5455 | 0.6207 | [0.5000, 0.7447] | - |
| cfa | WSCP of svm, xgb | 0.5444 | 0.6067 | [0.4871, 0.7290] | [-0.0419, +0.0118] no gain shown |
| type:ASC | ASC of svm, xgb | 0.5407 | 0.5870 | [0.4705, 0.7059] | [-0.0675, +0.0000] no gain shown |
| type:ARC | ARC of knn, xgb, mlp | 0.4925 | 0.5684 | [0.4415, 0.6843] | [-0.1648, +0.0526] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.5234 | 0.5714 | [0.4375, 0.6931] | [-0.1275, +0.0171] no gain shown |
| type:WRCDS | WRCDS of knn, xgb, mlp | 0.4963 | 0.5773 | [0.4500, 0.6948] | [-0.1540, +0.0638] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.5444 | 0.6067 | [0.4871, 0.7290] | [-0.0419, +0.0118] no gain shown |
| type:WRCP | WRCP of knn, xgb, mlp | 0.4925 | 0.5510 | [0.4255, 0.6668] | [-0.1817, +0.0355] no gain shown |
| k2 | WSCP of svm, xgb | 0.5444 | 0.6067 | [0.4871, 0.7290] | [-0.0419, +0.0118] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.5217 | 0.5909 | [0.4643, 0.7111] | [-0.1134, +0.0541] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.5131 | 0.5682 | [0.4359, 0.6857] | [-0.1325, +0.0208] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.4899 | 0.5631 | [0.4419, 0.6729] | [-0.1455, +0.0286] no gain shown |

## Every model

Training = out-of-fold F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.2277 | 0.2277 | 0.2119 | 0.2119 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.4041 | 0.4041 | 0.4444 | 0.4444 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.3578 | 0.3578 | 0.3364 | 0.3396 | yes | C | 0.6 |
| XGBoost | boosted trees | 0.5455 | 0.5455 | 0.6207 | 0.6207 | yes | D | 1.6 |
| neural network (MLP) | neural network | 0.4433 | 0.4433 | 0.5106 | 0.5106 | yes | E | 11.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | knn, svm, xgb, mlp | xgb (ASC): 0.9798 | ASC of svm+xgb: 0.9791 | [-0.0020, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.3685 | WSCP | -0.0139 |
| CE | svm, mlp | 0.3555 | WRCDS | -0.0716 |
| BC | knn, svm | 0.3489 | WSCDS | -0.0069 |
| AC | lr, svm | 0.3239 | WSCDS | +0.0636 |
| AD | lr, xgb | 0.0664 | WSCP | -0.0457 |
| BD | knn, xgb | 0.0559 | WSCP | -0.0131 |
| AB | lr, knn | 0.0548 | WSCP | -0.0058 |
| AE | lr, mlp | 0.0469 | WSCP | -0.0223 |
| BE | knn, mlp | 0.0327 | WRCDS | -0.0354 |
| DE | xgb, mlp | 0.0287 | WSCP | -0.0071 |

## Notes

- Inputs: the 19 joint and tool measurements; the row number, time stamp and cycle number are left out.
- The steps are a time series, so a random split puts neighbouring steps on both sides; CFA and the best single model share the split, so the comparison stays fair.
- 243 faults: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

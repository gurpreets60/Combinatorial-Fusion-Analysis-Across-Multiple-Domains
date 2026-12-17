# ROB-02: Robot execution failures, LP5: failures in motion with part

Run 2026-12-13 06:28 (0.45 min). 164 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lopes L.S., Camarinha-Matos L.M. (1998). Feature transformation strategies for a robot learning problem. In Liu H., Motoda H. (eds), Feature Extraction, Construction and Selection, Springer, 375-391

## What was done, in order

1. **Split.** One random split (seed 0): 131 training items and 33 test items (90 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2824; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7023, test **0.6667**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.7099, test **0.6667**.
- No skill on the test part (the training class shares): 0.3030.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1515, +0.1515]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6970 (neural network (MLP)), best combination 0.6970 (WSCDS of AE).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 3, behind in 6; mean difference **-0.0193** (sd 0.0494); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.67, p = 0.520: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.6667; difference [-0.1515, +0.1515]: no gain shown.

On the test part, 5 of 156 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 1 of 26 | 2 of 26 |
| Performance | 1 of 26 | 1 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6667 (xgb (ASC)) | mean 0.7163, range 0.5758 to 0.8182 |
| CFA's choice, test | 0.6667 (WSCP of xgb+mlp) | mean 0.6970, range 0.6061 to 0.7879 |
| CFA minus best single | +0.0000, 95% CI [-0.1515, +0.1515] | mean -0.0193, sd 0.0494, range -0.0606 to +0.0909 |
| Verdict | no gain shown | CFA ahead in 2, tied in 3, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.67, p = 0.520: no gain shown |

Between splits the best single model's test accuracy moved over 0.2424 and the difference over 0.1515 (one split's 95% interval is 0.1956 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.6667 | yes | WSCP of xgb+mlp | 0.6667 | +0.0000 [-0.1515, +0.1515] | no gain shown | 5 of 10 | 3% |
| 1 | xgb (ASC): 0.6667 | yes | WRCDS of svm+xgb | 0.6970 | +0.0303 [-0.0909, +0.1515] | no gain shown | 6 of 10 | 7% |
| 2 | xgb (ASC): 0.7576 | yes | WSCDS of xgb+mlp | 0.7273 | -0.0303 [-0.1515, +0.0606] | no gain shown | 5 of 10 | 1% |
| 3 | xgb (ASC): 0.7879 | yes | ASC of xgb+mlp | 0.7879 | +0.0000 [-0.1212, +0.1212] | no gain shown | 5 of 10 | 2% |
| 4 | xgb (ASC): 0.6667 | yes | WRCDS of xgb+mlp | 0.6061 | -0.0606 [-0.1515, +0.0000] | no gain shown | 2 of 10 | 25% |
| 5 | xgb (ASC): 0.5758 | yes | WSCP of lr+xgb | 0.6667 | +0.0909 [+0.0000, +0.2121] | no gain shown | 4 of 10 | 17% |
| 6 | xgb (ASC): 0.8182 | yes | WSCP of xgb+mlp | 0.7576 | -0.0606 [-0.1515, +0.0000] | no gain shown | 6 of 10 | 0% |
| 7 | xgb (ASC): 0.6970 | yes | ASC of xgb+mlp | 0.6364 | -0.0606 [-0.1515, +0.0000] | no gain shown | 2 of 10 | 0% |
| 8 | xgb (ASC): 0.7879 | yes | WRCDS of svm+xgb | 0.7273 | -0.0606 [-0.1515, +0.0000] | no gain shown | 4 of 10 | 0% |
| 9 | xgb (ASC): 0.7273 | yes | WSCP of xgb+mlp | 0.7273 | +0.0000 [-0.0909, +0.0909] | no gain shown | 3 of 10 | 0% |
| 10 | xgb (ASC): 0.7273 | yes | WRCDS of svm+xgb | 0.6667 | -0.0606 [-0.1515, +0.0000] | no gain shown | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6667 |
| Ours: CFA's choice, chosen on training (test part) | 0.6667 |
| Ours over 11 splits: best single, mean | 0.7163 |
| Ours over 11 splits: CFA's choice, mean | 0.6970 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7023 | 0.6667 | [0.4848, 0.8182] | - |
| cfa | WSCP of xgb, mlp | 0.7099 | 0.6667 | [0.5144, 0.8182] | [-0.1515, +0.1515] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.7023 | 0.6667 | [0.5144, 0.8182] | [-0.1515, +0.1515] no gain shown |
| type:ARC | ARC of svm, xgb, mlp | 0.6718 | 0.6364 | [0.4545, 0.7886] | [-0.1818, +0.0909] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.7023 | 0.6667 | [0.5144, 0.8182] | [-0.1515, +0.1515] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.7023 | 0.6364 | [0.4545, 0.7879] | [-0.0909, +0.0000] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.7099 | 0.6667 | [0.5144, 0.8182] | [-0.1515, +0.1515] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.6641 | 0.6667 | [0.5152, 0.8182] | [-0.1515, +0.1220] no gain shown |
| k2 | WSCP of xgb, mlp | 0.7099 | 0.6667 | [0.5144, 0.8182] | [-0.1515, +0.1515] no gain shown |
| k3 | WSCP of svm, xgb, mlp | 0.6794 | 0.6667 | [0.4848, 0.8182] | [-0.1212, +0.1212] no gain shown |
| k4 | WSCP of lr, svm, xgb, mlp | 0.6565 | 0.6364 | [0.4848, 0.7879] | [-0.1515, +0.0909] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.6183 | 0.6061 | [0.4545, 0.7879] | [-0.2121, +0.0909] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5191 | 0.5191 | 0.5455 | 0.5455 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.3664 | 0.3664 | 0.3333 | 0.3333 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.4809 | 0.4809 | 0.4545 | 0.4545 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.7023 | 0.7023 | 0.6667 | 0.6667 | yes | D | 1.7 |
| neural network (MLP) | neural network | 0.5725 | 0.5725 | 0.6970 | 0.6970 | yes | E | 0.6 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.4389 | WRCDS | +0.0000 |
| AC | lr, svm | 0.4076 | WRCDS | +0.0303 |
| BC | knn, svm | 0.3928 | WSCDS | +0.0000 |
| CD | svm, xgb | 0.2992 | WRCDS | -0.0303 |
| DE | xgb, mlp | 0.1848 | WSCP | -0.0303 |
| AD | lr, xgb | 0.1732 | WSCP | -0.0606 |
| BD | knn, xgb | 0.1637 | WSCP | +0.0000 |
| BE | knn, mlp | 0.0672 | WSCDS | -0.0303 |
| AE | lr, mlp | 0.0502 | ASC | -0.0303 |
| AB | lr, knn | 0.0350 | ASC | -0.1212 |

## Notes

- 164 items: tiny, so the test part has about 33 items and one split says little; 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

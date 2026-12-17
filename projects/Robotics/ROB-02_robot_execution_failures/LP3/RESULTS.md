# ROB-02: Robot execution failures, LP3: position of part after a transfer failure

Run 2026-12-13 06:27 (0.39 min). 47 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lopes L.S., Camarinha-Matos L.M. (1998). Feature transformation strategies for a robot learning problem. In Liu H., Motoda H. (eds), Feature Extraction, Construction and Selection, Springer, 375-391

## What was done, in order

1. **Split.** One random split (seed 0): 37 training items and 10 test items (90 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4324; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.6757, test **0.6000**.
- CFA's choice (chosen on training): **ASC of CD** (SVM (RBF kernel), XGBoost): training 0.7297, test **0.6000**.
- No skill on the test part (the training class shares): 0.4000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6000 (logistic regression), best combination 0.7000 (ARC of AE).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 8, behind in 0; mean difference **+0.0364** (sd 0.0674); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.90, p = 0.391: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of svm+xgb, test 0.6000; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 13 of 156 combinations score better than the best single model, and 13 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 4 of 26 |
| Diversity strength | 0 of 26 | 4 of 26 |
| Performance | 0 of 26 | 5 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6000 (svm (ASC)) | mean 0.5909, range 0.4000 to 0.7000 |
| CFA's choice, test | 0.6000 (ASC of svm+xgb) | mean 0.6273, range 0.5000 to 0.7000 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0364, sd 0.0674, range +0.0000 to +0.2000 |
| Verdict | no gain shown | CFA ahead in 3, tied in 8, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.90, p = 0.391: no gain shown |

Between splits the best single model's test accuracy moved over 0.3000 and the difference over 0.2000 (one split's 95% interval is 0.2091 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.6000 | yes | ASC of svm+xgb | 0.6000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 8% |
| 1 | lr (ASC): 0.7000 | yes | WRCDS of lr+mlp | 0.7000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 6 | 0% |
| 2 | mlp (ASC): 0.4000 | yes | ARC of svm+xgb+mlp | 0.6000 | +0.2000 [+0.0000, +0.5000] | no gain shown | 3 of 10 | 80% |
| 3 | xgb (ASC): 0.6000 | yes | WSCP of xgb+mlp | 0.6000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |
| 4 | xgb (ASC): 0.7000 | yes | ASC of lr+xgb | 0.7000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 6 | 0% |
| 5 | mlp (ASC): 0.5000 | yes | ASC of xgb+mlp | 0.5000 | +0.0000 [-0.3000, +0.3000] | no gain shown | 5 of 10 | 54% |
| 6 | svm (ASC): 0.6000 | yes | ASC of xgb+mlp | 0.6000 | +0.0000 [-0.3000, +0.3000] | no gain shown | 6 of 10 | 25% |
| 7 | lr (ASC): 0.5000 | no | WSCDS of xgb+mlp | 0.6000 | +0.1000 [+0.0000, +0.3000] | no gain shown | 2 of 10 | 29% |
| 8 | svm (ASC): 0.7000 | yes | WSCP of lr+svm | 0.7000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |
| 9 | xgb (ASC): 0.5000 | no | ASC of svm+mlp | 0.6000 | +0.1000 [+0.0000, +0.3000] | no gain shown | 1 of 6 | 100% |
| 10 | lr (ASC): 0.7000 | yes | WRCDS of lr+knn | 0.7000 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.6000 |
| Ours: CFA's choice, chosen on training (test part) | 0.6000 |
| Ours over 11 splits: best single, mean | 0.5909 |
| Ours over 11 splits: CFA's choice, mean | 0.6273 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.6757 | 0.6000 | [0.3000, 0.9000] | - |
| cfa | ASC of svm, xgb | 0.7297 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of svm, xgb | 0.7297 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of svm, xgb | 0.6757 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.7297 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.7027 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, svm | 0.7027 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, knn, xgb | 0.6757 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| k2 | ASC of svm, xgb | 0.7297 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| k3 | WRCDS of lr, svm, xgb | 0.7027 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| k4 | ASC of lr, knn, svm, xgb | 0.6757 | 0.6000 | [0.3000, 0.9000] | [+0.0000, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.6486 | 0.5000 | [0.2000, 0.8000] | [-0.4000, +0.2000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5946 | 0.5946 | 0.6000 | 0.6000 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.4865 | 0.4865 | 0.4000 | 0.4000 | yes | B | 0.0 |
| SVM (RBF kernel) | kernel | 0.6757 | 0.6757 | 0.6000 | 0.6000 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.5946 | 0.5946 | 0.6000 | 0.6000 | yes | D | 0.8 |
| neural network (MLP) | neural network | 0.5405 | 0.5405 | 0.6000 | 0.6000 | yes | E | 0.5 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.3535 | ASC | +0.0000 |
| AE | lr, mlp | 0.3194 | ASC | +0.0000 |
| BD | knn, xgb | 0.2805 | ASC | -0.1000 |
| AC | lr, svm | 0.2429 | ASC | +0.0000 |
| DE | xgb, mlp | 0.2295 | ASC | +0.0000 |
| CD | svm, xgb | 0.1503 | ASC | +0.0000 |
| BC | knn, svm | 0.1477 | WSCP | +0.0000 |
| AD | lr, xgb | 0.1290 | ARC | +0.0000 |
| BE | knn, mlp | 0.0922 | WSCP | +0.0000 |
| CE | svm, mlp | 0.0868 | WRCDS | +0.0000 |

## Notes

- 47 items: tiny, so the test part has about 9 items and one split says little; 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

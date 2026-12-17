# MED-21: Alzheimer's disease from handwriting (DARWIN)

Run 2026-12-13 06:05 (0.59 min). 174 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Cilia N.D., De Gregorio G., De Stefano C., Fontanella F., Marcelli A., Parziale A. (2022). Diagnosing Alzheimer's disease from on-line handwriting: a novel dataset and performance benchmarking. Engineering Applications of Artificial Intelligence 111, 104822

## What was done, in order

1. **Split.** One random split (seed 0): 139 training items and 35 test items (450 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5108; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9137, test **0.9143**.
- CFA's choice (chosen on training): **ASC of BD** (nearest neighbours, XGBoost): training 0.9209, test **0.8857**.
- No skill on the test part (the training class shares): 0.5143.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0857, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9143 (logistic regression), best combination 0.9429 (WRCDS of ABDE).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 1, behind in 6; mean difference **-0.0026** (sd 0.0549); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.08, p = 0.937: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of knn+xgb, test 0.8857; difference [-0.0857, +0.0000]: no gain shown.

On the test part, 1 of 156 combinations score better than the best single model, and 7 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9143 (xgb (ASC)) | mean 0.8675, range 0.7429 to 0.9143 |
| CFA's choice, test | 0.8857 (ASC of knn+xgb) | mean 0.8649, range 0.7714 to 0.9143 |
| CFA minus best single | -0.0286, 95% CI [-0.0857, +0.0000] | mean -0.0026, sd 0.0549, range -0.0571 to +0.1143 |
| Verdict | no gain shown | CFA ahead in 4, tied in 1, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.08, p = 0.937: no gain shown |

Between splits the best single model's test accuracy moved over 0.1714 and the difference over 0.1714 (one split's 95% interval is 0.1662 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9143 | yes | ASC of knn+xgb | 0.8857 | -0.0286 [-0.0857, +0.0000] | no gain shown | 9 of 10 | 1% |
| 1 | svm (ASC): 0.7429 | yes | ARC of knn+xgb | 0.8571 | +0.1143 [-0.0286, +0.2571] | no gain shown | 8 of 10 | 44% |
| 2 | svm (ASC): 0.8571 | yes | ARC of knn+xgb | 0.8000 | -0.0571 [-0.2000, +0.0571] | no gain shown | 8 of 10 | 0% |
| 3 | svm (ASC): 0.8857 | no | ARC of knn+mlp | 0.9143 | +0.0286 [+0.0000, +0.0857] | no gain shown | 3 of 10 | 83% |
| 4 | svm (ASC): 0.9143 | yes | ASC of knn+svm | 0.8571 | -0.0571 [-0.1429, +0.0000] | no gain shown | 8 of 10 | 4% |
| 5 | svm (ASC): 0.9143 | yes | ARC of svm+xgb | 0.8857 | -0.0286 [-0.0857, +0.0000] | no gain shown | 8 of 10 | 8% |
| 6 | svm (ASC): 0.8286 | yes | ARC of knn+svm+xgb | 0.7714 | -0.0571 [-0.1429, +0.0571] | no gain shown | 8 of 10 | 0% |
| 7 | svm (ASC): 0.8571 | yes | WRCDS of knn+svm | 0.8857 | +0.0286 [-0.0857, +0.1429] | no gain shown | 8 of 10 | 45% |
| 8 | xgb (ASC): 0.8571 | yes | WRCDS of knn+svm | 0.9143 | +0.0571 [-0.0286, +0.1714] | no gain shown | 8 of 10 | 58% |
| 9 | svm (ASC): 0.8571 | yes | ASC of lr+xgb | 0.8286 | -0.0286 [-0.0857, +0.0000] | no gain shown | 8 of 10 | 10% |
| 10 | svm (ASC): 0.9143 | yes | ASC of knn+svm+xgb | 0.9143 | +0.0000 [-0.0857, +0.0857] | no gain shown | 6 of 10 | 35% |

## Beside the paper's numbers

| | Value |
|---|---|
| Cilia et al. 2022: per-task and combined benchmarks; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9143 |
| Ours: CFA's choice, chosen on training (test part) | 0.8857 |
| Ours over 11 splits: best single, mean | 0.8675 |
| Ours over 11 splits: CFA's choice, mean | 0.8649 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9137 | 0.9143 | [0.8286, 1.0000] | - |
| cfa | ASC of knn, xgb | 0.9209 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| type:ASC | ASC of knn, xgb | 0.9209 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| type:ARC | ARC of svm, xgb | 0.8993 | 0.9143 | [0.8286, 1.0000] | [-0.0857, +0.0857] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.9065 | 0.9143 | [0.8286, 1.0000] | [-0.0857, +0.0857] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.9065 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.9209 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.8993 | 0.9143 | [0.8286, 1.0000] | [-0.0857, +0.0857] no gain shown |
| k2 | ASC of knn, xgb | 0.9209 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| k3 | WSCP of knn, svm, xgb | 0.9137 | 0.9143 | [0.8286, 1.0000] | [-0.0857, +0.0857] no gain shown |
| k4 | ASC of knn, svm, xgb, mlp | 0.8993 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |
| k5 | ASC of lr, knn, svm, xgb, mlp | 0.8777 | 0.8857 | [0.7714, 0.9714] | [-0.0857, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8561 | 0.8561 | 0.9143 | 0.9143 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8633 | 0.8633 | 0.8286 | 0.8286 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.8849 | 0.8849 | 0.9143 | 0.9143 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9137 | 0.9137 | 0.9143 | 0.9143 | yes | D | 1.4 |
| neural network (MLP) | neural network | 0.8633 | 0.8633 | 0.8286 | 0.8571 | yes | E | 1.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9575 | ASC of knn+xgb: 0.9379 | [-0.0909, +0.0196] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BE | knn, mlp | 0.3543 | WSCDS | +0.0571 |
| AB | lr, knn | 0.3537 | ARC | +0.0000 |
| BD | knn, xgb | 0.3463 | ASC | -0.0286 |
| BC | knn, svm | 0.2915 | WRCP | -0.0286 |
| AC | lr, svm | 0.2340 | ARC | -0.0286 |
| CE | svm, mlp | 0.1958 | ASC | -0.0857 |
| CD | svm, xgb | 0.1723 | ASC | -0.0286 |
| AD | lr, xgb | 0.1046 | WRCP | +0.0000 |
| AE | lr, mlp | 0.0658 | ASC | -0.0286 |
| DE | xgb, mlp | 0.0513 | ASC | -0.0286 |

## Notes

- 450 inputs for 174 people: more inputs than people.
- 174 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

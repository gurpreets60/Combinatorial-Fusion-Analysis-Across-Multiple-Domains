# TXT-16: Topic of a news story from three newsrooms' words (3-Sources), all inputs pooled (five models)

Run 2026-12-15 13:58 (6.93 min). 169 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Greene D. and Cunningham P. (2009). A Matrix Factorization Approach for Integrating Multiple Data Views. Lecture Notes in Computer Science 5781, 423-438 (the data set's paper)

## What was done, in order

1. **Split.** One random split (seed 0): 135 training items and 34 test items (10259 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3333; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.9111, test **0.9412**.
- CFA's choice (chosen on training): **WSCDS of AC** (nearest neighbours, neural network (MLP)): training 0.8963, test **0.9412**.
- No skill on the test part (the training class shares): 0.3235.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9412 (logistic regression), best combination 0.9412 (ASC of AC).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 7, behind in 2; mean difference **+0.0027** (sd 0.0244); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.19, p = 0.856: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of lr+xgb+mlp, test 0.9412; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 24 combinations score better than the best single model, and 1 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9412 (mlp (ASC)) | mean 0.9358, range 0.8824 to 0.9706 |
| CFA's choice, test | 0.9412 (WSCDS of knn+mlp) | mean 0.9385, range 0.8824 to 1.0000 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0027, sd 0.0244, range -0.0294 to +0.0588 |
| Verdict | no gain shown | CFA ahead in 2, tied in 7, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.19, p = 0.856: no gain shown |

Between splits the best single model's test accuracy moved over 0.0882 and the difference over 0.0882 (one split's 95% interval is 0.0374 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.9412 | yes | WSCDS of knn+mlp | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 1 | mlp (ASC): 0.9706 | yes | ASC of lr+mlp | 1.0000 | +0.0294 [+0.0000, +0.0882] | no gain shown | 5 of 10 | 7% |
| 2 | mlp (ASC): 0.9412 | yes | ARC of lr+xgb+mlp | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 1% |
| 3 | mlp (ASC): 0.9412 | yes | ASC of lr+mlp | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 3% |
| 4 | mlp (ASC): 0.9412 | yes | WSCDS of xgb+mlp | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 0% |
| 5 | mlp (ASC): 0.9412 | yes | ASC of lr+mlp | 0.9118 | -0.0294 [-0.0882, +0.0000] | no gain shown | 4 of 10 | 0% |
| 6 | mlp (ASC): 0.9118 | yes | ARC of lr+mlp | 0.8824 | -0.0294 [-0.0882, +0.0000] | no gain shown | 2 of 10 | 0% |
| 7 | mlp (ASC): 0.9706 | yes | ASC of knn+mlp | 0.9706 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 8 | mlp (ASC): 0.9412 | yes | ASC of lr+mlp | 1.0000 | +0.0588 [+0.0000, +0.1471] | no gain shown | 3 of 10 | 24% |
| 9 | mlp (ASC): 0.9118 | yes | ASC of lr+mlp | 0.9118 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 0% |
| 10 | mlp (ASC): 0.8824 | yes | WSCP of knn+mlp | 0.8824 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.9111 | 0.9412 | [0.8529, 1.0000] | - |
| cfa | WSCDS of knn, mlp | 0.8963 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of knn, mlp | 0.8815 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of knn, mlp | 0.7259 | 0.7353 | [0.5882, 0.8824] | [-0.3529, -0.0882] worse than the best single model |
| type:WSCDS | WSCDS of knn, mlp | 0.8963 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of knn, mlp | 0.6889 | 0.7353 | [0.5882, 0.8824] | [-0.3529, -0.0882] worse than the best single model |
| type:WSCP | WSCP of knn, mlp | 0.8963 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of knn, mlp | 0.6741 | 0.7059 | [0.5588, 0.8529] | [-0.3824, -0.0882] worse than the best single model |
| k2 | WSCDS of knn, mlp | 0.8963 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of knn, svm, mlp | 0.8148 | 0.7941 | [0.6471, 0.9118] | [-0.2647, -0.0294] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8667 | 0.8667 | 0.9412 | 0.9412 | yes |  | 10.9 |
| nearest neighbours | neighbours | 0.5481 | 0.5481 | 0.5882 | 0.5882 | yes | A | 0.3 |
| SVM (RBF kernel) | kernel | 0.6296 | 0.6296 | 0.5882 | 0.5882 | yes | B | 1.4 |
| XGBoost | boosted trees | 0.8667 | 0.8667 | 0.8235 | 0.8235 | yes |  | 20.9 |
| neural network (MLP) | neural network | 0.9111 | 0.9111 | 0.9412 | 0.9412 | yes | C | 2.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | knn, svm, mlp | mlp (ASC): 0.9171 | WSCP of knn+mlp: 0.9171 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | knn, mlp | 0.4999 | WSCDS | +0.0000 |
| BC | svm, mlp | 0.3930 | WSCDS | +0.0000 |
| AB | knn, svm | 0.1221 | ASC | +0.0000 |

## Notes

- The paper clusters these stories (it reports normalised mutual information against the labels), so there is no published classification accuracy to compare with; the comparison here is between the two designs and the best single source.
- Only the 169 stories every source reported are used. The data set's own point is that coverage differs: 194 stories appeared in two sources and 53 in one, and those cannot be scored by all three systems.
- The terms were stemmed, stop-word filtered and frequency filtered by the data set's authors; the only step here is TF-IDF inside each view.
- The test part is 34 stories, so accuracy moves in steps of 0.029 and every design here lands on the same value: the result is a tie at a ceiling, not evidence either way. The eleven splits are the number to read.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

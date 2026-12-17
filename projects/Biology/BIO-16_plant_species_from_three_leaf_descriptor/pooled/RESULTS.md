# BIO-16: Plant species from three leaf descriptors (99 species), all inputs pooled (five models)

Run 2026-12-15 20:08 (20.32 min). 1,584 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Mallah C., Cope J. and Orwell J. (2013). Plant Leaf Classification Using Probabilistic Integration of Shape, Texture and Margin Features. Signal Processing, Pattern Recognition and Applications (SPPRA)

## What was done, in order

1. **Split.** One random split (seed 0): 1,267 training items and 317 test items (192 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0103; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 1 of 10; 2 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = neural network (MLP). The best single model (logistic regression) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.9850, test **0.9937**.
- CFA's choice (chosen on training): **ASC of AB** (SVM (RBF kernel), neural network (MLP)): training 0.9866, test **0.9874**.
- No skill on the test part (the training class shares): 0.0095.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0158, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9937 (logistic regression), best combination 0.9937 (ARC of AB).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 3, behind in 7; mean difference **-0.0029** (sd 0.0033); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.49, p = 0.167: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm+xgb, test 0.9874; difference [-0.0158, +0.0000]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9937 (lr (ASC)) | mean 0.9905, range 0.9811 to 0.9968 |
| CFA's choice, test | 0.9874 (ASC of svm+mlp) | mean 0.9877, range 0.9779 to 0.9937 |
| CFA minus best single | -0.0063, 95% CI [-0.0158, +0.0000] | mean -0.0029, sd 0.0033, range -0.0063 to +0.0032 |
| Verdict | no gain shown | CFA ahead in 1, tied in 3, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.49, p = 0.167: no gain shown |

Between splits the best single model's test accuracy moved over 0.0158 and the difference over 0.0095 (one split's 95% interval is 0.0100 wide on average). The best single model was among the selected models in 8 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.9937 | no | ASC of svm+mlp | 0.9874 | -0.0063 [-0.0158, +0.0000] | no gain shown | 1 of 10 | 0% |
| 1 | lr (ASC): 0.9874 | yes | ASC of lr+xgb | 0.9842 | -0.0032 [-0.0095, +0.0000] | no gain shown | 3 of 10 | 6% |
| 2 | lr (ASC): 0.9905 | yes | WSCDS of lr+knn+xgb+mlp | 0.9937 | +0.0032 [-0.0063, +0.0126] | no gain shown | 9 of 10 | 8% |
| 3 | lr (ASC): 0.9905 | yes | ASC of lr+svm+mlp | 0.9842 | -0.0063 [-0.0158, +0.0000] | no gain shown | 5 of 10 | 0% |
| 4 | lr (ASC): 0.9968 | no | ASC of knn+xgb+mlp | 0.9905 | -0.0063 [-0.0158, +0.0000] | no gain shown | 2 of 10 | 0% |
| 5 | lr (ASC): 0.9874 | yes | WRCDS of lr+svm | 0.9874 | +0.0000 [+0.0000, +0.0000] | no gain shown | 9 of 10 | 22% |
| 6 | lr (ASC): 0.9905 | yes | WRCDS of lr+svm | 0.9905 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 37% |
| 7 | lr (ASC): 0.9968 | no | ASC of knn+xgb+mlp | 0.9937 | -0.0032 [-0.0095, +0.0000] | no gain shown | 2 of 10 | 0% |
| 8 | lr (ASC): 0.9874 | yes | ASC of lr+knn+svm+xgb+mlp | 0.9811 | -0.0063 [-0.0158, +0.0000] | no gain shown | 5 of 10 | 0% |
| 9 | lr (ASC): 0.9937 | yes | WRCDS of lr+svm | 0.9937 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 12% |
| 10 | lr (ASC): 0.9811 | yes | WRCDS of lr+svm | 0.9779 | -0.0032 [-0.0095, +0.0000] | no gain shown | 5 of 10 | 6% |

## Beside the paper's numbers

| | Value |
|---|---|
| The paper is behind a paywall and no open copy gives its accuracy on this set, so there is no published number to compare with; the paper's design (integrating the three descriptors) is the design of the views half of this project | not checked |
| Ours: best single, chosen on training (test part) | 0.9937 |
| Ours: CFA's choice, chosen on training (test part) | 0.9874 |
| Ours over 11 splits: best single, mean | 0.9905 |
| Ours over 11 splits: CFA's choice, mean | 0.9877 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.9850 | 0.9937 | [0.9842, 1.0000] | - |
| cfa | ASC of svm, mlp | 0.9866 | 0.9874 | [0.9748, 0.9969] | [-0.0158, +0.0000] no gain shown |
| type:ASC | ASC of svm, mlp | 0.9866 | 0.9874 | [0.9748, 0.9969] | [-0.0158, +0.0000] no gain shown |
| type:ARC | ARC of svm, mlp | 0.9818 | 0.9937 | [0.9842, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.9866 | 0.9874 | [0.9748, 0.9969] | [-0.0158, +0.0000] no gain shown |
| type:WRCDS | WRCDS of svm, mlp | 0.9818 | 0.9937 | [0.9842, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.9866 | 0.9874 | [0.9748, 0.9969] | [-0.0158, +0.0000] no gain shown |
| type:WRCP | WRCP of svm, mlp | 0.9811 | 0.9937 | [0.9842, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k2 | ASC of svm, mlp | 0.9866 | 0.9874 | [0.9748, 0.9969] | [-0.0158, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9850 | 0.9850 | 0.9937 | 0.9937 | yes |  | 32.8 |
| nearest neighbours | neighbours | 0.9495 | 0.9495 | 0.9464 | 0.9464 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.9834 | 0.9834 | 0.9874 | 0.9874 | yes | A | 1.2 |
| XGBoost | boosted trees | 0.9211 | 0.9211 | 0.9306 | 0.9306 | yes |  | 83.5 |
| neural network (MLP) | neural network | 0.9787 | 0.9787 | 0.9779 | 0.9779 | yes | B | 2.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | svm, mlp | lr (ASC): 0.9931 | ASC of svm+mlp: 0.9868 | [-0.0176, +0.0008] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, mlp | 0.3680 | ASC | +0.0000 |

## Notes

- The data set was made for fusion: three weak and different descriptors of the same leaf, 16 leaves per species.
- The three files carry no leaf number, and the shape file lists the species in a different order from the other two, so a leaf's three descriptors are paired by their place inside its species (each file grouped by species, then position). If a file's order inside a species differs, the three views then describe three leaves of one species rather than one leaf; every leaf of a species carries the same label, so the labels are right either way, and each view's own model is unaffected (it is trained and tested on its own rows).
- Acer Campestre has 15 rows in the texture file and 16 in the others (the readme says 1,600 rows for each feature), so that species is left out: 99 species, 1,584 leaves.
- Three leaves per species fall in the test part, so accuracy moves in steps of about 0.003.
- The three descriptors are 192 numbers of one leaf in one file, so they can simply be pooled, and one model given all of them does better (0.9937) than CFA over the three views (0.9874). Fusing views pays when the views cannot be pooled, as with different sites, sensors or laboratories, or a system that publishes only a score; it is not a way to beat a model that already sees everything.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

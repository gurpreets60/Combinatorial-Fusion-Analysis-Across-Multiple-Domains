# MED-14: Maternal health risk

Run 2026-12-13 05:55 (1.67 min). 1,014 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Ahmed M., Kashem M.A., Rahman M., Khatun S. (2020). Review and analysis of risk factor of maternal health in remote area using the Internet of Things (IoT). InECCE2019, Lecture Notes in Electrical Engineering 632, 357-365

## What was done, in order

1. **Split.** One random split (seed 0): 811 training items and 203 test items (6 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3995; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.6732, test **0.6552**.
- CFA's choice (chosen on training): **ASC of AB** (logistic regression, SVM (RBF kernel)): training 0.6769, test **0.6552**.
- No skill on the test part (the training class shares): 0.4039.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6552 (SVM (RBF kernel)), best combination 0.6552 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 6, behind in 2; mean difference **-0.0027** (sd 0.0190); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.24, p = 0.814: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of lr+svm, test 0.6552; difference [+0.0000, +0.0000]: no gain shown.

On the test part, 0 of 24 combinations score better than the best single model, and 1 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6552 (svm (ASC)) | mean 0.5931, range 0.5517 to 0.6552 |
| CFA's choice, test | 0.6552 (ASC of lr+svm) | mean 0.5904, range 0.5517 to 0.6552 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean -0.0027, sd 0.0190, range -0.0542 to +0.0246 |
| Verdict | no gain shown | CFA ahead in 3, tied in 6, behind in 2 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.24, p = 0.814: no gain shown |

Between splits the best single model's test accuracy moved over 0.1034 and the difference over 0.0788 (one split's 95% interval is 0.0210 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.6552 | yes | ASC of lr+svm | 0.6552 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |
| 1 | svm (ASC): 0.5665 | yes | WSCDS of lr+svm+xgb | 0.5567 | -0.0099 [-0.0246, +0.0000] | no gain shown | 2 of 10 | 12% |
| 2 | lr (ASC): 0.5961 | yes | ASC of lr+svm | 0.6207 | +0.0246 [-0.0246, +0.0690] | no gain shown | 2 of 10 | 75% |
| 3 | svm (ASC): 0.5862 | yes | WSCDS of lr+svm+xgb | 0.5911 | +0.0049 [+0.0000, +0.0148] | no gain shown | 3 of 10 | 5% |
| 4 | svm (ASC): 0.6256 | no | ARC of lr+xgb | 0.5714 | -0.0542 [-0.0985, -0.0148] | worse than the best single model | 2 of 10 | 0% |
| 5 | svm (ASC): 0.5665 | yes | WSCDS of lr+svm+xgb | 0.5665 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 3% |
| 6 | svm (ASC): 0.5764 | yes | ASC of lr+svm | 0.5764 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 6% |
| 7 | svm (ASC): 0.6010 | yes | WSCDS of lr+svm+xgb | 0.6059 | +0.0049 [+0.0000, +0.0148] | no gain shown | 5 of 10 | 2% |
| 8 | svm (ASC): 0.6078 | yes | ASC of lr+svm | 0.6078 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 10 | 6% |
| 9 | svm (ASC): 0.5517 | yes | ASC of lr+svm | 0.5517 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 54% |
| 10 | svm (ASC): 0.5911 | yes | ASC of lr+svm | 0.5911 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Ahmed et al. 2020: no open copy of its numbers could be checked | not checked |
| Reproduced here: our XGBoost, 10-fold cross-validation with rows split at random (copies on both sides) | accuracy 0.8511 (sd 0.0329) |
| Ours: best single, chosen on training (test part) | 0.6552 |
| Ours: CFA's choice, chosen on training (test part) | 0.6552 |
| Ours over 11 splits: best single, mean | 0.5931 |
| Ours over 11 splits: CFA's choice, mean | 0.5904 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.6732 | 0.6552 | [0.5862, 0.7192] | - |
| cfa | ASC of lr, svm | 0.6769 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of lr, svm | 0.6769 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of svm, mlp | 0.6658 | 0.6453 | [0.5764, 0.7094] | [-0.0246, +0.0000] no gain shown |
| type:WSCDS | WSCDS of lr, svm | 0.6745 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of lr, svm, mlp | 0.6535 | 0.6207 | [0.5517, 0.6847] | [-0.0640, -0.0099] worse than the best single model |
| type:WSCP | WSCP of lr, svm | 0.6745 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of lr, svm, mlp | 0.6535 | 0.6207 | [0.5517, 0.6847] | [-0.0640, -0.0099] worse than the best single model |
| k2 | ASC of lr, svm | 0.6769 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of lr, svm, mlp | 0.6745 | 0.6552 | [0.5862, 0.7192] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6276 | 0.6276 | 0.5911 | 0.5911 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5524 | 0.5524 | 0.5567 | 0.5567 | yes |  | 0.2 |
| SVM (RBF kernel) | kernel | 0.6732 | 0.6732 | 0.6552 | 0.6552 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.6017 | 0.6017 | 0.6108 | 0.6108 | yes |  | 1.6 |
| neural network (MLP) | neural network | 0.6104 | 0.6104 | 0.5714 | 0.5714 | yes | C | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, svm, mlp | svm (ASC): 0.6178 | ASC of lr+svm: 0.6178 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, svm | 0.5028 | ASC | +0.0000 |
| BC | svm, mlp | 0.3915 | WSCDS | +0.0000 |
| AC | lr, mlp | 0.1717 | ARC | -0.0148 |

## Notes

- 562 rows are exact copies of others. Splitting rows at random puts copies on both sides and overstates accuracy; here every copy of a row stays on one side. The reproduction above splits rows at random, to show the difference.
- 1,014 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

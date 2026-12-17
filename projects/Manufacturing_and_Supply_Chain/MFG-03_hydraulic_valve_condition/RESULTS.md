# MFG-03: Hydraulic valve condition

Run 2026-12-16 15:58 (1.66 min). 2,205 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Helwig N., Pignanelli E., Schutze A. (2015). Condition monitoring of a complex hydraulic system using multivariate statistics. 2015 IEEE International Instrumentation and Measurement Technology Conference (I2MTC), 210-215, paper PPS1-39

## What was done, in order

1. **Split.** One random split (seed 0): 1,763 training items and 442 test items (102 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5065; 4 of 5 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 1 of 6; 2 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = neural network (MLP). The best single model (XGBoost) is **not** among them.
   Every group of two or more of them x 6 types = 6 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9433, test **0.9502**.
- CFA's choice (chosen on training): **WSCP of AB** (SVM (RBF kernel), neural network (MLP)): training 0.8134, test **0.8710**.
- No skill on the test part (the training class shares): 0.5249.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1154, -0.0452]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9502 (XGBoost), best combination 0.8710 (WSCP of AB).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 0, behind in 9; mean difference **-0.1124** (sd 0.1583); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.21, p = 0.252: **no gain shown**.
- Reference without the selection (all 4 models, 66 combinations): CFA's choice WSCP of xgb+mlp, test 0.9683; difference [+0.0000, +0.0385]: no gain shown.

On the test part, 0 of 6 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 1 | 0 of 1 |
| Diversity strength | 0 of 1 | 0 of 1 |
| Performance | 0 of 1 | 0 of 1 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9502 (xgb (ASC)) | mean 0.9570, range 0.9072 to 0.9864 |
| CFA's choice, test | 0.8710 (WSCP of svm+mlp) | mean 0.8446, range 0.5407 to 0.9910 |
| CFA minus best single | -0.0792, 95% CI [-0.1154, -0.0452] | mean -0.1124, sd 0.1583, range -0.4457 to +0.0111 |
| Verdict | worse than the best single model | CFA ahead in 2, tied in 0, behind in 9 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 1, no gain shown: 1, worse: 9 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.21, p = 0.252: no gain shown |

Between splits the best single model's test accuracy moved over 0.0792 and the difference over 0.4568 (one split's 95% interval is 0.0504 wide on average). The best single model was among the selected models in 7 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9502 | no | WSCP of svm+mlp | 0.8710 | -0.0792 [-0.1154, -0.0452] | worse than the best single model | 1 of 6 | 0% |
| 1 | xgb (ASC): 0.9072 | yes | WSCP of lr+xgb | 0.8416 | -0.0656 [-0.0882, -0.0430] | worse than the best single model | 2 of 6 | 0% |
| 2 | xgb (ASC): 0.9819 | yes | WSCP of lr+xgb | 0.9910 | +0.0090 [+0.0023, +0.0181] | beat the best single model | 1 of 6 | 17% |
| 3 | xgb (ASC): 0.9480 | yes | WSCP of svm+xgb | 0.9299 | -0.0181 [-0.0317, -0.0068] | worse than the best single model | 1 of 6 | 0% |
| 4 | xgb (ASC): 0.9774 | no | WSCP of svm+mlp | 0.7398 | -0.2376 [-0.2873, -0.1923] | worse than the best single model | 1 of 6 | 0% |
| 5 | xgb (ASC): 0.9864 | no | WSCP of svm+mlp | 0.5407 | -0.4457 [-0.4955, -0.3959] | worse than the best single model | 1 of 6 | 0% |
| 6 | xgb (ASC): 0.9469 | yes | WSCP of lr+xgb | 0.9580 | +0.0111 [-0.0044, +0.0265] | no gain shown | 1 of 6 | 50% |
| 7 | xgb (ASC): 0.9525 | yes | WSCP of svm+xgb | 0.9321 | -0.0204 [-0.0339, -0.0090] | worse than the best single model | 1 of 6 | 0% |
| 8 | xgb (ASC): 0.9299 | yes | WSCP of svm+xgb | 0.9027 | -0.0271 [-0.0452, -0.0090] | worse than the best single model | 1 of 6 | 0% |
| 9 | xgb (ASC): 0.9819 | yes | WSCP of svm+xgb | 0.9683 | -0.0136 [-0.0249, -0.0045] | worse than the best single model | 1 of 6 | 0% |
| 10 | xgb (ASC): 0.9646 | no | WSCP of lr+mlp | 0.6150 | -0.3496 [-0.3939, -0.3031] | worse than the best single model | 1 of 6 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Helwig et al. 2015, their feature extraction and classifiers, accuracy on the valve condition (the data's own documentation records 'perfect classification achieved' for the cooler and the valve) | 1.0 |
| Ours: best single, chosen on training (test part) | 0.9502 |
| Ours: CFA's choice, chosen on training (test part) | 0.8710 |
| Ours over 11 splits: best single, mean | 0.9570 |
| Ours over 11 splits: CFA's choice, mean | 0.8446 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9433 | 0.9502 | [0.9276, 0.9683] | - |
| cfa | WSCP of svm, mlp | 0.8134 | 0.8710 | [0.8371, 0.9005] | [-0.1154, -0.0452] worse than the best single model |
| type:ASC | ASC of svm, mlp | 0.7941 | 0.8326 | [0.7941, 0.8643] | [-0.1584, -0.0792] worse than the best single model |
| type:ARC | ARC of svm, mlp | 0.6602 | 0.6878 | [0.6425, 0.7308] | [-0.3054, -0.2195] worse than the best single model |
| type:WSCDS | WSCDS of svm, mlp | 0.7941 | 0.8326 | [0.7941, 0.8643] | [-0.1584, -0.0792] worse than the best single model |
| type:WRCDS | WRCDS of svm, mlp | 0.6602 | 0.6878 | [0.6425, 0.7308] | [-0.3054, -0.2195] worse than the best single model |
| type:WSCP | WSCP of svm, mlp | 0.8134 | 0.8710 | [0.8371, 0.9005] | [-0.1154, -0.0452] worse than the best single model |
| type:WRCP | WRCP of svm, mlp | 0.6217 | 0.5973 | [0.5498, 0.6425] | [-0.3982, -0.3077] worse than the best single model |
| k2 | WSCP of svm, mlp | 0.8134 | 0.8710 | [0.8371, 0.9005] | [-0.1154, -0.0452] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8202 | 0.8202 | 0.9140 | 0.9140 | yes |  | 6.2 |
| nearest neighbours | neighbours | 0.3749 | 0.3749 | 0.2941 | 0.2941 | no |  | 0.5 |
| SVM (RBF kernel) | kernel | 0.5638 | 0.5638 | 0.5475 | 0.5475 | yes | A | 0.7 |
| XGBoost | boosted trees | 0.9433 | 0.9433 | 0.9502 | 0.9502 | yes |  | 5072.8 |
| neural network (MLP) | neural network | 0.8281 | 0.8281 | 0.8778 | 0.8778 | yes | B | 22.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9416 | WSCP of xgb+mlp: 0.9671 | [+0.0033, +0.0495] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, mlp | 0.2131 | WSCP | -0.0068 |

## Notes

- The valve is one of the two easy targets of this rig: the paper reports perfect classification of it, so there is no headroom above 1.0 for a combination to find. The hard target of the same rig is the accumulator (9.6% error in this paper, 0.35% in Schneider et al. 2017); it is part of MS-05, which predicts all four components and the stability flag.
- The conditions were set in blocks of about ten consecutive cycles: 145 blocks of constant valve condition. Neighbouring cycles of one block are nearly identical, so a split that cut through a block would leak; whole blocks are drawn instead, here and in the bootstrap and the ten extra splits.
- Each cycle is summarised by the mean, standard deviation, minimum, maximum, median and within-cycle drift (the last fifth minus the first fifth) of each of the 17 sensors: 102 inputs. The paper extracts its features differently, by Pearson correlation with the target, which is a choice made on labels; ours are fixed in advance and the same for every target.
- The other conditions of the rig (cooler, pump leakage, accumulator, stability) are not inputs here: they are other targets of the same experiment.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

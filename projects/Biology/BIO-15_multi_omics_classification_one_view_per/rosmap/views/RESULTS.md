# BIO-15: Alzheimer's disease from three omics types (ROSMAP), one model per view (3 views)

Run 2026-12-14 18:56 (4.14 min). 351 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Wang T. et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. Nature Communications 12, 3445

## What was done, in order

1. **Split.** The authors' own training and test part (70% and 30%): 245 training items and 106 test items (600 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5184; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = mRNA, B = methylation, C = miRNA. The best single model (methylation) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten random 70/30 splits beside the authors' one). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **methylation** (score form): training 0.7306, test **0.6509**.
- CFA's choice (chosen on training): **ARC of ABC** (mRNA, methylation, miRNA): training 0.7796, test **0.8491**.
- No skill on the test part (the training class shares): 0.5189.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.1038, +0.3019]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7925 (mRNA), best combination 0.8679 (WSCDS of ABC).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0669** (sd 0.0552); corrected resampled t-test (Nadeau & Bengio 2003): t = 1.67, p = 0.125: **no gain shown**.

On the test part, 24 of 24 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6509 (methylation (ASC)) | mean 0.7118, range 0.6509 to 0.7736 |
| CFA's choice, test | 0.8491 (ARC of mRNA+methylation+miRNA) | mean 0.7787, range 0.7264 to 0.8491 |
| CFA minus best single | +0.1981, 95% CI [+0.1038, +0.3019] | mean +0.0669, sd 0.0552, range +0.0094 to +0.1981 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 1.67, p = 0.125: no gain shown |

Between splits the best single model's test accuracy moved over 0.1226 and the difference over 0.1887 (one split's 95% interval is 0.1741 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | methylation (ASC): 0.6509 | yes | ARC of mRNA+methylation+miRNA | 0.8491 | +0.1981 [+0.1038, +0.3019] | beat the best single model | 1 of 3 | 100% |
| 1 | mRNA (ASC): 0.7547 | yes | WSCDS of mRNA+methylation | 0.7736 | +0.0189 [-0.0660, +0.1038] | no gain shown | 1 of 3 | 58% |
| 2 | mRNA (ASC): 0.7736 | yes | WSCDS of mRNA+methylation+miRNA | 0.7830 | +0.0094 [-0.0660, +0.0849] | no gain shown | 1 of 3 | 21% |
| 3 | methylation (ASC): 0.7547 | yes | ASC of mRNA+methylation+miRNA | 0.7830 | +0.0283 [-0.0566, +0.1226] | no gain shown | 2 of 3 | 71% |
| 4 | mRNA (ASC): 0.6981 | yes | WSCDS of mRNA+methylation+miRNA | 0.7264 | +0.0283 [-0.0660, +0.1226] | no gain shown | 1 of 3 | 67% |
| 5 | mRNA (ASC): 0.7170 | yes | ARC of mRNA+methylation+miRNA | 0.8208 | +0.1038 [+0.0189, +0.1887] | beat the best single model | 1 of 3 | 96% |
| 6 | mRNA (ASC): 0.7170 | yes | WSCP of mRNA+methylation+miRNA | 0.7358 | +0.0189 [-0.0472, +0.0849] | no gain shown | 1 of 3 | 88% |
| 7 | mRNA (ASC): 0.6981 | yes | ASC of mRNA+methylation+miRNA | 0.7830 | +0.0849 [-0.0094, +0.1698] | no gain shown | 2 of 3 | 92% |
| 8 | methylation (ASC): 0.7075 | yes | ARC of mRNA+methylation+miRNA | 0.7925 | +0.0849 [-0.0189, +0.1887] | no gain shown | 2 of 3 | 92% |
| 9 | mRNA (ASC): 0.6887 | yes | ARC of mRNA+methylation+miRNA | 0.7736 | +0.0849 [+0.0094, +0.1606] | beat the best single model | 1 of 3 | 100% |
| 10 | methylation (ASC): 0.6698 | yes | ASC of mRNA+methylation+miRNA | 0.7453 | +0.0755 [-0.0189, +0.1700] | no gain shown | 1 of 3 | 100% |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang et al., MOGONET (mean of five random 70/30 splits) | 0.815 |
| Wang et al., MOGONET with plain networks per view (mean of five random 70/30 splits) | 0.804 |
| Wang et al., SVM, all inputs (mean of five random 70/30 splits) | 0.77 |
| Wang et al., XGBoost, all inputs (mean of five random 70/30 splits) | 0.76 |
| Wang et al., neural network, all inputs (mean of five random 70/30 splits) | 0.755 |
| Wang et al., nearest neighbours, all inputs (mean of five random 70/30 splits) | 0.657 |
| Wang et al., MOGONET, AUC (mean of five random 70/30 splits) | 0.874 |
| Ours: best single, chosen on training (test part) | 0.6509 |
| Ours: CFA's choice, chosen on training (test part) | 0.8491 |
| Ours over 11 splits: best single, mean | 0.7118 |
| Ours over 11 splits: CFA's choice, mean | 0.7787 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of methylation | 0.7306 | 0.6509 | [0.5566, 0.7358] | - |
| cfa | ARC of mRNA, methylation, miRNA | 0.7796 | 0.8491 | [0.7830, 0.9151] | [+0.1038, +0.3019] beat the best single model |
| type:ASC | ASC of mRNA, methylation, miRNA | 0.7755 | 0.8585 | [0.7830, 0.9245] | [+0.1224, +0.3019] beat the best single model |
| type:ARC | ARC of mRNA, methylation, miRNA | 0.7796 | 0.8491 | [0.7830, 0.9151] | [+0.1038, +0.3019] beat the best single model |
| type:WSCDS | WSCDS of mRNA, methylation, miRNA | 0.7796 | 0.8679 | [0.8019, 0.9340] | [+0.1226, +0.3208] beat the best single model |
| type:WRCDS | WRCDS of mRNA, methylation, miRNA | 0.7796 | 0.8585 | [0.7925, 0.9245] | [+0.1132, +0.3113] beat the best single model |
| type:WSCP | WSCP of mRNA, methylation, miRNA | 0.7755 | 0.8585 | [0.7830, 0.9245] | [+0.1224, +0.3019] beat the best single model |
| type:WRCP | WRCP of mRNA, methylation, miRNA | 0.7796 | 0.8491 | [0.7830, 0.9151] | [+0.1038, +0.3019] beat the best single model |
| k2 | ASC of mRNA, methylation | 0.7592 | 0.8302 | [0.7547, 0.8962] | [+0.0943, +0.2736] beat the best single model |
| k3 | ARC of mRNA, methylation, miRNA | 0.7796 | 0.8491 | [0.7830, 0.9151] | [+0.1038, +0.3019] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| mRNA |  | 0.7184 | 0.7184 | 0.7925 | 0.7925 | yes | A | 18.5 |
| methylation |  | 0.7306 | 0.7306 | 0.6509 | 0.6509 | yes | B | 19.7 |
| miRNA |  | 0.6898 | 0.6898 | 0.7358 | 0.7358 | yes | C | 20.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | mRNA, methylation, miRNA | methylation (ASC): 0.7344 | WSCP of mRNA+methylation+miRNA: 0.9173 | [+0.1118, +0.2693] beat the best single model |
| F1 | mRNA, methylation, miRNA | methylation (ASC): 0.6822 | WRCDS of methylation+miRNA: 0.8033 | [+0.0479, +0.2017] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | mRNA, miRNA | 0.0606 | WSCDS | +0.0283 |
| AB | mRNA, methylation | 0.0586 | ASC | +0.0377 |
| BC | methylation, miRNA | 0.0378 | ASC | +0.0377 |

## Notes

- The authors chose the inputs (by analysis of variance) on their own training part. In the ten random splits that choice has therefore seen some of the test rows, which flatters every model a little.
- The views: mRNA (200 inputs), methylation (200 inputs), miRNA (200 inputs). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

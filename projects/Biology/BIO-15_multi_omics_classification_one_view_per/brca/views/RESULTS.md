# BIO-15: Breast-cancer subtype from three omics types (BRCA), one model per view (3 views)

Run 2026-12-14 21:23 (32.3 min). 875 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Wang T. et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. Nature Communications 12, 3445

## What was done, in order

1. **Split.** The authors' own training and test part (70% and 30%): 612 training items and 263 test items (2503 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4984; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = mRNA, B = methylation, C = miRNA. The best single model (mRNA) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten random 70/30 splits beside the authors' one). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **mRNA** (score form): training 0.8284, test **0.8707**.
- CFA's choice (chosen on training): **WSCDS of AC** (mRNA, miRNA): training 0.8170, test **0.8707**.
- No skill on the test part (the training class shares): 0.4981.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8707 (mRNA), best combination 0.8707 (WSCDS of AC).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 4, behind in 7; mean difference **-0.0093** (sd 0.0134); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.96, p = 0.358: **no gain shown**.

On the test part, 0 of 24 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8707 (mRNA (ASC)) | mean 0.8348, range 0.7985 to 0.8707 |
| CFA's choice, test | 0.8707 (WSCDS of mRNA+miRNA) | mean 0.8254, range 0.7795 to 0.8707 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean -0.0093, sd 0.0134, range -0.0456 to +0.0000 |
| Verdict | no gain shown | CFA ahead in 0, tied in 4, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 9, worse: 2 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.96, p = 0.358: no gain shown |

Between splits the best single model's test accuracy moved over 0.0722 and the difference over 0.0456 (one split's 95% interval is 0.0200 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mRNA (ASC): 0.8707 | yes | WSCDS of mRNA+miRNA | 0.8707 | +0.0000 [+0.0000, +0.0000] | no gain shown | 1 of 3 | 0% |
| 1 | mRNA (ASC): 0.8479 | yes | WSCDS of mRNA+methylation | 0.8479 | +0.0000 [+0.0000, +0.0000] | no gain shown | 1 of 3 | 0% |
| 2 | mRNA (ASC): 0.8441 | yes | WSCDS of mRNA+methylation | 0.8441 | +0.0000 [+0.0000, +0.0000] | no gain shown | 1 of 3 | 0% |
| 3 | mRNA (ASC): 0.7985 | yes | WRCDS of mRNA+methylation | 0.7795 | -0.0190 [-0.0380, -0.0038] | worse than the best single model | 1 of 3 | 0% |
| 4 | mRNA (ASC): 0.8251 | yes | WSCDS of mRNA+methylation | 0.8213 | -0.0038 [-0.0114, +0.0000] | no gain shown | 1 of 3 | 4% |
| 5 | mRNA (ASC): 0.8251 | yes | WSCDS of mRNA+methylation | 0.8251 | +0.0000 [+0.0000, +0.0000] | no gain shown | 1 of 3 | 0% |
| 6 | mRNA (ASC): 0.8289 | yes | WSCDS of mRNA+miRNA | 0.8213 | -0.0076 [-0.0266, +0.0114] | no gain shown | 1 of 3 | 0% |
| 7 | mRNA (ASC): 0.8555 | yes | WSCDS of mRNA+methylation | 0.8479 | -0.0076 [-0.0190, +0.0000] | no gain shown | 2 of 3 | 0% |
| 8 | mRNA (ASC): 0.8403 | yes | WSCP of mRNA+miRNA | 0.7947 | -0.0456 [-0.0684, -0.0228] | worse than the best single model | 1 of 3 | 0% |
| 9 | mRNA (ASC): 0.8289 | yes | WRCDS of mRNA+methylation | 0.8175 | -0.0114 [-0.0304, +0.0038] | no gain shown | 1 of 3 | 0% |
| 10 | mRNA (ASC): 0.8175 | yes | WSCDS of mRNA+methylation | 0.8099 | -0.0076 [-0.0266, +0.0114] | no gain shown | 1 of 3 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang et al., MOGONET (mean of five random 70/30 splits) | 0.829 |
| Wang et al., MOGONET with plain networks per view (mean of five random 70/30 splits) | 0.805 |
| Wang et al., XGBoost, all inputs (mean of five random 70/30 splits) | 0.781 |
| Wang et al., neural network, all inputs (mean of five random 70/30 splits) | 0.754 |
| Wang et al., nearest neighbours, all inputs (mean of five random 70/30 splits) | 0.742 |
| Wang et al., SVM, all inputs (mean of five random 70/30 splits) | 0.729 |
| Wang et al., MOGONET, macro F1 (mean of five random 70/30 splits) | 0.774 |
| Ours: best single, chosen on training (test part) | 0.8707 |
| Ours: CFA's choice, chosen on training (test part) | 0.8707 |
| Ours over 11 splits: best single, mean | 0.8348 |
| Ours over 11 splits: CFA's choice, mean | 0.8254 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mRNA | 0.8284 | 0.8707 | [0.8289, 0.9087] | - |
| cfa | WSCDS of mRNA, miRNA | 0.8170 | 0.8707 | [0.8289, 0.9087] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of mRNA, miRNA | 0.7761 | 0.8403 | [0.7947, 0.8821] | [-0.0570, -0.0076] worse than the best single model |
| type:ARC | ARC of mRNA, miRNA | 0.7859 | 0.8023 | [0.7529, 0.8441] | [-0.1027, -0.0342] worse than the best single model |
| type:WSCDS | WSCDS of mRNA, miRNA | 0.8170 | 0.8707 | [0.8289, 0.9087] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of mRNA, methylation, miRNA | 0.7549 | 0.8213 | [0.7719, 0.8631] | [-0.0837, -0.0190] worse than the best single model |
| type:WSCP | WSCP of mRNA, miRNA | 0.7876 | 0.8555 | [0.8099, 0.8935] | [-0.0380, +0.0038] no gain shown |
| type:WRCP | WRCP of mRNA, methylation, miRNA | 0.7614 | 0.8289 | [0.7795, 0.8707] | [-0.0760, -0.0114] worse than the best single model |
| k2 | WSCDS of mRNA, miRNA | 0.8170 | 0.8707 | [0.8289, 0.9087] | [+0.0000, +0.0000] no gain shown |
| k3 | WSCDS of mRNA, methylation, miRNA | 0.7892 | 0.8593 | [0.8175, 0.8973] | [-0.0342, +0.0114] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| mRNA |  | 0.8284 | 0.8284 | 0.8707 | 0.8707 | yes | A | 55.9 |
| methylation |  | 0.7026 | 0.7026 | 0.7681 | 0.7681 | yes | B | 61.6 |
| miRNA |  | 0.7010 | 0.7010 | 0.7338 | 0.7338 | yes | C | 42.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | mRNA, methylation, miRNA | mRNA (ASC): 0.8386 | WSCDS of mRNA+miRNA: 0.8386 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | mRNA, methylation | 0.2835 | WSCDS | -0.0190 |
| AC | mRNA, miRNA | 0.2284 | WSCDS | +0.0000 |
| BC | methylation, miRNA | 0.0629 | ASC | +0.0038 |

## Notes

- The authors chose the inputs (by analysis of variance) on their own training part. In the ten random splits that choice has therefore seen some of the test rows, which flatters every model a little.
- XGBoost ran on the GPU for this data set (the same settings; on the CPU one split took nine minutes).
- The views: mRNA (1000 inputs), methylation (1000 inputs), miRNA (503 inputs). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

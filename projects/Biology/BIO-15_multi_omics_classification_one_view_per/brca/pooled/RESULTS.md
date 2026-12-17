# BIO-15: Breast-cancer subtype from three omics types (BRCA), all inputs pooled (five models)

Run 2026-12-14 20:50 (91.78 min). 875 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Wang T. et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. Nature Communications 12, 3445

## What was done, in order

1. **Split.** The authors' own training and test part (70% and 30%): 612 training items and 263 test items (2503 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4984; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 9 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten random 70/30 splits beside the authors' one). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.7843, test **0.8251**.
- CFA's choice (chosen on training): **ARC of CD** (SVM (RBF kernel), XGBoost): training 0.7859, test **0.8365**.
- No skill on the test part (the training class shares): 0.4981.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0038, +0.0304]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8251 (SVM (RBF kernel)), best combination 0.8365 (ARC of CD).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 4, behind in 3; mean difference **-0.0003** (sd 0.0196); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.02, p = 0.981: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ARC of svm+xgb, test 0.8365; difference [-0.0038, +0.0304]: no gain shown.

On the test part, 4 of 156 combinations score better than the best single model, and 11 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 2 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 0 of 26 | 1 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8251 (svm (ASC)) | mean 0.7978, range 0.7795 to 0.8251 |
| CFA's choice, test | 0.8365 (ARC of svm+xgb) | mean 0.7974, range 0.7567 to 0.8365 |
| CFA minus best single | +0.0114, 95% CI [-0.0038, +0.0304] | mean -0.0003, sd 0.0196, range -0.0456 to +0.0380 |
| Verdict | no gain shown | CFA ahead in 4, tied in 4, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 9, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.02, p = 0.981: no gain shown |

Between splits the best single model's test accuracy moved over 0.0456 and the difference over 0.0837 (one split's 95% interval is 0.0304 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.8251 | yes | ARC of svm+xgb | 0.8365 | +0.0114 [-0.0038, +0.0304] | no gain shown | 9 of 10 | 3% |
| 1 | svm (ASC): 0.7909 | yes | ASC of svm+mlp | 0.7909 | +0.0000 [-0.0114, +0.0114] | no gain shown | 5 of 10 | 1% |
| 2 | svm (ASC): 0.8099 | yes | ASC of svm+mlp | 0.8061 | -0.0038 [-0.0114, +0.0000] | no gain shown | 5 of 10 | 5% |
| 3 | svm (ASC): 0.7833 | yes | WSCDS of lr+svm | 0.7833 | +0.0000 [+0.0000, +0.0000] | no gain shown | 5 of 10 | 2% |
| 4 | svm (ASC): 0.8023 | yes | WSCP of knn+svm | 0.7567 | -0.0456 [-0.0760, -0.0152] | worse than the best single model | 1 of 10 | 0% |
| 5 | svm (ASC): 0.7985 | yes | ARC of svm+xgb | 0.7985 | +0.0000 [-0.0228, +0.0190] | no gain shown | 5 of 10 | 3% |
| 6 | svm (ASC): 0.7909 | yes | ARC of svm+mlp | 0.7795 | -0.0114 [-0.0380, +0.0152] | no gain shown | 9 of 10 | 3% |
| 7 | mlp (ASC): 0.7795 | yes | ARC of svm+mlp | 0.8175 | +0.0380 [+0.0114, +0.0684] | beat the best single model | 5 of 10 | 19% |
| 8 | svm (ASC): 0.7947 | yes | WSCDS of lr+svm | 0.7985 | +0.0038 [+0.0000, +0.0115] | no gain shown | 5 of 10 | 12% |
| 9 | svm (ASC): 0.7947 | yes | ASC of svm+mlp | 0.7947 | +0.0000 [-0.0152, +0.0152] | no gain shown | 5 of 10 | 3% |
| 10 | svm (ASC): 0.8061 | yes | WSCDS of svm+mlp | 0.8099 | +0.0038 [+0.0000, +0.0114] | no gain shown | 2 of 10 | 8% |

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
| Ours: best single, chosen on training (test part) | 0.8251 |
| Ours: CFA's choice, chosen on training (test part) | 0.8365 |
| Ours over 11 splits: best single, mean | 0.7978 |
| Ours over 11 splits: CFA's choice, mean | 0.7974 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.7843 | 0.8251 | [0.7757, 0.8669] | - |
| cfa | ARC of svm, xgb | 0.7859 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| type:ASC | ASC of svm, mlp | 0.7794 | 0.8099 | [0.7567, 0.8517] | [-0.0342, +0.0038] no gain shown |
| type:ARC | ARC of svm, xgb | 0.7859 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| type:WSCDS | WSCDS of svm, mlp | 0.7859 | 0.8213 | [0.7681, 0.8631] | [-0.0152, +0.0076] no gain shown |
| type:WRCDS | WRCDS of svm, xgb, mlp | 0.7729 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| type:WSCP | WSCP of svm, mlp | 0.7794 | 0.8099 | [0.7567, 0.8517] | [-0.0342, +0.0038] no gain shown |
| type:WRCP | WRCP of svm, xgb, mlp | 0.7712 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| k2 | ARC of svm, xgb | 0.7859 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| k3 | ARC of svm, xgb, mlp | 0.7729 | 0.8365 | [0.7871, 0.8783] | [-0.0038, +0.0304] no gain shown |
| k4 | ARC of knn, svm, xgb, mlp | 0.7663 | 0.8099 | [0.7605, 0.8555] | [-0.0418, +0.0114] no gain shown |
| k5 | ARC of lr, knn, svm, xgb, mlp | 0.7467 | 0.7871 | [0.7338, 0.8328] | [-0.0684, -0.0114] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7042 | 0.7042 | 0.7719 | 0.7719 | yes | A | 18.1 |
| nearest neighbours | neighbours | 0.6634 | 0.6634 | 0.6768 | 0.6768 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7843 | 0.7843 | 0.8251 | 0.8251 | yes | C | 1.5 |
| XGBoost | boosted trees | 0.7386 | 0.7386 | 0.7947 | 0.7947 | yes | D | 667.6 |
| neural network (MLP) | neural network | 0.7614 | 0.7614 | 0.8061 | 0.8061 | yes | E | 1.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | svm (ASC): 0.7762 | WSCDS of svm+mlp: 0.7797 | [-0.0162, +0.0331] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | knn, svm | 0.2868 | WSCDS | -0.0304 |
| CE | svm, mlp | 0.2667 | WSCDS | -0.0038 |
| CD | svm, xgb | 0.2307 | ARC | +0.0114 |
| AC | lr, svm | 0.2288 | ARC | -0.0076 |
| AB | lr, knn | 0.1956 | WRCDS | +0.0076 |
| BD | knn, xgb | 0.1849 | WRCDS | +0.0038 |
| AE | lr, mlp | 0.1732 | ARC | -0.0076 |
| DE | xgb, mlp | 0.1628 | ARC | +0.0114 |
| BE | knn, mlp | 0.0380 | WRCDS | +0.0038 |
| AD | lr, xgb | 0.0162 | WRCDS | +0.0038 |

## Notes

- The authors chose the inputs (by analysis of variance) on their own training part. In the ten random splits that choice has therefore seen some of the test rows, which flatters every model a little.
- XGBoost ran on the GPU for this data set (the same settings; on the CPU one split took nine minutes).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# CHM-08: Aqueous solubility (ESOL), all inputs pooled (five models)

Run 2026-12-16 18:22 (1.98 min). 1,128 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Delaney J.S. (2004). ESOL: estimating aqueous solubility directly from molecular structure. Journal of Chemical Information and Computer Sciences 44, 1000-1005; benchmarked by Wu Z. et al. (2018). MoleculeNet: a benchmark for molecular machine learning. Chemical Science 9, 513-530 (arXiv:1703.00564)

## What was done, in order

1. **Split.** One random split (seed 0): 902 training items and 226 test items (3255 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 2.0705; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 4 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = nearest neighbours, C = SVR (RBF kernel), D = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.6125, test **0.6619**.
- CFA's choice (chosen on training): **WSCP of AD** (ridge regression, XGBoost): training 0.6289, test **0.6564**.
- No skill on the test part (the training mean): 2.1925.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0335, +0.0431]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6619 (XGBoost), best combination 0.6564 (WSCP of AD).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 0, behind in 10; mean difference **-0.0516** (sd 0.0615); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.43, p = 0.182: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.6724; difference [-0.0418, +0.0193]: no gain shown.

On the test part, 1 of 66 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 1 of 11 | 0 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6619 (xgb (ASC)) | mean 0.5804, range 0.5366 to 0.6619 |
| CFA's choice, test | 0.6564 (WSCP of ridge+xgb) | mean 0.6319, range 0.5559 to 0.7755 |
| CFA minus best single | +0.0055, 95% CI [-0.0335, +0.0431] | mean -0.0516, sd 0.0615, range -0.2001 to +0.0055 |
| Verdict | no gain shown | CFA ahead in 1, tied in 0, behind in 10 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 6, worse: 5 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.43, p = 0.182: no gain shown |

Between splits the best single model's test RMSE moved over 0.1253 and the difference over 0.2056 (one split's 95% interval is 0.0940 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.6619 | yes | WSCP of ridge+xgb | 0.6564 | +0.0055 [-0.0335, +0.0431] | no gain shown | 4 of 10 | 2% |
| 1 | xgb (ASC): 0.6011 | yes | WSCP of xgb+mlp | 0.6321 | -0.0311 [-0.0749, +0.0195] | no gain shown | 4 of 10 | 0% |
| 2 | xgb (ASC): 0.6060 | yes | WSCP of ridge+xgb | 0.6590 | -0.0531 [-0.0915, -0.0155] | worse than the best single model | 9 of 10 | 3% |
| 3 | xgb (ASC): 0.5524 | yes | WSCP of xgb+mlp | 0.5671 | -0.0146 [-0.0562, +0.0275] | no gain shown | 8 of 10 | 0% |
| 4 | xgb (ASC): 0.5691 | yes | WSCP of ridge+xgb | 0.5796 | -0.0104 [-0.0631, +0.0401] | no gain shown | 3 of 10 | 0% |
| 5 | xgb (ASC): 0.5755 | no | WSCP of svr+mlp | 0.7755 | -0.2001 [-0.2919, -0.1121] | worse than the best single model | 2 of 10 | 0% |
| 6 | xgb (ASC): 0.5692 | yes | WSCP of svr+xgb | 0.6495 | -0.0803 [-0.1226, -0.0367] | worse than the best single model | 2 of 10 | 0% |
| 7 | xgb (ASC): 0.5546 | yes | WSCP of svr+xgb | 0.5967 | -0.0421 [-0.0834, -0.0016] | worse than the best single model | 3 of 10 | 0% |
| 8 | xgb (ASC): 0.5671 | yes | WSCP of knn+xgb | 0.6869 | -0.1198 [-0.1651, -0.0769] | worse than the best single model | 1 of 10 | 0% |
| 9 | xgb (ASC): 0.5366 | yes | WSCP of ridge+xgb | 0.5559 | -0.0193 [-0.0590, +0.0228] | no gain shown | 5 of 10 | 0% |
| 10 | xgb (ASC): 0.5906 | yes | WSCP of ridge+xgb | 0.5927 | -0.0021 [-0.0422, +0.0400] | no gain shown | 3 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| MoleculeNet 2018, XGBoost on ECFP (best conventional model), test RMSE | 0.99 |
| MoleculeNet 2018, random forest on ECFP, test RMSE | 1.07 |
| MoleculeNet 2018, multitask network on ECFP | 1.12 |
| MoleculeNet 2018, kernel ridge regression on ECFP | 1.53 |
| MoleculeNet 2018, graph convolution (GC) | 0.97 |
| MoleculeNet 2018, directed acyclic graph network (DAG) | 0.82 |
| MoleculeNet 2018, Weave | 0.61 |
| MoleculeNet 2018, message-passing network (MPNN, best of the eight) | 0.58 |
| Delaney 2004, his own equation, 10-fold cross-validation on his training set (as MoleculeNet quotes it) | 0.52 |
| Reproduced here: Delaney's own ESOL prediction, the column in the data file, over all 1,128 molecules: RMSE, MAE | 0.9101, 0.6979 |
| Ours: best single, chosen on training (test part) | 0.6619 |
| Ours: CFA's choice, chosen on training (test part) | 0.6564 |
| Ours over 11 splits: best single, mean | 0.5804 |
| Ours over 11 splits: CFA's choice, mean | 0.6319 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.6125 | 0.6619 | [0.5663, 0.7591] | - |
| cfa | WSCP of ridge, xgb | 0.6289 | 0.6564 | [0.5696, 0.7464] | [-0.0335, +0.0431] no gain shown |
| type:ASC | ASC of ridge, xgb | 0.6424 | 0.6658 | [0.5832, 0.7519] | [-0.0489, +0.0404] no gain shown |
| type:ARC | ARC of ridge, xgb | 0.7920 | 0.8148 | [0.7124, 0.9111] | [-0.2445, -0.0641] worse than the best single model |
| type:WSCDS | WSCDS of ridge, xgb | 0.6427 | 0.6660 | [0.5835, 0.7520] | [-0.0492, +0.0403] no gain shown |
| type:WRCDS | WRCDS of ridge, xgb | 0.7918 | 0.8147 | [0.7122, 0.9109] | [-0.2443, -0.0639] worse than the best single model |
| type:WSCP | WSCP of ridge, xgb | 0.6289 | 0.6564 | [0.5696, 0.7464] | [-0.0335, +0.0431] no gain shown |
| type:WRCP | WRCP of ridge, xgb | 0.8049 | 0.8275 | [0.7238, 0.9233] | [-0.2572, -0.0738] worse than the best single model |
| k2 | WSCP of ridge, xgb | 0.6289 | 0.6564 | [0.5696, 0.7464] | [-0.0335, +0.0431] no gain shown |
| k3 | WSCP of ridge, svr, xgb | 0.6630 | 0.7088 | [0.6137, 0.8062] | [-0.0906, -0.0046] worse than the best single model |
| k4 | WSCP of ridge, knn, svr, xgb | 0.6948 | 0.7387 | [0.6496, 0.8337] | [-0.1269, -0.0327] worse than the best single model |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 0.8187 | 0.9221 | 0.8216 | 0.9524 | yes | A | 2.6 |
| nearest neighbours | neighbours | 1.3180 | 1.3700 | 1.3373 | 1.3961 | yes | B | 0.3 |
| SVR (RBF kernel) | kernel | 0.9806 | 1.0606 | 1.1418 | 1.1934 | yes | C | 3.8 |
| XGBoost | boosted trees | 0.6125 | 0.7752 | 0.6619 | 0.8095 | yes | D | 4.5 |
| neural network (MLP) | neural network | 0.7906 | 0.9116 | 0.8397 | 0.9744 | yes |  | 1.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, knn, svr, xgb | xgb (ASC): 0.4763 | WSCP of ridge+xgb: 0.4765 | [-0.0292, +0.0282] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.0840 | WSCP | -0.0610 |
| BC | knn, svr | 0.0789 | WSCP | +0.0666 |
| AC | ridge, svr | 0.0718 | WSCP | -0.0460 |
| AD | ridge, xgb | 0.0595 | WSCP | +0.0055 |
| AB | ridge, knn | 0.0511 | WSCP | -0.0924 |
| CD | svr, xgb | 0.0381 | WSCP | -0.0761 |

## Notes

- MoleculeNet's ESOL numbers come from an 80/10/10 random split averaged over three runs, with a Gaussian-process hyperparameter search for each model; ours come from one 80/20 split with fixed settings and ten more splits, and nothing is tuned. The 20% test part here plays the part of their 10% test part.
- Delaney's own equation is not refitted: the data file carries his prediction for every molecule, so its error is computed directly and is the same whatever the split. It uses clogP, molecular weight, the proportion of rotatable bonds and the aromatic proportion; the first two are among our descriptors, the last two are not.
- The ESOL prediction column is never an input: it is a published model's answer, kept only as the benchmark.
- MoleculeNet's conventional models all read ECFP, which is one of the five views here; the fused design is the question of whether reading the molecule five ways beats reading it the one best way.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

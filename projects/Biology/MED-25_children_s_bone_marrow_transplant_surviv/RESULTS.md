# MED-25: Children's bone-marrow transplant survival

Run 2026-12-13 06:16 (0.19 min). 187 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Sikora M., Wróbel Ł., Gudyś A. (2019). GuideR: a guided separate-and-conquer rule learning in classification, regression, and survival settings. Knowledge-Based Systems 173, 1-14

## What was done, in order

1. **Split.** One random split (seed 0): 149 training items and 38 test items (29 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 4 of 5 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = neural network (MLP). The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.5748, test **0.5910**.
- CFA's choice (chosen on training): **WRCDS of BC** (nearest neighbours, SVM (RBF kernel)): training 0.5772, test **0.6303**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0406, +0.1212]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6303 (nearest neighbours), best combination 0.6765 (ARC of BD).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 1, behind in 4; mean difference **+0.0169** (sd 0.0532); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.54, p = 0.600: **no gain shown**.
- Reference without the selection (all 4 models, 66 combinations): CFA's choice WRCDS of knn+svm, test 0.6303; difference [-0.0406, +0.1212]: no gain shown.

On the test part, 34 of 66 combinations score better than the best single model, and 15 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 11 | 7 of 11 |
| Diversity strength | 4 of 11 | 8 of 11 |
| Performance | 4 of 11 | 7 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.5910 (svm (ASC)) | mean 0.5752, range 0.4398 to 0.7087 |
| CFA's choice, test | 0.6303 (WRCDS of knn+svm) | mean 0.5922, range 0.4692 to 0.7227 |
| CFA minus best single | +0.0392, 95% CI [-0.0406, +0.1212] | mean +0.0169, sd 0.0532, range -0.0546 to +0.1345 |
| Verdict | no gain shown | CFA ahead in 6, tied in 1, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.54, p = 0.600: no gain shown |

Between splits the best single model's test AUC moved over 0.2689 and the difference over 0.1891 (one split's 95% interval is 0.2117 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.5910 | yes | WRCDS of knn+svm | 0.6303 | +0.0392 [-0.0406, +0.1212] | no gain shown | 4 of 6 | 52% |
| 1 | mlp (ASC): 0.5462 | yes | WSCP of svm+mlp | 0.5462 | +0.0000 [-0.0644, +0.0644] | no gain shown | 4 of 10 | 48% |
| 2 | mlp (ASC): 0.6723 | yes | ARC of svm+mlp | 0.6373 | -0.0350 [-0.1421, +0.0644] | no gain shown | 1 of 3 | 0% |
| 3 | knn (ASC): 0.7087 | no | WRCP of svm+mlp | 0.7227 | +0.0140 [-0.1485, +0.1790] | no gain shown | 1 of 3 | 100% |
| 4 | knn (ASC): 0.5070 | yes | WSCP of knn+mlp | 0.5910 | +0.0840 [-0.0145, +0.1861] | no gain shown | 2 of 6 | 100% |
| 5 | mlp (ASC): 0.4398 | yes | WSCP of svm+mlp | 0.5742 | +0.1345 [-0.0107, +0.2948] | no gain shown | 1 of 3 | 100% |
| 6 | mlp (ASC): 0.6583 | yes | ARC of svm+mlp | 0.6709 | +0.0126 [-0.0364, +0.0695] | no gain shown | 2 of 3 | 100% |
| 7 | knn (ASC): 0.5742 | yes | ARC of knn+svm | 0.5798 | +0.0056 [-0.0672, +0.0834] | no gain shown | 4 of 10 | 4% |
| 8 | mlp (ASC): 0.5238 | yes | ARC of knn+mlp | 0.4692 | -0.0546 [-0.1780, +0.0655] | no gain shown | 3 of 10 | 0% |
| 9 | mlp (ASC): 0.5966 | yes | ASC of svm+mlp | 0.5854 | -0.0112 [-0.2029, +0.1601] | no gain shown | 4 of 6 | 29% |
| 10 | mlp (ASC): 0.5098 | yes | ASC of svm+mlp | 0.5070 | -0.0028 [-0.0710, +0.0638] | no gain shown | 4 of 10 | 58% |

## Beside the paper's numbers

| | Value |
|---|---|
| Sikora et al. 2019 learn survival rules on these children; no single accuracy or AUC to compare | not comparable |
| Ours: best single, chosen on training (test part) | 0.5910 |
| Ours: CFA's choice, chosen on training (test part) | 0.6303 |
| Ours over 11 splits: best single, mean | 0.5752 |
| Ours over 11 splits: CFA's choice, mean | 0.5922 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.5748 | 0.5910 | [0.4072, 0.7750] | - |
| cfa | WRCDS of knn, svm | 0.5772 | 0.6303 | [0.4361, 0.7917] | [-0.0406, +0.1212] no gain shown |
| type:ASC | ASC of knn, svm | 0.5735 | 0.6218 | [0.4327, 0.7871] | [-0.0499, +0.1084] no gain shown |
| type:ARC | ARC of knn, svm | 0.5763 | 0.6289 | [0.4361, 0.7917] | [-0.0406, +0.1159] no gain shown |
| type:WSCDS | WSCDS of knn, mlp | 0.5737 | 0.6555 | [0.4615, 0.8139] | [-0.0532, +0.1905] no gain shown |
| type:WRCDS | WRCDS of knn, svm | 0.5772 | 0.6303 | [0.4361, 0.7917] | [-0.0406, +0.1212] no gain shown |
| type:WSCP | WSCP of knn, svm | 0.5735 | 0.6218 | [0.4327, 0.7871] | [-0.0499, +0.1084] no gain shown |
| type:WRCP | WRCP of knn, svm | 0.5761 | 0.6275 | [0.4343, 0.7885] | [-0.0417, +0.1159] no gain shown |
| k2 | WRCDS of knn, svm | 0.5772 | 0.6303 | [0.4361, 0.7917] | [-0.0406, +0.1212] no gain shown |
| k3 | WSCDS of knn, svm, mlp | 0.5726 | 0.6303 | [0.4403, 0.7945] | [-0.0360, +0.1130] no gain shown |
| k4 | WRCDS of lr, knn, svm, mlp | 0.5577 | 0.6190 | [0.4290, 0.7856] | [-0.0481, +0.0994] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.5147 | 0.5147 | 0.5042 | 0.4972 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5695 | 0.5695 | 0.6303 | 0.6289 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.5748 | 0.5748 | 0.5910 | 0.5882 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.4880 | 0.4880 | 0.5490 | 0.5490 | no |  | 0.5 |
| neural network (MLP) | neural network | 0.5401 | 0.5401 | 0.5602 | 0.5574 | yes | D | 1.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | svm, xgb, mlp | knn (ASC): 0.5526 | WRCDS of svm+mlp: 0.5789 | [-0.2105, +0.2632] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, mlp | 0.2077 | WRCP | -0.0392 |
| CD | svm, mlp | 0.1811 | WSCDS | +0.0140 |
| BD | knn, mlp | 0.1431 | WSCDS | +0.0252 |
| BC | knn, svm | 0.0997 | WRCDS | +0.0000 |
| AC | lr, svm | 0.0960 | ARC | -0.0644 |
| AB | lr, knn | 0.0759 | WRCDS | -0.0364 |

## Notes

- Left out: the survival time (it gives the answer away) and six events after the transplant (relapse, acute and chronic graft-versus-host disease, neutrophil and platelet recovery). They would make this a look back, not a prediction at the transplant.
- Coded inputs (disease, blood groups, match grades) are treated as categories; missing ones get a 'missing' level.
- 187 rows: small, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

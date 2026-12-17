# FIN-05/5year: Polish company bankruptcy, 5th-year data (status after 1 year)

Run 2026-12-13 05:22 (1.74 min). 5,910 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. Expert Systems with Applications 58, 93-101

## What was done, in order

1. **Split.** One random split (seed 0): 4,728 training items and 1,182 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9543, test **0.9475**.
- CFA's choice (chosen on training): **ARC of AC** (nearest neighbours, XGBoost): training 0.9296, test **0.9163**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0419, -0.0210]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9475 (XGBoost), best combination 0.9230 (WSCP of BC).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.0252** (sd 0.0096); corrected resampled t-test (Nadeau & Bengio 2003): t = -4.48, p = 0.001: **worse than the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.9330; difference [-0.0293, -0.0012]: worse than the best single model.

On the test part, 0 of 24 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9475 (xgb (ASC)) | mean 0.9533, range 0.9301 to 0.9695 |
| CFA's choice, test | 0.9163 (ARC of knn+xgb) | mean 0.9281, range 0.9004 to 0.9502 |
| CFA minus best single | -0.0312, 95% CI [-0.0419, -0.0210] | mean -0.0252, sd 0.0096, range -0.0420 to -0.0072 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 2, worse: 9 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -4.48, p = 0.001: worse than the best single model |

Between splits the best single model's test AUC moved over 0.0394 and the difference over 0.0348 (one split's 95% interval is 0.0315 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9475 | yes | ARC of knn+xgb | 0.9163 | -0.0312 [-0.0419, -0.0210] | worse than the best single model | 2 of 10 | 0% |
| 1 | xgb (ASC): 0.9574 | yes | WSCDS of xgb+mlp | 0.9502 | -0.0072 [-0.0247, +0.0103] | no gain shown | 5 of 10 | 0% |
| 2 | xgb (ASC): 0.9531 | yes | ARC of knn+xgb | 0.9263 | -0.0268 [-0.0367, -0.0175] | worse than the best single model | 2 of 10 | 0% |
| 3 | xgb (ASC): 0.9540 | yes | WSCDS of xgb+mlp | 0.9430 | -0.0110 [-0.0251, +0.0026] | no gain shown | 5 of 10 | 0% |
| 4 | xgb (ASC): 0.9690 | yes | WSCDS of lr+xgb | 0.9484 | -0.0206 [-0.0388, -0.0044] | worse than the best single model | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.9435 | yes | WSCDS of lr+xgb | 0.9015 | -0.0420 [-0.0725, -0.0158] | worse than the best single model | 5 of 10 | 0% |
| 6 | xgb (ASC): 0.9441 | yes | WSCDS of xgb+mlp | 0.9130 | -0.0312 [-0.0482, -0.0138] | worse than the best single model | 2 of 10 | 0% |
| 7 | xgb (ASC): 0.9695 | yes | ARC of knn+xgb | 0.9422 | -0.0273 [-0.0367, -0.0192] | worse than the best single model | 2 of 10 | 0% |
| 8 | xgb (ASC): 0.9301 | yes | ARC of knn+xgb | 0.9004 | -0.0297 [-0.0407, -0.0199] | worse than the best single model | 2 of 10 | 0% |
| 9 | xgb (ASC): 0.9614 | yes | WSCDS of lr+xgb | 0.9353 | -0.0261 [-0.0478, -0.0087] | worse than the best single model | 5 of 10 | 0% |
| 10 | xgb (ASC): 0.9568 | yes | WSCDS of xgb+mlp | 0.9325 | -0.0243 [-0.0464, -0.0056] | worse than the best single model | 5 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9475 |
| Ours: CFA's choice, chosen on training (test part) | 0.9163 |
| Ours over 11 splits: best single, mean | 0.9533 |
| Ours over 11 splits: CFA's choice, mean | 0.9281 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9543 | 0.9475 | [0.9191, 0.9714] | - |
| cfa | ARC of knn, xgb | 0.9296 | 0.9163 | [0.8894, 0.9419] | [-0.0419, -0.0210] worse than the best single model |
| type:ASC | ASC of knn, xgb | 0.9263 | 0.9061 | [0.8746, 0.9368] | [-0.0628, -0.0168] worse than the best single model |
| type:ARC | ARC of knn, xgb | 0.9296 | 0.9163 | [0.8894, 0.9419] | [-0.0419, -0.0210] worse than the best single model |
| type:WSCDS | WSCDS of knn, xgb | 0.9289 | 0.9100 | [0.8790, 0.9400] | [-0.0574, -0.0141] worse than the best single model |
| type:WRCDS | WRCDS of knn, xgb | 0.9259 | 0.9114 | [0.8845, 0.9375] | [-0.0478, -0.0247] worse than the best single model |
| type:WSCP | WSCP of knn, xgb | 0.9287 | 0.9097 | [0.8780, 0.9398] | [-0.0578, -0.0143] worse than the best single model |
| type:WRCP | WRCP of knn, xgb | 0.9262 | 0.9119 | [0.8850, 0.9380] | [-0.0473, -0.0243] worse than the best single model |
| k2 | ARC of knn, xgb | 0.9296 | 0.9163 | [0.8894, 0.9419] | [-0.0419, -0.0210] worse than the best single model |
| k3 | WSCP of knn, svm, xgb | 0.9156 | 0.9027 | [0.8664, 0.9385] | [-0.0657, -0.0226] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8255 | 0.8255 | 0.8293 | 0.8294 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.7972 | 0.7972 | 0.7623 | 0.7624 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.8029 | 0.8029 | 0.7620 | 0.7621 | yes | B | 1.0 |
| XGBoost | boosted trees | 0.9543 | 0.9543 | 0.9475 | 0.9475 | yes | C | 3.2 |
| neural network (MLP) | neural network | 0.8407 | 0.8407 | 0.8381 | 0.8381 | yes |  | 5.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | knn, svm, xgb | xgb (ASC): 0.7527 | WSCP of svm+xgb: 0.7089 | [-0.0714, -0.0206] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1603 | WSCP | -0.0245 |
| AB | knn, svm | 0.1180 | WSCDS | +0.0453 |
| AC | knn, xgb | 0.0775 | ARC | -0.0312 |

## Notes

- The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so there is no published number to reproduce here.
- About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; they are clipped to the training 0.5-99.5th percentiles before standardising.
- The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year file has 515 bankrupt firms, so it has one split only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

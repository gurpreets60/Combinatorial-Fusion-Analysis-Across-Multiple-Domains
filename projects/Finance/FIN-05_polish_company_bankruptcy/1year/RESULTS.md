# FIN-05/1year: Polish company bankruptcy, 1st-year data (status after 5 years)

Run 2026-12-13 05:14 (1.91 min). 7,027 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. Expert Systems with Applications 58, 93-101

## What was done, in order

1. **Split.** One random split (seed 0): 5,621 training items and 1,406 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9381, test **0.9758**.
- CFA's choice (chosen on training): **ARC of AC** (nearest neighbours, XGBoost): training 0.9018, test **0.9298**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0593, -0.0325]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9758 (XGBoost), best combination 0.9638 (WSCP of BC).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.0404** (sd 0.0104); corrected resampled t-test (Nadeau & Bengio 2003): t = -6.67, p < 0.001: **worse than the best single model**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of lr+xgb, test 0.9655; difference [-0.0288, +0.0042]: no gain shown.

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
| Best single model, test | 0.9758 (xgb (ASC)) | mean 0.9572, range 0.9331 to 0.9798 |
| CFA's choice, test | 0.9298 (ARC of knn+xgb) | mean 0.9167, range 0.8920 to 0.9480 |
| CFA minus best single | -0.0460, 95% CI [-0.0593, -0.0325] | mean -0.0404, sd 0.0104, range -0.0580 to -0.0282 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 1, worse: 10 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -6.67, p < 0.001: worse than the best single model |

Between splits the best single model's test AUC moved over 0.0467 and the difference over 0.0298 (one split's 95% interval is 0.0634 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9758 | yes | ARC of knn+xgb | 0.9298 | -0.0460 [-0.0593, -0.0325] | worse than the best single model | 2 of 10 | 0% |
| 1 | xgb (ASC): 0.9691 | yes | WSCP of knn+xgb | 0.9346 | -0.0345 [-0.0612, -0.0137] | worse than the best single model | 2 of 10 | 0% |
| 2 | xgb (ASC): 0.9358 | yes | WSCDS of lr+xgb | 0.9076 | -0.0282 [-0.0786, +0.0208] | no gain shown | 5 of 10 | 0% |
| 3 | xgb (ASC): 0.9526 | yes | WSCP of knn+xgb | 0.9175 | -0.0352 [-0.0646, -0.0075] | worse than the best single model | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.9630 | yes | WSCDS of lr+xgb | 0.9332 | -0.0299 [-0.0713, -0.0005] | worse than the best single model | 8 of 10 | 0% |
| 5 | xgb (ASC): 0.9526 | yes | WSCDS of knn+xgb | 0.8974 | -0.0552 [-0.0850, -0.0269] | worse than the best single model | 5 of 10 | 0% |
| 6 | xgb (ASC): 0.9798 | yes | WSCDS of lr+xgb | 0.9480 | -0.0318 [-0.0715, -0.0024] | worse than the best single model | 8 of 10 | 0% |
| 7 | xgb (ASC): 0.9607 | yes | WSCP of knn+xgb | 0.9150 | -0.0457 [-0.0760, -0.0195] | worse than the best single model | 2 of 10 | 0% |
| 8 | xgb (ASC): 0.9331 | yes | WSCP of knn+xgb | 0.8998 | -0.0333 [-0.0547, -0.0127] | worse than the best single model | 2 of 10 | 0% |
| 9 | xgb (ASC): 0.9562 | yes | WSCP of knn+xgb | 0.9093 | -0.0470 [-0.0787, -0.0211] | worse than the best single model | 2 of 10 | 0% |
| 10 | xgb (ASC): 0.9500 | yes | WSCP of svm+xgb | 0.8920 | -0.0580 [-0.1171, -0.0055] | worse than the best single model | 2 of 10 | 8% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9758 |
| Ours: CFA's choice, chosen on training (test part) | 0.9298 |
| Ours over 11 splits: best single, mean | 0.9572 |
| Ours over 11 splits: CFA's choice, mean | 0.9167 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9381 | 0.9758 | [0.9598, 0.9891] | - |
| cfa | ARC of knn, xgb | 0.9018 | 0.9298 | [0.9087, 0.9486] | [-0.0593, -0.0325] worse than the best single model |
| type:ASC | ASC of knn, xgb | 0.8973 | 0.9246 | [0.8842, 0.9590] | [-0.0796, -0.0284] worse than the best single model |
| type:ARC | ARC of knn, xgb | 0.9018 | 0.9298 | [0.9087, 0.9486] | [-0.0593, -0.0325] worse than the best single model |
| type:WSCDS | WSCDS of knn, xgb | 0.8991 | 0.9280 | [0.8868, 0.9619] | [-0.0748, -0.0249] worse than the best single model |
| type:WRCDS | WRCDS of knn, xgb | 0.8941 | 0.9204 | [0.8982, 0.9407] | [-0.0704, -0.0394] worse than the best single model |
| type:WSCP | WSCP of knn, xgb | 0.8999 | 0.9301 | [0.8892, 0.9640] | [-0.0732, -0.0231] worse than the best single model |
| type:WRCP | WRCP of knn, xgb | 0.8871 | 0.9126 | [0.8882, 0.9343] | [-0.0796, -0.0460] worse than the best single model |
| k2 | ARC of knn, xgb | 0.9018 | 0.9298 | [0.9087, 0.9486] | [-0.0593, -0.0325] worse than the best single model |
| k3 | WSCP of knn, svm, xgb | 0.8791 | 0.9298 | [0.8896, 0.9622] | [-0.0734, -0.0239] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7501 | 0.7501 | 0.8017 | 0.8017 | yes |  | 0.1 |
| nearest neighbours | neighbours | 0.6597 | 0.6597 | 0.6470 | 0.6470 | yes | A | 0.2 |
| SVM (RBF kernel) | kernel | 0.6833 | 0.6833 | 0.7217 | 0.7217 | yes | B | 1.5 |
| XGBoost | boosted trees | 0.9381 | 0.9381 | 0.9758 | 0.9758 | yes | C | 3.5 |
| neural network (MLP) | neural network | 0.7309 | 0.7309 | 0.7648 | 0.7648 | yes |  | 6.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | knn, svm, xgb | xgb (ASC): 0.8161 | WSCP of svm+xgb: 0.8131 | [-0.0114, +0.0058] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1453 | WSCP | -0.0120 |
| AB | knn, svm | 0.1013 | WRCDS | +0.0135 |
| AC | knn, xgb | 0.0914 | ARC | -0.0460 |

## Notes

- The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so there is no published number to reproduce here.
- About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; they are clipped to the training 0.5-99.5th percentiles before standardising.
- The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year file has 515 bankrupt firms, so it has one split only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

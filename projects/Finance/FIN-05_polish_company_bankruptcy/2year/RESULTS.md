# FIN-05/2year: Polish company bankruptcy, 2nd-year data (status after 4 years)

Run 2026-12-13 05:17 (2.91 min). 10,173 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Zięba M., Tomczak S.K., Tomczak J.M. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. Expert Systems with Applications 58, 93-101

## What was done, in order

1. **Split.** One random split (seed 0): 8,138 training items and 2,035 test items (64 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9366, test **0.9036**.
- CFA's choice (chosen on training): **WSCP of BC** (SVM (RBF kernel), XGBoost): training 0.9010, test **0.8532**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0919, -0.0082]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9036 (XGBoost), best combination 0.8564 (ARC of AC).
- Over all 11 splits: CFA's choice ahead in **1**, tied in 0, behind in 10; mean difference **-0.0291** (sd 0.0250); corrected resampled t-test (Nadeau & Bengio 2003): t = -1.99, p = 0.074: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.8532; difference [-0.0919, -0.0082]: worse than the best single model.

On the test part, 0 of 24 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9036 (xgb (ASC)) | mean 0.9248, range 0.9036 to 0.9417 |
| CFA's choice, test | 0.8532 (WSCP of svm+xgb) | mean 0.8956, range 0.8532 to 0.9469 |
| CFA minus best single | -0.0504, 95% CI [-0.0919, -0.0082] | mean -0.0291, sd 0.0250, range -0.0646 to +0.0091 |
| Verdict | worse than the best single model | CFA ahead in 1, tied in 0, behind in 10 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 6, worse: 5 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -1.99, p = 0.074: no gain shown |

Between splits the best single model's test AUC moved over 0.0382 and the difference over 0.0737 (one split's 95% interval is 0.0773 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9036 | yes | WSCP of svm+xgb | 0.8532 | -0.0504 [-0.0919, -0.0082] | worse than the best single model | 2 of 10 | 0% |
| 1 | xgb (ASC): 0.9180 | yes | WSCP of svm+xgb | 0.8993 | -0.0187 [-0.0624, +0.0186] | no gain shown | 2 of 10 | 0% |
| 2 | xgb (ASC): 0.9075 | yes | WSCP of svm+xgb | 0.8895 | -0.0180 [-0.0596, +0.0253] | no gain shown | 2 of 10 | 0% |
| 3 | xgb (ASC): 0.9176 | yes | WSCP of svm+xgb | 0.9091 | -0.0085 [-0.0384, +0.0219] | no gain shown | 2 of 10 | 0% |
| 4 | xgb (ASC): 0.9355 | yes | WSCP of svm+xgb | 0.9332 | -0.0023 [-0.0254, +0.0233] | no gain shown | 5 of 10 | 0% |
| 5 | xgb (ASC): 0.9182 | yes | WSCP of svm+xgb | 0.8654 | -0.0527 [-0.1086, -0.0044] | worse than the best single model | 8 of 10 | 0% |
| 6 | xgb (ASC): 0.9379 | yes | WSCP of svm+xgb | 0.9469 | +0.0091 [-0.0215, +0.0372] | no gain shown | 5 of 10 | 2% |
| 7 | xgb (ASC): 0.9400 | yes | WSCP of svm+xgb | 0.8754 | -0.0646 [-0.1095, -0.0255] | worse than the best single model | 2 of 10 | 0% |
| 8 | xgb (ASC): 0.9285 | yes | WSCP of svm+xgb | 0.8714 | -0.0571 [-0.1055, -0.0115] | worse than the best single model | 8 of 10 | 0% |
| 9 | xgb (ASC): 0.9242 | yes | WSCP of svm+xgb | 0.9091 | -0.0150 [-0.0547, +0.0190] | no gain shown | 2 of 10 | 0% |
| 10 | xgb (ASC): 0.9417 | yes | WSCP of svm+xgb | 0.8995 | -0.0423 [-0.0829, -0.0055] | worse than the best single model | 2 of 10 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Zięba et al. 2016: boosted trees with synthetic features (AUC per horizon); no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9036 |
| Ours: CFA's choice, chosen on training (test part) | 0.8532 |
| Ours over 11 splits: best single, mean | 0.9248 |
| Ours over 11 splits: CFA's choice, mean | 0.8956 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9366 | 0.9036 | [0.8671, 0.9391] | - |
| cfa | WSCP of svm, xgb | 0.9010 | 0.8532 | [0.7900, 0.9099] | [-0.0919, -0.0082] worse than the best single model |
| type:ASC | ASC of svm, xgb | 0.8948 | 0.8484 | [0.7852, 0.9050] | [-0.0988, -0.0108] worse than the best single model |
| type:ARC | ARC of knn, xgb | 0.8873 | 0.8564 | [0.8215, 0.8917] | [-0.0610, -0.0319] worse than the best single model |
| type:WSCDS | WSCDS of svm, xgb | 0.8909 | 0.8458 | [0.7829, 0.9034] | [-0.1020, -0.0115] worse than the best single model |
| type:WRCDS | WRCDS of knn, xgb | 0.8803 | 0.8491 | [0.8133, 0.8844] | [-0.0698, -0.0372] worse than the best single model |
| type:WSCP | WSCP of svm, xgb | 0.9010 | 0.8532 | [0.7900, 0.9099] | [-0.0919, -0.0082] worse than the best single model |
| type:WRCP | WRCP of knn, xgb | 0.8687 | 0.8364 | [0.7998, 0.8725] | [-0.0853, -0.0467] worse than the best single model |
| k2 | WSCP of svm, xgb | 0.9010 | 0.8532 | [0.7900, 0.9099] | [-0.0919, -0.0082] worse than the best single model |
| k3 | WSCP of knn, svm, xgb | 0.8722 | 0.8255 | [0.7661, 0.8800] | [-0.1201, -0.0409] worse than the best single model |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7423 | 0.7423 | 0.6347 | 0.6347 | yes |  | 1.1 |
| nearest neighbours | neighbours | 0.6381 | 0.6381 | 0.5991 | 0.5990 | yes | A | 0.0 |
| SVM (RBF kernel) | kernel | 0.7012 | 0.7012 | 0.6714 | 0.6714 | yes | B | 3.0 |
| XGBoost | boosted trees | 0.9366 | 0.9366 | 0.9036 | 0.9036 | yes | C | 3.8 |
| neural network (MLP) | neural network | 0.7224 | 0.7224 | 0.6781 | 0.6780 | yes |  | 7.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | knn, svm, xgb | xgb (ASC): 0.6084 | WSCP of svm+xgb: 0.6000 | [-0.0213, +0.0068] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1714 | WSCP | -0.0504 |
| AB | knn, svm | 0.1338 | WRCP | -0.0006 |
| AC | knn, xgb | 0.0873 | ARC | -0.0472 |

## Notes

- The paper is behind Elsevier's paywall, and no open source quoting its AUC values per horizon was found, so there is no published number to reproduce here.
- About 1.3-1.8% of the ratios are missing: filled with the training median. Ratios have extreme values; they are clipped to the training 0.5-99.5th percentiles before standardising.
- The extra-split rule (at most 500 items in the rarest class) applies to four of the five files; the 4th-year file has 515 bankrupt firms, so it has one split only.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

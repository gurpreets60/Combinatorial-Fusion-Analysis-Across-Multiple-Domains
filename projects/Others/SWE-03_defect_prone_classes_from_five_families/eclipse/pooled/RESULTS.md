# SWE-03: Defect-prone classes, Eclipse JDT Core, all inputs pooled (five models)

Run 2026-12-14 18:25 (1.5 min). 997 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: D'Ambros M., Lanza M., Robbes R. (2012). Evaluating defect prediction approaches: a benchmark and an extensive comparison. Empirical Software Engineering 17(4-5), 531-577

## What was done, in order

1. **Split.** One random split (seed 0): 797 training items and 200 test items (76 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = nearest neighbours, B = SVM (RBF kernel), C = XGBoost. The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8657, test **0.8517**.
- CFA's choice (chosen on training): **WSCDS of ABC** (nearest neighbours, SVM (RBF kernel), XGBoost): training 0.8694, test **0.8770**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0098, +0.0631]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8730 (SVM (RBF kernel)), best combination 0.8823 (ASC of BC).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0047** (sd 0.0117); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.68, p = 0.511: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of lr+knn+svm+xgb, test 0.8820; difference [-0.0035, +0.0692]: no gain shown.

On the test part, 24 of 24 combinations score better than the best single model, and 18 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8517 (xgb (ASC)) | mean 0.8590, range 0.7940 to 0.9031 |
| CFA's choice, test | 0.8770 (WSCDS of knn+svm+xgb) | mean 0.8637, range 0.8098 to 0.9138 |
| CFA minus best single | +0.0253, 95% CI [-0.0098, +0.0631] | mean +0.0047, sd 0.0117, range -0.0172 to +0.0253 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.68, p = 0.511: no gain shown |

Between splits the best single model's test AUC moved over 0.1091 and the difference over 0.0425 (one split's 95% interval is 0.0563 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.8517 | yes | WSCDS of knn+svm+xgb | 0.8770 | +0.0253 [-0.0098, +0.0631] | no gain shown | 2 of 10 | 100% |
| 1 | xgb (ASC): 0.8555 | yes | WSCP of lr+svm+xgb | 0.8383 | -0.0172 [-0.0535, +0.0126] | no gain shown | 3 of 10 | 0% |
| 2 | xgb (ASC): 0.8540 | yes | ARC of svm+xgb+mlp | 0.8607 | +0.0067 [-0.0288, +0.0399] | no gain shown | 3 of 10 | 41% |
| 3 | xgb (ASC): 0.8675 | yes | WSCDS of lr+xgb | 0.8618 | -0.0057 [-0.0436, +0.0325] | no gain shown | 3 of 10 | 17% |
| 4 | xgb (ASC): 0.8326 | yes | ARC of knn+xgb | 0.8324 | -0.0002 [-0.0233, +0.0253] | no gain shown | 7 of 10 | 60% |
| 5 | xgb (ASC): 0.8808 | yes | WSCDS of lr+svm+xgb+mlp | 0.8888 | +0.0080 [-0.0133, +0.0305] | no gain shown | 7 of 10 | 34% |
| 6 | xgb (ASC): 0.8734 | yes | WRCDS of svm+xgb | 0.8707 | -0.0028 [-0.0163, +0.0097] | no gain shown | 2 of 10 | 0% |
| 7 | xgb (ASC): 0.9031 | yes | ASC of lr+knn+xgb | 0.9138 | +0.0107 [-0.0148, +0.0423] | no gain shown | 3 of 10 | 56% |
| 8 | xgb (ASC): 0.8865 | yes | WSCP of lr+svm+xgb | 0.8991 | +0.0126 [-0.0067, +0.0375] | no gain shown | 2 of 10 | 62% |
| 9 | xgb (ASC): 0.7940 | yes | ARC of svm+xgb | 0.8098 | +0.0158 [-0.0082, +0.0417] | no gain shown | 2 of 10 | 100% |
| 10 | xgb (ASC): 0.8503 | yes | WSCP of svm+xgb+mlp | 0.8483 | -0.0020 [-0.0369, +0.0291] | no gain shown | 3 of 10 | 0% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8657 | 0.8517 | [0.7643, 0.9256] | - |
| cfa | WSCDS of knn, svm, xgb | 0.8694 | 0.8770 | [0.8044, 0.9378] | [-0.0098, +0.0631] no gain shown |
| type:ASC | ASC of knn, svm, xgb | 0.8687 | 0.8761 | [0.8023, 0.9367] | [-0.0109, +0.0627] no gain shown |
| type:ARC | ARC of svm, xgb | 0.8673 | 0.8775 | [0.8018, 0.9398] | [+0.0016, +0.0562] beat the best single model |
| type:WSCDS | WSCDS of knn, svm, xgb | 0.8694 | 0.8770 | [0.8044, 0.9378] | [-0.0098, +0.0631] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.8670 | 0.8774 | [0.8018, 0.9398] | [+0.0010, +0.0565] beat the best single model |
| type:WSCP | WSCP of knn, svm, xgb | 0.8689 | 0.8759 | [0.8020, 0.9365] | [-0.0112, +0.0627] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.8670 | 0.8773 | [0.8014, 0.9398] | [+0.0010, +0.0563] beat the best single model |
| k2 | ARC of svm, xgb | 0.8673 | 0.8775 | [0.8018, 0.9398] | [+0.0016, +0.0562] beat the best single model |
| k3 | WSCDS of knn, svm, xgb | 0.8694 | 0.8770 | [0.8044, 0.9378] | [-0.0098, +0.0631] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8442 | 0.8442 | 0.8167 | 0.8169 | yes |  | 2.2 |
| nearest neighbours | neighbours | 0.8362 | 0.8362 | 0.8441 | 0.8447 | yes | A | 0.7 |
| SVM (RBF kernel) | kernel | 0.8386 | 0.8386 | 0.8730 | 0.8728 | yes | B | 0.1 |
| XGBoost | boosted trees | 0.8657 | 0.8657 | 0.8517 | 0.8517 | yes | C | 54.5 |
| neural network (MLP) | neural network | 0.8094 | 0.8094 | 0.8477 | 0.8485 | yes |  | 4.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | knn, svm, xgb | knn (ASC): 0.6899 | WSCDS of knn+xgb: 0.7194 | [-0.0374, +0.0966] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | svm, xgb | 0.1551 | ARC | +0.0045 |
| AC | knn, xgb | 0.1256 | WSCDS | +0.0097 |
| AB | knn, svm | 0.1185 | WSCDS | -0.0032 |

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# MED-01: Heart-failure survival

Run 2026-12-13 05:14 (1.46 min). 299 rows. Measure: MCC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Chicco D., Jurman G. (2020). Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone. BMC Medical Informatics and Decision Making 20, 16 (Table 4: all clinical features, mean of 100 executions)

## What was done, in order

1. **Split.** One random split (seed 0): 239 training items and 60 test items (11 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of MCC: 0.0000; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 13 of 45; 9 candidates; kept (the best performers of the candidates): A = logistic regression, B = linear discriminant, C = naive Bayes, D = SVM (RBF kernel), E = random forest, F = extra trees. The best single model (SVM (RBF kernel)) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **SVM (RBF kernel)** (score form): training 0.4791, test **0.3838**.
- CFA's choice (chosen on training): **WRCP of BCE** (linear discriminant, naive Bayes, random forest): training 0.5263, test **0.4307**.
- No skill on the test part (the training class shares): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.1119, +0.2375]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.5617 (naive Bayes), best combination 0.5827 (WRCP of CE).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 1, behind in 5; mean difference **+0.0226** (sd 0.1000); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.39, p = 0.707: **no gain shown**.

On the test part, 166 of 342 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 23 of 57 | 32 of 57 |
| Diversity strength | 34 of 57 | 17 of 57 |
| Performance | 27 of 57 | 33 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.3838 (svm (ASC)) | mean 0.3417, range 0.1755 to 0.4645 |
| CFA's choice, test | 0.4307 (WRCP of lda+nb+rf) | mean 0.3644, range 0.1765 to 0.5123 |
| CFA minus best single | +0.0469, 95% CI [-0.1119, +0.2375] | mean +0.0226, sd 0.1000, range -0.1371 to +0.2280 |
| Verdict | no gain shown | CFA ahead in 5, tied in 1, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.39, p = 0.707: no gain shown |

Between splits the best single model's test MCC moved over 0.2890 and the difference over 0.3652 (one split's 95% interval is 0.3597 wide on average). The best single model was among the selected models in 9 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | svm (ASC): 0.3838 | yes | WRCP of lda+nb+rf | 0.4307 | +0.0469 [-0.1119, +0.2375] | no gain shown | 13 of 45 | 49% |
| 1 | xgb (ASC): 0.2298 | yes | WSCDS of nb+tree+xgb | 0.1765 | -0.0533 [-0.2201, +0.1069] | no gain shown | 10 of 45 | 24% |
| 2 | rf (ASC): 0.4247 | no | ARC of svm+tree | 0.2876 | -0.1371 [-0.3323, +0.0425] | no gain shown | 7 of 45 | 32% |
| 3 | rf (ASC): 0.4019 | yes | ASC of lda+nb+svm+rf | 0.5123 | +0.1104 [-0.0834, +0.3192] | no gain shown | 28 of 45 | 92% |
| 4 | rf (ASC): 0.3925 | no | ASC of svm+tree+xgb+mlp | 0.3547 | -0.0378 [-0.2347, +0.1268] | no gain shown | 7 of 45 | 74% |
| 5 | rf (ASC): 0.3941 | yes | WSCP of nb+svm+tree+et | 0.3742 | -0.0199 [-0.2099, +0.1642] | no gain shown | 24 of 45 | 65% |
| 6 | lda (ASC): 0.1755 | yes | ARC of lda+rf | 0.2968 | +0.1213 [-0.0490, +0.3296] | no gain shown | 8 of 45 | 97% |
| 7 | et (ASC): 0.2019 | yes | ARC of lda+tree+et | 0.4300 | +0.2280 [+0.0412, +0.4303] | beat the best single model | 9 of 45 | 99% |
| 8 | rf (ASC): 0.3187 | yes | ASC of lda+rf+mlp | 0.3362 | +0.0175 [-0.1039, +0.1708] | no gain shown | 27 of 45 | 35% |
| 9 | nb (ASC): 0.3716 | yes | WSCDS of nb+et | 0.3446 | -0.0270 [-0.2108, +0.1499] | no gain shown | 8 of 45 | 79% |
| 10 | svm (ASC): 0.4645 | yes | WSCDS of lda+nb | 0.4645 | +0.0000 [-0.1770, +0.1866] | no gain shown | 25 of 45 | 69% |

## Beside the paper's numbers

| | Value |
|---|---|
| Chicco & Jurman 2020, random forests (best of ten methods): MCC | 0.384 |
| ... F1 | 0.547 |
| ... accuracy | 0.74 |
| ... ROC AUC | 0.8 |
| Chicco & Jurman 2020, gradient boosting: MCC | 0.367 |
| Chicco & Jurman 2020, decision tree: MCC | 0.376 |
| Reproduced here: our random forest, 100 random 80/20 splits (their set-up) | MCC 0.3694 (sd 0.1106), F1 0.5334 (sd 0.0889), accuracy 0.7387 (sd 0.0491), AUC 0.7874 (sd 0.0573) |
| Ours: best single, chosen on training (test part) | 0.3838 |
| Ours: CFA's choice, chosen on training (test part) | 0.4307 |
| Ours over 11 splits: best single, mean | 0.3417 |
| Ours over 11 splits: CFA's choice, mean | 0.3644 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of svm | 0.4791 | 0.3838 | [0.1265, 0.6473] | - |
| cfa | WRCP of lda, nb, rf | 0.5263 | 0.4307 | [0.1809, 0.6826] | [-0.1119, +0.2375] no gain shown |
| type:ASC | ASC of lr, lda, et | 0.5068 | 0.3205 | [0.0534, 0.5616] | [-0.2381, +0.1302] no gain shown |
| type:ARC | ARC of lda, nb, rf | 0.5199 | 0.4307 | [0.1809, 0.6826] | [-0.1119, +0.2375] no gain shown |
| type:WSCDS | WSCDS of nb, svm, rf | 0.5080 | 0.4926 | [0.2403, 0.7444] | [-0.0327, +0.2839] no gain shown |
| type:WRCDS | WRCDS of lr, lda, svm | 0.5159 | 0.2739 | [0.0095, 0.5303] | [-0.2224, -0.0261] worse than the best single model |
| type:WSCP | WSCP of lr, nb, rf | 0.5127 | 0.5379 | [0.2899, 0.7742] | [-0.0029, +0.3418] no gain shown |
| type:WRCP | WRCP of lda, nb, rf | 0.5263 | 0.4307 | [0.1809, 0.6826] | [-0.1119, +0.2375] no gain shown |
| k2 | ARC of lr, svm | 0.5080 | 0.2999 | [0.0299, 0.5521] | [-0.1778, +0.0000] no gain shown |
| k3 | WRCP of lda, nb, rf | 0.5263 | 0.4307 | [0.1809, 0.6826] | [-0.1119, +0.2375] no gain shown |
| k4 | ARC of lda, svm, rf, et | 0.5070 | 0.3687 | [0.1070, 0.5910] | [-0.2041, +0.1858] no gain shown |
| k5 | WSCDS of lr, lda, svm, rf, et | 0.5070 | 0.3687 | [0.1070, 0.5910] | [-0.2041, +0.1858] no gain shown |
| k6 | WSCDS of lr, lda, nb, svm, rf, et | 0.4953 | 0.4170 | [0.1708, 0.6366] | [-0.1653, +0.2407] no gain shown |

## Every model

Training = out-of-fold MCC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.4530 | 0.4530 | 0.3742 | 0.3742 | yes | A | 0.0 |
| linear discriminant | linear | 0.4785 | 0.4785 | 0.3268 | 0.3547 | yes | B | 0.0 |
| naive Bayes | probabilistic | 0.4374 | 0.4374 | 0.5617 | 0.5617 | yes | C | 0.0 |
| nearest neighbours | neighbours | 0.3536 | 0.3536 | 0.3205 | 0.3205 | yes |  | 0.4 |
| SVM (RBF kernel) | kernel | 0.4791 | 0.4791 | 0.3838 | 0.3838 | yes | D | 0.0 |
| decision tree | single tree | 0.3336 | 0.3336 | 0.3225 | 0.3225 | yes |  | 0.0 |
| random forest | bagged trees | 0.4785 | 0.4785 | 0.4169 | 0.4169 | yes | E | 4.6 |
| extra trees | bagged trees | 0.4351 | 0.4351 | 0.3205 | 0.3205 | yes | F | 3.7 |
| XGBoost | boosted trees | 0.4348 | 0.4348 | 0.2330 | 0.2330 | yes |  | 0.7 |
| neural network (MLP) | neural network | 0.4252 | 0.4252 | 0.2999 | 0.2999 | yes |  | 1.5 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, lda, svm, rf, et, xgb | rf (ASC): 0.7959 | WRCP of lr+rf: 0.8062 | [-0.0369, +0.0547] no gain shown |
| F1 | lr, lda, nb, svm, rf, et | lda (ASC): 0.5366 | WRCP of lda+nb+rf: 0.6154 | [+0.0135, +0.1819] beat the best single model |
| accuracy | lr, lda, nb, svm, rf, xgb | xgb (ASC): 0.7000 | ASC of lr+nb+xgb: 0.8167 | [+0.0500, +0.2000] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | nb, svm | 0.2127 | WRCDS | -0.1779 |
| CF | nb, et | 0.2078 | ARC | -0.1692 |
| CE | nb, rf | 0.2063 | WSCP | -0.0972 |
| AC | lr, nb | 0.1291 | ARC | -0.0357 |
| BC | lda, nb | 0.1208 | WRCDS | -0.1311 |
| BE | lda, rf | 0.1173 | WSCDS | -0.0244 |
| BF | lda, et | 0.1116 | WRCDS | -0.0063 |
| BD | lda, svm | 0.1082 | ASC | -0.0839 |
| AE | lr, rf | 0.1048 | WRCDS | -0.0151 |
| AD | lr, svm | 0.1000 | ARC | -0.0839 |
| AF | lr, et | 0.0999 | ARC | -0.1019 |
| DE | svm, rf | 0.0688 | ARC | +0.0252 |
| DF | svm, et | 0.0432 | ASC | -0.0392 |
| EF | rf, et | 0.0315 | WRCDS | +0.0000 |
| AB | lr, lda | 0.0185 | ARC | -0.0743 |

## Notes

- The follow-up period (`time`) is left out, as in the paper's main table: patients who died were followed for less time, so it carries the answer. The paper's Table 11 adds it back.
- MCC needs a cut on the fused score: the cut that maximises MCC on the training part (out of fold). The paper labels at probability 0.5, as our reproduction does.
- The paper averages 100 random 80/20 splits of 60 test patients; our main result is one split (60 test patients) plus 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

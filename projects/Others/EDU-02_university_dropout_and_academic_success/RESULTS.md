# EDU-02: University dropout and academic success

Run 2026-12-13 05:05 (3.93 min). 4,424 rows. Measure: macro F1 (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Martins M.V., Tolledo D., Machado J., Baptista L.M.T., Realinho V. (2021). Early prediction of student's performance in higher education: a case study. Trends and Applications in Information Systems and Technologies (WorldCIST 2021), Advances in Intelligent Systems and Computing 1365, 166-175

## What was done, in order

1. **Split.** One random split (seed 0): 3,539 training items and 885 test items (36 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of macro F1: 0.2220; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 24 of 45; 10 candidates; kept (the best performers of the candidates): A = logistic regression, B = linear discriminant, C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.6991, test **0.7164**.
- CFA's choice (chosen on training): **ARC of BE** (linear discriminant, XGBoost): training 0.7096, test **0.7282**.
- No skill on the test part (the training class shares): 0.2221.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0161, +0.0415]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7318 (neural network (MLP)), best combination 0.7495 (ASC of EF).
- Over all 11 splits: CFA's choice ahead in **10**, tied in 0, behind in 1; mean difference **+0.0060** (sd 0.0041); corrected resampled t-test (Nadeau & Bengio 2003): t = 2.47, p = 0.033: **beat the best single model**.

On the test part, 305 of 342 combinations score better than the best single model, and 195 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 54 of 57 | 49 of 57 |
| Diversity strength | 55 of 57 | 49 of 57 |
| Performance | 53 of 57 | 45 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7164 (lr (ASC)) | mean 0.7013, range 0.6779 to 0.7185 |
| CFA's choice, test | 0.7282 (ARC of lda+xgb) | mean 0.7072, range 0.6814 to 0.7282 |
| CFA minus best single | +0.0118, 95% CI [-0.0161, +0.0415] | mean +0.0060, sd 0.0041, range -0.0021 to +0.0118 |
| Verdict | no gain shown | CFA ahead in 10, tied in 0, behind in 1 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 2.47, p = 0.033: beat the best single model |

Between splits the best single model's test macro F1 moved over 0.0406 and the difference over 0.0139 (one split's 95% interval is 0.0407 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.7164 | yes | ARC of lda+xgb | 0.7282 | +0.0118 [-0.0161, +0.0415] | no gain shown | 24 of 45 | 89% |
| 1 | xgb (ASC): 0.6991 | yes | ARC of lda+xgb | 0.7101 | +0.0110 [-0.0057, +0.0290] | no gain shown | 23 of 45 | 75% |
| 2 | mlp (ASC): 0.7062 | yes | WRCDS of lda+xgb+mlp | 0.7133 | +0.0071 [-0.0044, +0.0200] | no gain shown | 23 of 45 | 97% |
| 3 | mlp (ASC): 0.7048 | yes | ARC of lda+xgb+mlp | 0.7079 | +0.0031 [-0.0135, +0.0202] | no gain shown | 23 of 45 | 64% |
| 4 | xgb (ASC): 0.7096 | yes | ARC of lr+lda+xgb+mlp | 0.7171 | +0.0075 [-0.0173, +0.0351] | no gain shown | 23 of 45 | 86% |
| 5 | mlp (ASC): 0.6955 | yes | ARC of lda+svm+xgb+mlp | 0.6934 | -0.0021 [-0.0189, +0.0142] | no gain shown | 23 of 45 | 59% |
| 6 | xgb (ASC): 0.6956 | no | WSCP of lr+rf+et+mlp | 0.6986 | +0.0030 [-0.0241, +0.0286] | no gain shown | 11 of 45 | 80% |
| 7 | lr (ASC): 0.7185 | yes | WRCDS of lr+lda | 0.7224 | +0.0039 [-0.0021, +0.0114] | no gain shown | 11 of 45 | 42% |
| 8 | xgb (ASC): 0.6779 | yes | ARC of lda+xgb+mlp | 0.6814 | +0.0035 [-0.0176, +0.0243] | no gain shown | 26 of 45 | 64% |
| 9 | xgb (ASC): 0.7066 | yes | ASC of lda+xgb+mlp | 0.7163 | +0.0097 [-0.0176, +0.0381] | no gain shown | 25 of 45 | 77% |
| 10 | lr (ASC): 0.6838 | yes | ARC of lr+lda+et+xgb | 0.6909 | +0.0072 [-0.0168, +0.0313] | no gain shown | 23 of 45 | 49% |

## Beside the paper's numbers

| | Value |
|---|---|
| Martins et al. 2021: the data set's first study (boosting and other classifiers, F1 per class); no open copy of its numbers could be checked | not checked |
| Reproduced here: our XGBoost, 10-fold cross-validation | macro F1 0.7085 (sd 0.0223), accuracy 0.7782 (sd 0.0174) |
| Ours: best single, chosen on training (test part) | 0.7164 |
| Ours: CFA's choice, chosen on training (test part) | 0.7282 |
| Ours over 11 splits: best single, mean | 0.7013 |
| Ours over 11 splits: CFA's choice, mean | 0.7072 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.6991 | 0.7164 | [0.6834, 0.7474] | - |
| cfa | ARC of lda, xgb | 0.7096 | 0.7282 | [0.6973, 0.7594] | [-0.0161, +0.0415] no gain shown |
| type:ASC | ASC of lr, lda, xgb | 0.7063 | 0.7387 | [0.7042, 0.7714] | [+0.0008, +0.0455] beat the best single model |
| type:ARC | ARC of lda, xgb | 0.7096 | 0.7282 | [0.6973, 0.7594] | [-0.0161, +0.0415] no gain shown |
| type:WSCDS | WSCDS of lr, lda, xgb, mlp | 0.7082 | 0.7386 | [0.7049, 0.7701] | [-0.0024, +0.0471] no gain shown |
| type:WRCDS | WRCDS of lr, lda, et, xgb | 0.7076 | 0.7305 | [0.6967, 0.7629] | [-0.0013, +0.0309] no gain shown |
| type:WSCP | WSCP of lr, lda, xgb | 0.7069 | 0.7387 | [0.7042, 0.7714] | [+0.0008, +0.0455] beat the best single model |
| type:WRCP | WRCP of lr, lda, xgb | 0.7067 | 0.7331 | [0.6989, 0.7649] | [-0.0016, +0.0355] no gain shown |
| k2 | ARC of lda, xgb | 0.7096 | 0.7282 | [0.6973, 0.7594] | [-0.0161, +0.0415] no gain shown |
| k3 | ARC of lr, lda, xgb | 0.7077 | 0.7343 | [0.6998, 0.7654] | [-0.0009, +0.0380] no gain shown |
| k4 | WSCDS of lr, lda, xgb, mlp | 0.7082 | 0.7386 | [0.7049, 0.7701] | [-0.0024, +0.0471] no gain shown |
| k5 | ARC of lr, lda, et, xgb, mlp | 0.7071 | 0.7320 | [0.7004, 0.7645] | [-0.0056, +0.0365] no gain shown |
| k6 | WSCP of lr, lda, rf, et, xgb, mlp | 0.7043 | 0.7341 | [0.7003, 0.7660] | [-0.0058, +0.0421] no gain shown |

## Every model

Training = out-of-fold macro F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.6991 | 0.6991 | 0.7164 | 0.7164 | yes | A | 0.2 |
| linear discriminant | linear | 0.6906 | 0.6906 | 0.7188 | 0.7188 | yes | B | 0.1 |
| naive Bayes | probabilistic | 0.2714 | 0.2714 | 0.2724 | 0.2724 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.6070 | 0.6070 | 0.6074 | 0.6074 | yes |  | 0.1 |
| SVM (RBF kernel) | kernel | 0.6773 | 0.6773 | 0.7062 | 0.7062 | yes |  | 2.1 |
| decision tree | single tree | 0.6412 | 0.6412 | 0.6433 | 0.6433 | yes |  | 0.1 |
| random forest | bagged trees | 0.6813 | 0.6813 | 0.7149 | 0.7149 | yes | C | 6.0 |
| extra trees | bagged trees | 0.6773 | 0.6773 | 0.7077 | 0.7077 | yes | D | 4.9 |
| XGBoost | boosted trees | 0.6976 | 0.6976 | 0.7282 | 0.7282 | yes | E | 4.7 |
| neural network (MLP) | neural network | 0.6862 | 0.6862 | 0.7318 | 0.7318 | yes | F | 3.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, lda, rf, et, xgb, mlp | lr (ASC): 0.7910 | WSCP of lr+rf: 0.7966 | [-0.0079, +0.0192] no gain shown |
| MCC | lr, lda, rf, et, xgb, mlp | lr (ASC): 0.6537 | ASC of lr+lda+rf+et+mlp: 0.6736 | [-0.0033, +0.0443] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | et, xgb | 0.2353 | ASC | -0.0026 |
| CE | rf, xgb | 0.2248 | WSCDS | +0.0031 |
| BD | lda, et | 0.1700 | ARC | -0.0127 |
| BC | lda, rf | 0.1589 | ASC | +0.0037 |
| DF | et, mlp | 0.1309 | ASC | +0.0144 |
| AD | lr, et | 0.1288 | WRCDS | +0.0080 |
| CF | rf, mlp | 0.1191 | WSCDS | +0.0051 |
| AC | lr, rf | 0.1176 | WRCDS | +0.0094 |
| EF | xgb, mlp | 0.1101 | WSCDS | +0.0092 |
| AE | lr, xgb | 0.1090 | WSCDS | +0.0106 |
| BE | lda, xgb | 0.0680 | ARC | +0.0000 |
| BF | lda, mlp | 0.0424 | WSCDS | -0.0038 |
| AB | lr, lda | 0.0418 | WRCDS | +0.0025 |
| CD | rf, et | 0.0140 | ASC | -0.0135 |
| AF | lr, mlp | 0.0106 | WRCDS | -0.0152 |

## Notes

- Category codes (marital status, application mode, course, previous qualification, nationality, parents' qualifications and occupations) are one-hot encoded for the levels seen in at least 1% of the training rows.
- The paper is behind Springer's paywall and no open copy of its results could be checked.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# BIO-07: Liver cirrhosis from the gut microbiome

Run 2026-12-16 15:56 (0.34 min). 232 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Pasolli E., Truong D.T., Malik F., Waldron L., Segata N. (2016). Machine learning meta-analysis of large metagenomic datasets: tools and biological insights. PLoS Computational Biology 12(7), e1004977 (open access)

## What was done, in order

1. **Split.** One random split (seed 0): 185 training items and 47 test items (530 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9474, test **0.9076**.
- CFA's choice (chosen on training): **ASC of BD** (nearest neighbours, XGBoost): training 0.9445, test **0.8986**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0489, +0.0218]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9076 (XGBoost), best combination 0.9185 (ARC of AD).
- Over all 11 splits: CFA's choice ahead in **4**, tied in 0, behind in 7; mean difference **-0.0054** (sd 0.0141); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.65, p = 0.528: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice ASC of knn+xgb, test 0.8986; difference [-0.0489, +0.0218]: no gain shown.

On the test part, 18 of 156 combinations score better than the best single model, and 66 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 26 | 3 of 26 |
| Diversity strength | 2 of 26 | 4 of 26 |
| Performance | 5 of 26 | 1 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9076 (xgb (ASC)) | mean 0.9261, range 0.8678 to 0.9783 |
| CFA's choice, test | 0.8986 (ASC of knn+xgb) | mean 0.9206, range 0.8261 to 0.9764 |
| CFA minus best single | -0.0091, 95% CI [-0.0489, +0.0218] | mean -0.0054, sd 0.0141, range -0.0417 to +0.0091 |
| Verdict | no gain shown | CFA ahead in 4, tied in 0, behind in 7 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.65, p = 0.528: no gain shown |

Between splits the best single model's test AUC moved over 0.1105 and the difference over 0.0507 (one split's 95% interval is 0.0657 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9076 | yes | ASC of knn+xgb | 0.8986 | -0.0091 [-0.0489, +0.0218] | no gain shown | 8 of 10 | 12% |
| 1 | xgb (ASC): 0.8877 | yes | WSCP of knn+xgb | 0.8967 | +0.0091 [-0.0254, +0.0421] | no gain shown | 8 of 10 | 26% |
| 2 | xgb (ASC): 0.8804 | yes | WSCP of knn+xgb | 0.8859 | +0.0054 [-0.0196, +0.0315] | no gain shown | 8 of 10 | 29% |
| 3 | xgb (ASC): 0.8678 | yes | WSCP of knn+xgb | 0.8261 | -0.0417 [-0.1259, +0.0220] | no gain shown | 1 of 10 | 0% |
| 4 | xgb (ASC): 0.9348 | yes | WRCDS of knn+xgb | 0.9330 | -0.0018 [-0.0147, +0.0073] | no gain shown | 8 of 10 | 3% |
| 5 | xgb (ASC): 0.9004 | yes | WSCDS of lr+xgb | 0.8913 | -0.0091 [-0.0367, +0.0182] | no gain shown | 8 of 10 | 6% |
| 6 | xgb (ASC): 0.9783 | yes | WSCP of knn+xgb | 0.9764 | -0.0018 [-0.0161, +0.0118] | no gain shown | 8 of 10 | 0% |
| 7 | xgb (ASC): 0.9529 | yes | WSCP of knn+xgb | 0.9565 | +0.0036 [-0.0056, +0.0250] | no gain shown | 8 of 10 | 1% |
| 8 | xgb (ASC): 0.9565 | yes | WSCP of lr+knn+xgb | 0.9475 | -0.0091 [-0.0403, +0.0217] | no gain shown | 8 of 10 | 0% |
| 9 | xgb (ASC): 0.9638 | yes | WSCP of lr+xgb | 0.9710 | +0.0072 [-0.0165, +0.0435] | no gain shown | 8 of 10 | 2% |
| 10 | xgb (ASC): 0.9565 | yes | WSCP of xgb+mlp | 0.9438 | -0.0127 [-0.0834, +0.0451] | no gain shown | 8 of 10 | 6% |

## Beside the paper's numbers

| | Value |
|---|---|
| Pasolli et al. 2016, best classifier (random forest or SVM) on species abundance, AUC (95% CI 0.909-0.981) | 0.945 |
| Reproduced here: our rf, 10-fold cross-validation (their set-up, all 232 samples): AUC, accuracy | AUC 0.9420 (sd 0.0510), accuracy 0.8663 (sd 0.0522) |
| Reproduced here: our svm, 10-fold cross-validation (their set-up, all 232 samples): AUC, accuracy | AUC 0.8453 (sd 0.1016), accuracy 0.7625 (sd 0.0806) |
| Ours: best single, chosen on training (test part) | 0.9076 |
| Ours: CFA's choice, chosen on training (test part) | 0.8986 |
| Ours over 11 splits: best single, mean | 0.9261 |
| Ours over 11 splits: CFA's choice, mean | 0.9206 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9474 | 0.9076 | [0.7971, 0.9837] | - |
| cfa | ASC of knn, xgb | 0.9445 | 0.8986 | [0.7808, 0.9782] | [-0.0489, +0.0218] no gain shown |
| type:ASC | ASC of knn, xgb | 0.9445 | 0.8986 | [0.7808, 0.9782] | [-0.0489, +0.0218] no gain shown |
| type:ARC | ARC of lr, xgb | 0.9375 | 0.9185 | [0.8134, 0.9910] | [-0.0403, +0.0660] no gain shown |
| type:WSCDS | WSCDS of lr, xgb | 0.9435 | 0.8986 | [0.7875, 0.9819] | [-0.0670, +0.0482] no gain shown |
| type:WRCDS | WRCDS of knn, xgb | 0.9419 | 0.9022 | [0.7862, 0.9817] | [-0.0470, +0.0275] no gain shown |
| type:WSCP | WSCP of knn, xgb | 0.9445 | 0.8986 | [0.7808, 0.9782] | [-0.0489, +0.0218] no gain shown |
| type:WRCP | WRCP of lr, xgb | 0.9344 | 0.9167 | [0.8103, 0.9896] | [-0.0440, +0.0659] no gain shown |
| k2 | ASC of knn, xgb | 0.9445 | 0.8986 | [0.7808, 0.9782] | [-0.0489, +0.0218] no gain shown |
| k3 | WSCP of lr, knn, xgb | 0.9433 | 0.9022 | [0.7944, 0.9789] | [-0.0689, +0.0544] no gain shown |
| k4 | WSCP of lr, knn, svm, xgb | 0.9410 | 0.9022 | [0.7963, 0.9764] | [-0.0725, +0.0556] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9310 | 0.9022 | [0.7985, 0.9780] | [-0.0752, +0.0586] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8592 | 0.8592 | 0.8533 | 0.8524 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.8405 | 0.8405 | 0.7989 | 0.7989 | yes | B | 0.2 |
| SVM (RBF kernel) | kernel | 0.7824 | 0.7824 | 0.8279 | 0.8225 | yes | C | 0.0 |
| XGBoost | boosted trees | 0.9474 | 0.9474 | 0.9076 | 0.9076 | yes | D | 1.2 |
| neural network (MLP) | neural network | 0.8480 | 0.8480 | 0.8379 | 0.8388 | yes | E | 1.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, knn, svm, xgb, mlp | xgb (ASC): 0.8511 | WSCP of svm+xgb: 0.8298 | [-0.1064, +0.0638] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | knn, xgb | 0.3452 | ASC | -0.0091 |
| BE | knn, mlp | 0.3317 | ASC | +0.0190 |
| AB | lr, knn | 0.3138 | ASC | -0.0091 |
| BC | knn, svm | 0.2944 | WSCDS | +0.0054 |
| CD | svm, xgb | 0.2176 | WSCP | +0.0109 |
| AC | lr, svm | 0.2008 | ASC | +0.0109 |
| CE | svm, mlp | 0.1502 | WSCP | +0.0281 |
| DE | xgb, mlp | 0.0811 | WSCP | +0.0018 |
| AE | lr, mlp | 0.0723 | ASC | +0.0036 |
| AD | lr, xgb | 0.0598 | WSCP | -0.0091 |

## Notes

- 530 species vary across these samples, from 1,291 in the curated table; there are 232 samples, so the table is about 2 times wider than it is tall. Nothing is selected beforehand.
- The paper's number comes from stratified cross-validation with support vector machines and random forests, its best classifier of the two; our reproduction repeats that set-up with our own versions of those two models, and the project's own number comes from one 80/20 split with ten more splits.
- Cirrhosis is the most predictable of the six diseases in the meta-analysis (AUC 0.945, against 0.873 for colorectal cancer and 0.890 for inflammatory bowel disease), so the headroom above the best single model here is small.
- The samples were collected in two stages of the original study; the paper shows that a model trained on one stage carries over to the other. The stage is not used here, so a random split can put the same stage on both sides, which is the paper's own cross-validation setting.
- 232 samples with the rarest class at 114: small by the rule, so ten extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

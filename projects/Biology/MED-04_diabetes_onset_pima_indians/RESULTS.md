# MED-04: Diabetes onset (Pima Indians)

Run 2026-12-13 05:11 (2.27 min). 768 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Xu et al. (2026), Diversity-aware ensemble of quantum-classical models via combinatorial fusion, arXiv:2610.13808 (Tables II, IV)

## What was done, in order

1. **Split.** One random split (seed 0): 614 training items and 154 test items (8 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.6515; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 21 of 45; 10 candidates; kept (the best performers of the candidates): A = logistic regression, B = linear discriminant, C = random forest, D = extra trees, E = XGBoost, F = neural network (MLP). The best single model (logistic regression) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.
7. **Xu et al.'s protocol** replicated on 20 random 70/15/15 splits (below).

## Answer (main split)

- Best single model (chosen on training): **logistic regression** (score form): training 0.7736, test **0.7662**.
- CFA's choice (chosen on training): **WRCDS of BCDEF** (linear discriminant, random forest, extra trees, XGBoost, neural network (MLP)): training 0.7818, test **0.7987**.
- No skill on the test part (the training class shares): 0.6494.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0065, +0.0779]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8182 (random forest), best combination 0.8117 (WRCDS of CD).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 1, behind in 3; mean difference **+0.0094** (sd 0.0163); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.99, p = 0.344: **no gain shown**.

On the test part, 294 of 342 combinations score better than the best single model, and 11 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 47 of 57 | 49 of 57 |
| Diversity strength | 50 of 57 | 48 of 57 |
| Performance | 49 of 57 | 51 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7662 (lr (ASC)) | mean 0.7468, range 0.6883 to 0.7792 |
| CFA's choice, test | 0.7987 (WRCDS of lda+rf+et+xgb+mlp) | mean 0.7562, range 0.7013 to 0.8052 |
| CFA minus best single | +0.0325, 95% CI [-0.0065, +0.0779] | mean +0.0094, sd 0.0163, range -0.0130 to +0.0390 |
| Verdict | no gain shown | CFA ahead in 7, tied in 1, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.99, p = 0.344: no gain shown |

Between splits the best single model's test accuracy moved over 0.0909 and the difference over 0.0519 (one split's 95% interval is 0.0768 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lr (ASC): 0.7662 | yes | WRCDS of lda+rf+et+xgb+mlp | 0.7987 | +0.0325 [-0.0065, +0.0779] | no gain shown | 21 of 45 | 86% |
| 1 | rf (ASC): 0.7403 | yes | WRCP of knn+rf+mlp | 0.7468 | +0.0065 [-0.0325, +0.0455] | no gain shown | 18 of 45 | 78% |
| 2 | mlp (ASC): 0.7403 | yes | WSCDS of svm+mlp | 0.7532 | +0.0130 [-0.0260, +0.0519] | no gain shown | 20 of 45 | 24% |
| 3 | svm (ASC): 0.7338 | yes | ARC of lr+lda+knn+mlp | 0.7403 | +0.0065 [-0.0519, +0.0649] | no gain shown | 22 of 45 | 80% |
| 4 | lr (ASC): 0.7273 | yes | WSCP of lr+knn+svm | 0.7468 | +0.0195 [-0.0260, +0.0649] | no gain shown | 5 of 45 | 64% |
| 5 | lr (ASC): 0.7597 | yes | ASC of rf+et | 0.7532 | -0.0065 [-0.0649, +0.0519] | no gain shown | 19 of 45 | 42% |
| 6 | mlp (ASC): 0.7662 | yes | WSCDS of knn+svm+mlp | 0.7597 | -0.0065 [-0.0261, +0.0130] | no gain shown | 18 of 45 | 44% |
| 7 | mlp (ASC): 0.7468 | yes | WRCDS of lr+knn+rf+et+mlp | 0.7468 | +0.0000 [-0.0325, +0.0390] | no gain shown | 22 of 45 | 84% |
| 8 | rf (ASC): 0.6883 | yes | WRCDS of knn+rf+et | 0.7013 | +0.0130 [+0.0000, +0.0325] | no gain shown | 22 of 45 | 85% |
| 9 | lr (ASC): 0.7792 | yes | WRCDS of lr+lda+svm+mlp | 0.7662 | -0.0130 [-0.0455, +0.0195] | no gain shown | 19 of 45 | 34% |
| 10 | knn (ASC): 0.7662 | yes | WSCDS of knn+mlp | 0.8052 | +0.0390 [+0.0063, +0.0779] | beat the best single model | 21 of 45 | 97% |

## Beside the paper's numbers

| | Value |
|---|---|
| Xu et al. 2026: best single model (AdaBoost, SVM RBF or StrongEnt), found on their 15% test part | 0.7845 |
| Xu et al. 2026: best combination (AdaBoost + StrongEnt + BasicEnt; ASC or WSCP), found on the test part | 0.8448 |
| Azzahra et al. 2025: SMOTE + XGBoost (cited by Xu et al.) | 0.746 |
| Sheoran et al. 2025: SMOTE + quantum SVM (cited by Xu et al.) | 0.755 |
| Rahutomo et al. 2025: logistic regression (cited by Xu et al.) | 0.7773 |
| Ours: best single, chosen on training (test part) | 0.7662 |
| Ours: CFA's choice, chosen on training (test part) | 0.7987 |
| Ours over 11 splits: best single, mean | 0.7468 |
| Ours over 11 splits: CFA's choice, mean | 0.7562 |

## Xu et al.'s protocol with our classical models (20 random 70/15/15 splits)

Each model fitted once on 70%; scales, ranks, cognitive diversity, performance and the five selected models from the 15% validation part; the 156 combinations scored on the 15% test part (116 items).

| | mean accuracy (sd) |
|---|---|
| Best of the five selected models, found on the test part | 0.7772 (0.0308) |
| Best of the combinations, found on the test part | 0.8009 (0.0265) |
| Best single model chosen on the validation part | 0.7586 (0.0303) |
| CFA's combination chosen on the validation part | 0.7647 (0.0313) |

Found on the test part, the best combination beat the best selected model in 20 of 20 splits (mean gain +0.0237). Chosen honestly on the validation part, CFA's combination beat the best single model in 11 of 20 splits (mean gain +0.0060, sd 0.0184). The best combination found on the test part ranged from 0.7586 to 0.8362 across splits. The first comparison favours the combinations: 156 tries against 5.

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lr | 0.7736 | 0.7662 | [0.7013, 0.8312] | - |
| cfa | WRCDS of lda, rf, et, xgb, mlp | 0.7818 | 0.7987 | [0.7338, 0.8571] | [-0.0065, +0.0779] no gain shown |
| type:ASC | ASC of lr, lda, rf, et, xgb, mlp | 0.7785 | 0.7857 | [0.7208, 0.8506] | [-0.0195, +0.0584] no gain shown |
| type:ARC | ARC of lr, lda, rf, et, xgb, mlp | 0.7785 | 0.7857 | [0.7208, 0.8506] | [-0.0195, +0.0584] no gain shown |
| type:WSCDS | WSCDS of lda, mlp | 0.7769 | 0.7727 | [0.7076, 0.8377] | [-0.0195, +0.0325] no gain shown |
| type:WRCDS | WRCDS of lda, rf, et, xgb, mlp | 0.7818 | 0.7987 | [0.7338, 0.8571] | [-0.0065, +0.0779] no gain shown |
| type:WSCP | WSCP of lda, mlp | 0.7769 | 0.7727 | [0.7076, 0.8377] | [-0.0195, +0.0325] no gain shown |
| type:WRCP | WRCP of lr, lda, rf, et, xgb, mlp | 0.7785 | 0.7857 | [0.7208, 0.8506] | [-0.0195, +0.0584] no gain shown |
| k2 | ARC of lr, mlp | 0.7769 | 0.7857 | [0.7208, 0.8506] | [-0.0130, +0.0519] no gain shown |
| k3 | ASC of lr, lda, mlp | 0.7769 | 0.7727 | [0.7076, 0.8377] | [-0.0195, +0.0325] no gain shown |
| k4 | ARC of lr, rf, et, mlp | 0.7769 | 0.7922 | [0.7273, 0.8506] | [-0.0130, +0.0714] no gain shown |
| k5 | WRCDS of lda, rf, et, xgb, mlp | 0.7818 | 0.7987 | [0.7338, 0.8571] | [-0.0065, +0.0779] no gain shown |
| k6 | ASC of lr, lda, rf, et, xgb, mlp | 0.7785 | 0.7857 | [0.7208, 0.8506] | [-0.0195, +0.0584] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7736 | 0.7736 | 0.7662 | 0.7597 | yes | A | 0.0 |
| linear discriminant | linear | 0.7704 | 0.7704 | 0.7727 | 0.7727 | yes | B | 0.1 |
| naive Bayes | probabilistic | 0.7492 | 0.7492 | 0.7403 | 0.7403 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.7541 | 0.7541 | 0.7532 | 0.7532 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.7524 | 0.7524 | 0.7727 | 0.7727 | yes |  | 0.0 |
| decision tree | single tree | 0.7427 | 0.7427 | 0.7143 | 0.7143 | yes |  | 0.0 |
| random forest | bagged trees | 0.7671 | 0.7671 | 0.8182 | 0.8182 | yes | C | 4.9 |
| extra trees | bagged trees | 0.7557 | 0.7557 | 0.7727 | 0.7727 | yes | D | 3.8 |
| XGBoost | boosted trees | 0.7655 | 0.7655 | 0.7922 | 0.7922 | yes | E | 0.8 |
| neural network (MLP) | neural network | 0.7704 | 0.7704 | 0.7987 | 0.7987 | yes | F | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, lda, svm, rf, et, mlp | mlp (ASC): 0.8706 | WSCP of lr+rf+mlp: 0.8763 | [-0.0131, +0.0272] no gain shown |
| MCC | lr, lda, svm, rf, xgb, mlp | mlp (ASC): 0.5798 | ARC of svm+mlp: 0.5967 | [+0.0000, +0.0629] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | et, xgb | 0.1373 | ASC | -0.0065 |
| CE | rf, xgb | 0.1231 | ARC | -0.0455 |
| AE | lr, xgb | 0.1049 | ASC | -0.0195 |
| EF | xgb, mlp | 0.0953 | ASC | +0.0000 |
| BE | lda, xgb | 0.0869 | ASC | -0.0065 |
| BD | lda, et | 0.0702 | ARC | -0.0130 |
| AD | lr, et | 0.0577 | WSCDS | -0.0130 |
| BC | lda, rf | 0.0547 | ARC | -0.0519 |
| DF | et, mlp | 0.0526 | ASC | -0.0065 |
| AC | lr, rf | 0.0432 | ASC | -0.0519 |
| CF | rf, mlp | 0.0349 | ASC | -0.0130 |
| BF | lda, mlp | 0.0269 | ASC | -0.0260 |
| AF | lr, mlp | 0.0256 | ARC | -0.0130 |
| AB | lr, lda | 0.0195 | ASC | -0.0130 |
| CD | rf, et | 0.0193 | ASC | -0.0130 |

## Notes

- Zeros in glucose (5 women), blood pressure (35), skin fold (227), insulin (374) and BMI (11) are physically impossible and mark values not measured; they are set to missing and filled with the training median inside each fold. Xu et al. say they fill missing values with the mean; they do not say whether they treat these zeros as missing.
- Accuracy needs a cut on the fused score: it is the cut that maximises accuracy on the training part (out of fold); in the replica of Xu et al.'s protocol, on their validation part.
- Xu et al. choose five models on a 15% validation part and report the best single model and the best combination as found on their 15% test part (116 women); our main protocol makes every choice on the training part.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

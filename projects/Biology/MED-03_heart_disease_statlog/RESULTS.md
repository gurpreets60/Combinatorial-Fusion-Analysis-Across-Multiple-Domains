# MED-03: Heart disease (Statlog)

Run 2026-12-13 05:09 (2.23 min). 270 rows. Measure: AUC (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Xu et al. (2026), Diversity-aware ensemble of quantum-classical models via combinatorial fusion, arXiv:2610.13808 (Tables II, IV)

## What was done, in order

1. **Split.** One random split (seed 0): 216 training items and 54 test items (13 inputs).
2. **Score.** 10 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 12 of 45; 10 candidates; kept (the best performers of the candidates): A = logistic regression, B = linear discriminant, C = SVM (RBF kernel), D = random forest, E = extra trees, F = neural network (MLP). The best single model (linear discriminant) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.
7. **Xu et al.'s protocol** replicated on 20 random 70/15/15 splits (below).

## Answer (main split)

- Best single model (chosen on training): **linear discriminant** (score form): training 0.9217, test **0.8736**.
- CFA's choice (chosen on training): **ASC of ABE** (logistic regression, linear discriminant, extra trees): training 0.9265, test **0.8722**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0359, +0.0257]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8806 (nearest neighbours), best combination 0.8778 (ASC of BD).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 3, behind in 6; mean difference **-0.0030** (sd 0.0069); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.76, p = 0.466: **no gain shown**.

On the test part, 12 of 342 combinations score better than the best single model, and 12 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 57 | 2 of 57 |
| Diversity strength | 3 of 57 | 1 of 57 |
| Performance | 2 of 57 | 2 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8736 (lda (ASC)) | mean 0.9149, range 0.8736 to 0.9542 |
| CFA's choice, test | 0.8722 (ASC of lr+lda+et) | mean 0.9119, range 0.8722 to 0.9542 |
| CFA minus best single | -0.0014, 95% CI [-0.0359, +0.0257] | mean -0.0030, sd 0.0069, range -0.0167 to +0.0097 |
| Verdict | no gain shown | CFA ahead in 2, tied in 3, behind in 6 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.76, p = 0.466: no gain shown |

Between splits the best single model's test AUC moved over 0.0806 and the difference over 0.0264 (one split's 95% interval is 0.0468 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | lda (ASC): 0.8736 | yes | ASC of lr+lda+et | 0.8722 | -0.0014 [-0.0359, +0.0257] | no gain shown | 12 of 45 | 4% |
| 1 | lda (ASC): 0.9542 | yes | ASC of lr+lda | 0.9542 | +0.0000 [-0.0110, +0.0093] | no gain shown | 9 of 45 | 75% |
| 2 | lr (ASC): 0.8944 | yes | WSCDS of lr+knn | 0.8917 | -0.0028 [-0.0317, +0.0248] | no gain shown | 10 of 45 | 71% |
| 3 | lda (ASC): 0.9542 | yes | ASC of lda+knn+et | 0.9458 | -0.0083 [-0.0302, +0.0099] | no gain shown | 8 of 45 | 6% |
| 4 | lda (ASC): 0.9319 | yes | WSCDS of lda+rf+xgb | 0.9250 | -0.0069 [-0.0390, +0.0309] | no gain shown | 8 of 45 | 70% |
| 5 | lda (ASC): 0.8903 | yes | ARC of lr+nb+knn+rf | 0.8903 | +0.0000 [-0.0274, +0.0275] | no gain shown | 9 of 45 | 43% |
| 6 | lr (ASC): 0.8986 | yes | WSCP of lr+lda+et | 0.9000 | +0.0014 [-0.0265, +0.0330] | no gain shown | 10 of 45 | 86% |
| 7 | lda (ASC): 0.9111 | yes | WSCP of lda+nb | 0.9111 | +0.0000 [-0.0138, +0.0114] | no gain shown | 9 of 45 | 54% |
| 8 | lda (ASC): 0.8806 | yes | ASC of lr+lda+nb | 0.8903 | +0.0097 [-0.0060, +0.0359] | no gain shown | 8 of 45 | 98% |
| 9 | lda (ASC): 0.9333 | yes | WRCP of lda+nb+knn | 0.9167 | -0.0167 [-0.0398, +0.0000] | no gain shown | 9 of 45 | 61% |
| 10 | lda (ASC): 0.9417 | yes | ASC of lda+nb+xgb | 0.9333 | -0.0083 [-0.0337, +0.0110] | no gain shown | 10 of 45 | 1% |

## Beside the paper's numbers

| | Value |
|---|---|
| Xu et al. 2026: best single model (TTN, a quantum circuit), found on their 15% test part | 0.9106 |
| Xu et al. 2026: best combination (AdaBoost + TTN + H RY cyc + QAOA; ASC or WSCP), found on the test part | 0.9444 |
| Qi et al. 2021: cost-sensitive ensemble (cited by Xu et al.) | 0.8799 |
| Mukherjee et al. 2017: SVM (cited by Xu et al.) | 0.8985 |
| Heidari et al. 2022: hybrid quantum network and random forest (cited by Xu et al.) | 0.9164 |
| Ours: best single, chosen on training (test part) | 0.8736 |
| Ours: CFA's choice, chosen on training (test part) | 0.8722 |
| Ours over 11 splits: best single, mean | 0.9149 |
| Ours over 11 splits: CFA's choice, mean | 0.9119 |

## Xu et al.'s protocol with our classical models (20 random 70/15/15 splits)

Each model fitted once on 70%; scales, ranks, cognitive diversity, performance and the five selected models from the 15% validation part; the 156 combinations scored on the 15% test part (41 items).

| | mean AUC (sd) |
|---|---|
| Best of the five selected models, found on the test part | 0.9213 (0.0391) |
| Best of the combinations, found on the test part | 0.9258 (0.0394) |
| Best single model chosen on the validation part | 0.9012 (0.0526) |
| CFA's combination chosen on the validation part | 0.8993 (0.0557) |

Found on the test part, the best combination beat the best selected model in 16 of 20 splits (mean gain +0.0045). Chosen honestly on the validation part, CFA's combination beat the best single model in 10 of 20 splits (mean gain -0.0019, sd 0.0284). The best combination found on the test part ranged from 0.8213 to 1.0000 across splits. The first comparison favours the combinations: 156 tries against 5.

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of lda | 0.9217 | 0.8736 | [0.7549, 0.9594] | - |
| cfa | ASC of lr, lda, et | 0.9265 | 0.8722 | [0.7615, 0.9574] | [-0.0359, +0.0257] no gain shown |
| type:ASC | ASC of lr, lda, et | 0.9265 | 0.8722 | [0.7615, 0.9574] | [-0.0359, +0.0257] no gain shown |
| type:ARC | ARC of lr, lda, et | 0.9253 | 0.8653 | [0.7531, 0.9500] | [-0.0440, +0.0213] no gain shown |
| type:WSCDS | WSCDS of lr, lda, rf, et | 0.9257 | 0.8722 | [0.7627, 0.9556] | [-0.0369, +0.0275] no gain shown |
| type:WRCDS | WRCDS of lr, lda, et | 0.9244 | 0.8653 | [0.7544, 0.9505] | [-0.0445, +0.0221] no gain shown |
| type:WSCP | WSCP of lr, lda, et | 0.9264 | 0.8722 | [0.7615, 0.9574] | [-0.0359, +0.0257] no gain shown |
| type:WRCP | WRCP of lr, lda, et | 0.9253 | 0.8653 | [0.7531, 0.9500] | [-0.0440, +0.0213] no gain shown |
| k2 | WSCDS of lr, et | 0.9248 | 0.8653 | [0.7552, 0.9514] | [-0.0445, +0.0235] no gain shown |
| k3 | ASC of lr, lda, et | 0.9265 | 0.8722 | [0.7615, 0.9574] | [-0.0359, +0.0257] no gain shown |
| k4 | WSCDS of lr, lda, rf, et | 0.9257 | 0.8722 | [0.7627, 0.9556] | [-0.0369, +0.0275] no gain shown |
| k5 | WSCDS of lr, lda, rf, et, mlp | 0.9238 | 0.8681 | [0.7545, 0.9537] | [-0.0410, +0.0221] no gain shown |
| k6 | ASC of lr, lda, svm, rf, et, mlp | 0.9231 | 0.8653 | [0.7500, 0.9523] | [-0.0493, +0.0266] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9196 | 0.9196 | 0.8750 | 0.8715 | yes | A | 0.0 |
| linear discriminant | linear | 0.9217 | 0.9217 | 0.8736 | 0.8743 | yes | B | 0.0 |
| naive Bayes | probabilistic | 0.8918 | 0.8918 | 0.8056 | 0.8056 | yes |  | 0.0 |
| nearest neighbours | neighbours | 0.8946 | 0.8946 | 0.8792 | 0.8806 | yes |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.9059 | 0.9059 | 0.8681 | 0.8681 | yes | C | 0.0 |
| decision tree | single tree | 0.8568 | 0.8568 | 0.7646 | 0.7688 | yes |  | 0.0 |
| random forest | bagged trees | 0.9125 | 0.9125 | 0.8653 | 0.8653 | yes | D | 4.1 |
| extra trees | bagged trees | 0.9054 | 0.9054 | 0.8556 | 0.8556 | yes | E | 3.6 |
| XGBoost | boosted trees | 0.8924 | 0.8924 | 0.8597 | 0.8611 | yes |  | 0.4 |
| neural network (MLP) | neural network | 0.9037 | 0.9037 | 0.8444 | 0.8514 | yes | F | 3.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| accuracy | lr, lda, nb, svm, et, mlp | lda (ASC): 0.7963 | WSCDS of lr+lda+mlp: 0.7593 | [-0.1111, +0.0185] no gain shown |
| MCC | lr, lda, nb, svm, et, mlp | lda (ASC): 0.5896 | WSCDS of lr+lda+mlp: 0.5217 | [-0.2134, +0.0418] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | lda, svm | 0.2308 | WRCDS | -0.0069 |
| AC | lr, svm | 0.1686 | WRCDS | -0.0062 |
| BD | lda, rf | 0.1513 | WSCDS | +0.0000 |
| CE | svm, et | 0.1357 | ARC | -0.0014 |
| BE | lda, et | 0.1274 | WSCDS | -0.0042 |
| CF | svm, mlp | 0.1250 | WSCDS | -0.0028 |
| BF | lda, mlp | 0.1244 | ARC | -0.0021 |
| CD | svm, rf | 0.1060 | ASC | -0.0014 |
| AB | lr, lda | 0.0794 | ARC | -0.0056 |
| AD | lr, rf | 0.0790 | ARC | -0.0028 |
| AE | lr, et | 0.0588 | WSCDS | -0.0097 |
| AF | lr, mlp | 0.0543 | WRCDS | -0.0083 |
| DE | rf, et | 0.0344 | WSCDS | -0.0069 |
| DF | rf, mlp | 0.0306 | WSCDS | +0.0000 |
| EF | et, mlp | 0.0236 | WSCDS | -0.0014 |

## Notes

- Xu et al. choose five models on a 15% validation part and report the best single model and the best combination as found on their 15% test part (about 41 patients); our main protocol makes every choice on the training part's out-of-fold scores and tests once. The section on their protocol repeats it with our ten classical models.
- Nominal inputs (chest pain type, resting ECG, thal) are one-hot encoded; Xu et al. ordinal-encode categories.
- Their pool has 29 models, 20 of them quantum circuits; ours has ten classical models.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

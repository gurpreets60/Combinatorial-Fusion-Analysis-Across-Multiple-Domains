# BIO-08: Frog species from call recordings

Run 2026-12-13 06:14 (12.68 min). 7,195 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Colonna J.G., Gama J., Nakamura E.F. (2016). Recognizing family, genus, and species of anuran using a hierarchical classification approach. Discovery Science (DS 2016), Lecture Notes in Computer Science 9956, 198-212

## What was done, in order

1. **Split.** One random split (seed 0): 5,737 training items and 1,458 test items (22 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.4872; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.8339, test **0.9321**.
- CFA's choice (chosen on training): **WRCDS of ABCE** (logistic regression, nearest neighbours, SVM (RBF kernel), neural network (MLP)): training 0.8457, test **0.8903**.
- No skill on the test part (the training class shares): 0.4684.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0535, -0.0302]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9321 (neural network (MLP)), best combination 0.9314 (WRCDS of CE).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **+0.0055** (sd 0.0328); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.29, p = 0.780: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of lr+knn+svm+mlp, test 0.8903; difference [-0.0535, -0.0302]: worse than the best single model.

On the test part, 0 of 156 combinations score better than the best single model, and 1 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9321 (mlp (ASC)) | mean 0.8873, range 0.8654 to 0.9362 |
| CFA's choice, test | 0.8903 (WRCDS of lr+knn+svm+mlp) | mean 0.8928, range 0.8778 to 0.9142 |
| CFA minus best single | -0.0418, 95% CI [-0.0535, -0.0302] | mean +0.0055, sd 0.0328, range -0.0418 to +0.0487 |
| Verdict | worse than the best single model | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 7, no gain shown: 0, worse: 4 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.29, p = 0.780: no gain shown |

Between splits the best single model's test accuracy moved over 0.0708 and the difference over 0.0906 (one split's 95% interval is 0.0229 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | mlp (ASC): 0.9321 | yes | WRCDS of lr+knn+svm+mlp | 0.8903 | -0.0418 [-0.0535, -0.0302] | worse than the best single model | 5 of 10 | 0% |
| 1 | knn (ASC): 0.8663 | yes | WRCDS of lr+knn+svm+mlp | 0.8937 | +0.0274 [+0.0158, +0.0398] | beat the best single model | 5 of 10 | 74% |
| 2 | svm (ASC): 0.9074 | yes | ASC of knn+mlp | 0.8903 | -0.0171 [-0.0309, -0.0034] | worse than the best single model | 5 of 10 | 32% |
| 3 | knn (ASC): 0.8655 | yes | ASC of lr+knn+mlp | 0.9142 | +0.0487 [+0.0336, +0.0645] | beat the best single model | 5 of 10 | 74% |
| 4 | knn (ASC): 0.8655 | yes | WRCDS of lr+knn+svm+mlp | 0.9073 | +0.0419 [+0.0302, +0.0542] | beat the best single model | 5 of 10 | 72% |
| 5 | knn (ASC): 0.8655 | yes | ARC of lr+knn+mlp | 0.8943 | +0.0288 [+0.0165, +0.0419] | beat the best single model | 5 of 10 | 74% |
| 6 | knn (ASC): 0.8654 | yes | ARC of knn+mlp | 0.8784 | +0.0130 [+0.0048, +0.0219] | beat the best single model | 5 of 10 | 85% |
| 7 | knn (ASC): 0.8654 | yes | ARC of knn+mlp | 0.8852 | +0.0198 [+0.0116, +0.0280] | beat the best single model | 5 of 10 | 85% |
| 8 | mlp (ASC): 0.9252 | yes | WRCDS of lr+knn+mlp | 0.8936 | -0.0316 [-0.0426, -0.0206] | worse than the best single model | 5 of 10 | 0% |
| 9 | knn (ASC): 0.8655 | yes | ASC of knn+mlp | 0.8778 | +0.0124 [+0.0041, +0.0213] | beat the best single model | 5 of 10 | 74% |
| 10 | mlp (ASC): 0.9362 | yes | ARC of lr+knn+mlp | 0.8957 | -0.0405 [-0.0528, -0.0288] | worse than the best single model | 5 of 10 | 1% |

## Beside the paper's numbers

| | Value |
|---|---|
| Colonna et al. 2016: hierarchical classification of the same syllables; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.9321 |
| Ours: CFA's choice, chosen on training (test part) | 0.8903 |
| Ours over 11 splits: best single, mean | 0.8873 |
| Ours over 11 splits: CFA's choice, mean | 0.8928 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.8339 | 0.9321 | [0.9191, 0.9458] | - |
| cfa | WRCDS of lr, knn, svm, mlp | 0.8457 | 0.8903 | [0.8738, 0.9061] | [-0.0535, -0.0302] worse than the best single model |
| type:ASC | ASC of lr, knn, mlp | 0.8442 | 0.9225 | [0.9081, 0.9362] | [-0.0178, -0.0014] worse than the best single model |
| type:ARC | ARC of lr, knn, svm, mlp | 0.8440 | 0.9115 | [0.8964, 0.9259] | [-0.0302, -0.0103] worse than the best single model |
| type:WSCDS | WSCDS of lr, knn, mlp | 0.8440 | 0.9252 | [0.9115, 0.9390] | [-0.0144, +0.0014] no gain shown |
| type:WRCDS | WRCDS of lr, knn, svm, mlp | 0.8457 | 0.8903 | [0.8738, 0.9061] | [-0.0535, -0.0302] worse than the best single model |
| type:WSCP | WSCP of lr, knn, mlp | 0.8443 | 0.9225 | [0.9081, 0.9362] | [-0.0178, -0.0014] worse than the best single model |
| type:WRCP | WRCP of lr, knn, svm, mlp | 0.8433 | 0.9095 | [0.8944, 0.9239] | [-0.0322, -0.0130] worse than the best single model |
| k2 | ASC of knn, mlp | 0.8433 | 0.8827 | [0.8642, 0.8985] | [-0.0638, -0.0364] worse than the best single model |
| k3 | WSCP of lr, knn, mlp | 0.8443 | 0.9225 | [0.9081, 0.9362] | [-0.0178, -0.0014] worse than the best single model |
| k4 | WRCDS of lr, knn, svm, mlp | 0.8457 | 0.8903 | [0.8738, 0.9061] | [-0.0535, -0.0302] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.8409 | 0.9033 | [0.8882, 0.9184] | [-0.0405, -0.0192] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8194 | 0.8194 | 0.8800 | 0.8800 | yes | A | 5.5 |
| nearest neighbours | neighbours | 0.8334 | 0.8334 | 0.8663 | 0.8663 | yes | B | 0.4 |
| SVM (RBF kernel) | kernel | 0.8320 | 0.8320 | 0.9074 | 0.9074 | yes | C | 0.9 |
| XGBoost | boosted trees | 0.8123 | 0.8123 | 0.8169 | 0.8169 | yes | D | 11.4 |
| neural network (MLP) | neural network | 0.8339 | 0.8339 | 0.9321 | 0.9321 | yes | E | 8.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | mlp (ASC): 0.6360 | WSCDS of lr+knn: 0.5743 | [-0.0875, -0.0393] worse than the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CE | svm, mlp | 0.3760 | ASC | -0.0096 |
| BC | knn, svm | 0.3675 | WSCDS | -0.0062 |
| CD | svm, xgb | 0.3651 | WSCDS | -0.0096 |
| AC | lr, svm | 0.3618 | WSCDS | -0.0055 |
| BE | knn, mlp | 0.0990 | ASC | -0.0494 |
| DE | xgb, mlp | 0.0964 | WSCDS | -0.0219 |
| AB | lr, knn | 0.0702 | WSCDS | -0.0171 |
| AD | lr, xgb | 0.0661 | ASC | -0.0158 |
| AE | lr, mlp | 0.0348 | ARC | -0.0240 |
| BD | knn, xgb | 0.0122 | ASC | -0.0192 |

## Notes

- Syllables of one recording are near copies of each other, so splits and folds keep a recording whole (60 recordings; some species have only 3 to 5). A random split of syllables would test on recordings the models already heard. Papers that split syllables at random report accuracies near 99%; they are not comparable.
- Species with few recordings can be missing from a training fold; the models then give that species 0.
- 68 syllables in the rarest species: small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

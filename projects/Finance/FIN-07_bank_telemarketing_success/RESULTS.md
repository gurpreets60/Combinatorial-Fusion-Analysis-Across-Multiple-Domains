# FIN-07: Bank telemarketing success

Run 2026-12-13 05:30 (0.11 min). 41,188 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Moro S., Cortez P., Rita P. (2014). A data-driven approach to predict the success of bank telemarketing. Decision Support Systems 62, 22-31 (post-print: repositorio.iscte-iul.pt/bitstream/10071/9499/5/dss_v3.pdf)

## What was done, in order

1. **Split.** One random split (seed 0): 32,950 training items and 8,238 test items (19 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.7909, test **0.7956**.
- CFA's choice (chosen on training): **WSCDS of CDE** (SVM (RBF kernel), XGBoost, neural network (MLP)): training 0.7978, test **0.8007**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0001, +0.0105]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7956 (neural network (MLP)), best combination 0.8007 (ASC of CDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of svm+xgb+mlp, test 0.8007; difference [+0.0001, +0.0105]: beat the best single model.

On the test part, 53 of 156 combinations score better than the best single model, and 61 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 26 | 9 of 26 |
| Diversity strength | 7 of 26 | 14 of 26 |
| Performance | 7 of 26 | 9 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Moro et al. 2014, neural network (best of four), AUC, on the 1,293 most recent contacts (July 2012 to June 2013) | 0.8 |
| ... ALIFT (area of the cumulative LIFT curve) | 0.7 |
| Reproduced here: our mlp, rolling windows (their set-up: the previous 20,000 contacts, refitted every 500 here, every 10 in the paper), last 20% of the file (yes share 0.308): AUC, ALIFT | 0.7588, 0.6790 |
| Reproduced here: our lr, rolling windows (their set-up: the previous 20,000 contacts, refitted every 500 here, every 10 in the paper), last 20% of the file (yes share 0.308): AUC, ALIFT | 0.7361, 0.6633 |
| Reproduced here: our mlp, fitted once on the first 80% of the file, last 20%: AUC, ALIFT | 0.5727, 0.5503 |
| Reproduced here: our lr, fitted once on the first 80% of the file, last 20%: AUC, ALIFT | 0.7547, 0.6762 |
| Ours: best single, chosen on training (test part) | 0.7956 |
| Ours: CFA's choice, chosen on training (test part) | 0.8007 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.7909 | 0.7956 | [0.7786, 0.8129] | - |
| cfa | WSCDS of svm, xgb, mlp | 0.7978 | 0.8007 | [0.7840, 0.8174] | [+0.0001, +0.0105] beat the best single model |
| type:ASC | ASC of svm, xgb, mlp | 0.7977 | 0.8007 | [0.7840, 0.8175] | [+0.0003, +0.0102] beat the best single model |
| type:ARC | ARC of lr, xgb | 0.7962 | 0.7998 | [0.7835, 0.8159] | [-0.0014, +0.0100] no gain shown |
| type:WSCDS | WSCDS of svm, xgb, mlp | 0.7978 | 0.8007 | [0.7840, 0.8174] | [+0.0001, +0.0105] beat the best single model |
| type:WRCDS | WRCDS of lr, xgb | 0.7962 | 0.7998 | [0.7836, 0.8158] | [-0.0013, +0.0096] no gain shown |
| type:WSCP | WSCP of svm, xgb, mlp | 0.7977 | 0.8007 | [0.7840, 0.8175] | [+0.0003, +0.0102] beat the best single model |
| type:WRCP | WRCP of lr, xgb | 0.7962 | 0.7998 | [0.7835, 0.8159] | [-0.0014, +0.0100] no gain shown |
| k2 | WSCP of svm, xgb | 0.7976 | 0.7996 | [0.7827, 0.8165] | [-0.0025, +0.0106] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.7978 | 0.8007 | [0.7840, 0.8174] | [+0.0001, +0.0105] beat the best single model |
| k4 | WSCDS of lr, svm, xgb, mlp | 0.7975 | 0.8005 | [0.7840, 0.8169] | [+0.0004, +0.0096] beat the best single model |
| k5 | WRCDS of lr, knn, svm, xgb, mlp | 0.7955 | 0.7978 | [0.7813, 0.8141] | [-0.0010, +0.0058] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7894 | 0.7894 | 0.7931 | 0.7931 | yes | A | 7.0 |
| nearest neighbours | neighbours | 0.7575 | 0.7575 | 0.7426 | 0.7426 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.7909 | 0.7909 | 0.7938 | 0.7938 | yes | C | 40.5 |
| XGBoost | boosted trees | 0.7890 | 0.7890 | 0.7926 | 0.7926 | yes | D | 5.2 |
| neural network (MLP) | neural network | 0.7909 | 0.7909 | 0.7956 | 0.7956 | yes | E | 6.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | lr, knn, svm, xgb, mlp | mlp (ASC): 0.4483 | WSCDS of lr+xgb+mlp: 0.4637 | [+0.0049, +0.0248] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | lr, knn | 0.0284 | WRCDS | -0.0033 |
| BE | knn, mlp | 0.0280 | WRCDS | -0.0062 |
| BC | knn, svm | 0.0274 | WRCDS | -0.0036 |
| BD | knn, xgb | 0.0253 | WRCDS | -0.0064 |
| DE | xgb, mlp | 0.0131 | WSCP | +0.0047 |
| CD | svm, xgb | 0.0130 | WSCP | +0.0058 |
| AD | lr, xgb | 0.0116 | WSCP | +0.0062 |
| AE | lr, mlp | 0.0091 | ARC | +0.0003 |
| CE | svm, mlp | 0.0087 | WSCP | -0.0001 |
| AC | lr, svm | 0.0055 | WSCP | +0.0007 |

## Notes

- The paper used 150 features cut to 22 and contacts up to June 2013; the UCI file is the authors' public subset (19 inputs here, contacts up to November 2010), so the paper's test contacts are not in it. The reproduction keeps the paper's idea, testing on the most recent contacts, but not its data.
- ALIFT is computed from AUC: the area under the gains curve is p/2 + (1 - p) AUC, where p is the yes share of the test contacts. The paper's AUC 0.8 and ALIFT 0.7 fit that formula with p = 1/3, close to the 31% yes share of this file's last fifth.
- Fitted once, the neural network meets interest and employment rates it never saw (the economy changed fast in 2010) and falls apart on the most recent contacts; refitted on a rolling window, as in the paper, it recovers. The paper refitted every 10 contacts; every 500 here keeps the run short.
- 'pdays' = 999 means not contacted before; it is kept as a number (trees split it off; the others see a large value).
- The main runs use a random stratified split, as in every project.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# CYB-01: Network intrusion (NSL-KDD)

Run 2026-12-13 06:55 (1.65 min). 148,517 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Tavallaee M., Bagheri E., Lu W., Ghorbani A.A. (2009). A detailed analysis of the KDD CUP 99 data set. IEEE Symposium on Computational Intelligence for Security and Defense Applications (CISDA 2009)

## What was done, in order

1. **Split.** The data set's official split (KDDTrain+ for training, KDDTest+ for testing): 125,973 training items and 22,544 test items (41 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5346; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 7 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9992, test **0.8037**.
- CFA's choice (chosen on training): **WSCDS of DE** (XGBoost, neural network (MLP)): training 0.9991, test **0.8015**.
- No skill on the test part (the training class shares): 0.4308.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0040, -0.0004]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8037 (XGBoost), best combination 0.8091 (ASC of DE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.8015; difference [-0.0040, -0.0004]: worse than the best single model.

On the test part, 5 of 156 combinations score better than the best single model, and 16 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 26 | 1 of 26 |
| Diversity strength | 0 of 26 | 1 of 26 |
| Performance | 1 of 26 | 1 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Tavallaee et al. 2009, Fig. 4, accuracy on KDDTest+ (trained on the first 20% of KDDTrain+): J48 | 0.8105 |
| ... naive Bayes | 0.7656 |
| ... NBTree | 0.8202 |
| ... random forest | 0.8067 |
| ... random tree | 0.8159 |
| ... multi-layer perceptron | 0.7741 |
| ... SVM | 0.6952 |
| Reproduced here: our tree, first 20% of KDDTrain+ for training, KDDTest+ (their set-up) | accuracy 0.7935 (sd 0.0000) |
| Reproduced here: our nb, first 20% of KDDTrain+ for training, KDDTest+ (their set-up) | accuracy 0.8247 (sd 0.0000) |
| Reproduced here: our rf, first 20% of KDDTrain+ for training, KDDTest+ (their set-up) | accuracy 0.7793 (sd 0.0000) |
| Reproduced here: our mlp, first 20% of KDDTrain+ for training, KDDTest+ (their set-up) | accuracy 0.7734 (sd 0.0000) |
| Reproduced here: our svm, first 20% of KDDTrain+ for training, KDDTest+ (their set-up) | accuracy 0.7666 (sd 0.0000) |
| Ours: best single, chosen on training (test part) | 0.8037 |
| Ours: CFA's choice, chosen on training (test part) | 0.8015 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9992 | 0.8037 | [0.7986, 0.8088] | - |
| cfa | WSCDS of xgb, mlp | 0.9991 | 0.8015 | [0.7964, 0.8069] | [-0.0040, -0.0004] worse than the best single model |
| type:ASC | ASC of knn, xgb | 0.9990 | 0.8005 | [0.7951, 0.8054] | [-0.0056, -0.0008] worse than the best single model |
| type:ARC | ARC of xgb, mlp | 0.9986 | 0.7952 | [0.7899, 0.8006] | [-0.0110, -0.0060] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.9991 | 0.8015 | [0.7964, 0.8069] | [-0.0040, -0.0004] worse than the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9985 | 0.7944 | [0.7891, 0.7999] | [-0.0120, -0.0067] worse than the best single model |
| type:WSCP | WSCP of knn, xgb | 0.9990 | 0.8005 | [0.7951, 0.8054] | [-0.0056, -0.0008] worse than the best single model |
| type:WRCP | WRCP of xgb, mlp | 0.9986 | 0.7952 | [0.7899, 0.8006] | [-0.0110, -0.0060] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.9991 | 0.8015 | [0.7964, 0.8069] | [-0.0040, -0.0004] worse than the best single model |
| k3 | WSCDS of knn, xgb, mlp | 0.9988 | 0.7956 | [0.7903, 0.8009] | [-0.0104, -0.0060] worse than the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.9983 | 0.7964 | [0.7911, 0.8015] | [-0.0094, -0.0051] worse than the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9980 | 0.7875 | [0.7818, 0.7928] | [-0.0188, -0.0137] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9801 | 0.9801 | 0.7508 | 0.7508 | yes | A | 12.6 |
| nearest neighbours | neighbours | 0.9971 | 0.9971 | 0.7848 | 0.7847 | yes | B | 2.9 |
| SVM (RBF kernel) | kernel | 0.9900 | 0.9900 | 0.7747 | 0.7747 | yes | C | 34.7 |
| XGBoost | boosted trees | 0.9992 | 0.9992 | 0.8037 | 0.8035 | yes | D | 7.7 |
| neural network (MLP) | neural network | 0.9975 | 0.9975 | 0.7967 | 0.7967 | yes | E | 21.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9686 | WSCDS of knn+xgb: 0.9690 | [-0.0001, +0.0009] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | lr, xgb | 0.0684 | WSCP | -0.0136 |
| CD | svm, xgb | 0.0620 | WSCP | -0.0069 |
| AE | lr, mlp | 0.0605 | WSCP | -0.0142 |
| AB | lr, knn | 0.0596 | WSCP | -0.0038 |
| CE | svm, mlp | 0.0540 | WSCP | -0.0008 |
| BC | knn, svm | 0.0533 | WSCP | +0.0053 |
| BD | knn, xgb | 0.0189 | WSCDS | -0.0076 |
| DE | xgb, mlp | 0.0139 | WSCDS | -0.0022 |
| AC | lr, svm | 0.0113 | WSCP | +0.0071 |
| BE | knn, mlp | 0.0066 | ASC | -0.0174 |

## Notes

- The CFA run trains on all of KDDTrain+; the paper's learners used its first 20%.
- The 'difficulty' column (how many of the authors' learners labelled the record right) is left out.
- Official split, so no extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

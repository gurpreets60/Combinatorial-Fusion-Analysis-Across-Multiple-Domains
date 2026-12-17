# MAT-01: Rank of elliptic curves from Frobenius traces, all inputs pooled (five models)

Run 2026-12-16 19:09 (2.43 min). 214,072 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: He Y.-H., Lee K.-H., Oliver T. (2023). Machine learning invariants of arithmetic curves. Journal of Symbolic Computation 115, 478-491

## What was done, in order

1. **Split.** One random split (seed 0): 171,257 training items and 42,815 test items (58 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5158; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = XGBoost, C = neural network (MLP). The best single model (neural network (MLP)) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **neural network (MLP)** (score form): training 0.8733, test **0.8797**.
- CFA's choice (chosen on training): **WSCDS of BC** (XGBoost, neural network (MLP)): training 0.8750, test **0.8789**.
- No skill on the test part (the training class shares): 0.5158.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0025, +0.0008]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8797 (neural network (MLP)), best combination 0.8789 (WSCDS of BC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCDS of xgb+mlp, test 0.8794; difference [-0.0019, +0.0012]: no gain shown.

On the test part, 0 of 24 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| He, Lee & Oliver 2023, classifiers on the Frobenius traces (their words: high accuracies above 0.97) | 0.97 |
| Reproduced here: our mlp, rank 0 against rank 1 on the traces alone, 169,544 classes balanced, 5 random hold-outs (their set-up): accuracy, MCC | accuracy 0.8011 (sd 0.0029), MCC 0.6100 (sd 0.0044) |
| Reproduced here: our lr, rank 0 against rank 1 on the traces alone, 169,544 classes balanced, 5 random hold-outs (their set-up): accuracy, MCC | accuracy 0.7292 (sd 0.0010), MCC 0.4587 (sd 0.0019) |
| Ours: best single, chosen on training (test part) | 0.8797 |
| Ours: CFA's choice, chosen on training (test part) | 0.8789 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of mlp | 0.8733 | 0.8797 | [0.8766, 0.8830] | - |
| cfa | WSCDS of xgb, mlp | 0.8750 | 0.8789 | [0.8758, 0.8820] | [-0.0025, +0.0008] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.8737 | 0.8778 | [0.8745, 0.8807] | [-0.0038, -0.0001] worse than the best single model |
| type:ARC | ARC of xgb, mlp | 0.8688 | 0.8729 | [0.8696, 0.8760] | [-0.0084, -0.0053] worse than the best single model |
| type:WSCDS | WSCDS of xgb, mlp | 0.8750 | 0.8789 | [0.8758, 0.8820] | [-0.0025, +0.0008] no gain shown |
| type:WRCDS | WRCDS of lr, mlp | 0.8698 | 0.8762 | [0.8730, 0.8794] | [-0.0043, -0.0027] worse than the best single model |
| type:WSCP | WSCP of xgb, mlp | 0.8740 | 0.8782 | [0.8749, 0.8812] | [-0.0034, +0.0002] no gain shown |
| type:WRCP | WRCP of lr, xgb, mlp | 0.8481 | 0.8520 | [0.8487, 0.8555] | [-0.0301, -0.0254] worse than the best single model |
| k2 | WSCDS of xgb, mlp | 0.8750 | 0.8789 | [0.8758, 0.8820] | [-0.0025, +0.0008] no gain shown |
| k3 | WSCP of lr, xgb, mlp | 0.8644 | 0.8676 | [0.8644, 0.8708] | [-0.0143, -0.0101] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7694 | 0.7694 | 0.7694 | 0.7694 | yes | A | 15.1 |
| nearest neighbours | neighbours | 0.7704 | 0.7704 | 0.7708 | 0.7708 | yes |  | 6.7 |
| SVM (RBF kernel) | kernel | 0.7989 | 0.7989 | 0.8011 | 0.8011 | yes |  | 72.8 |
| XGBoost | boosted trees | 0.8441 | 0.8441 | 0.8461 | 0.8461 | yes | B | 15.2 |
| neural network (MLP) | neural network | 0.8733 | 0.8733 | 0.8797 | 0.8797 | yes | C | 24.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | lr, xgb, mlp | mlp (ASC): 0.7902 | WSCDS of xgb+mlp: 0.7906 | [-0.0025, +0.0031] no gain shown |
| macro F1 | lr, xgb, mlp | mlp (ASC): 0.8857 | WSCDS of xgb+mlp: 0.8857 | [-0.0018, +0.0016] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | lr, mlp | 0.3612 | WRCDS | -0.0035 |
| AB | lr, xgb | 0.2585 | WRCDS | -0.0046 |
| BC | xgb, mlp | 0.1093 | WSCDS | -0.0008 |

## Notes

- Cremona's database up to conductor 50,000: 214,201 isogeny classes, of which 214,072 have rank 0, 1 or 2 (the 129 of rank 3 or more are left out). One row per isogeny class, since both the traces and the rank are the same for every curve in a class; the rank here is the Mordell-Weil rank recorded in the database.
- At a prime of bad reduction the database writes a sign rather than a number: + for split multiplicative reduction (a_p = 1), - for non-split (a_p = -1) and 0 for additive. These are read as those values, so the trace vector is complete.
- The published work classifies curves by rank from the traces alone and reports accuracies above 0.97; its exact sample and split are not given in reproducible detail, so the row above repeats the nearest thing: rank 0 against rank 1, balanced, on the traces alone.
- The three readings of the traces are not independent information: the normalisation and the running sums are functions of the traces. They are kept apart because number theory reads them apart, and because a model has to find such a transformation for itself from the raw traces.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# MAT-07: Knot signature from hyperbolic invariants, all inputs pooled (five models)

Run 2026-12-16 17:53 (8.46 min). 243,718 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Davies A., Juhasz A., Lackenby M., Tomasev N. et al. (2021). Advancing mathematics by guiding human intuition with AI. Nature 600, 70-74; data and protocol from the authors' knot_theory notebook (github.com/google-deepmind/mathematics_conjectures)

## What was done, in order

1. **Split.** The paper's split: three quarters of the knots choose and an eighth validates (both the training part here), the last eighth is tested once: 213,253 training items and 30,465 test items (17 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2677; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (score form): training 0.9725, test **0.9741**.
- CFA's choice (chosen on training): **WSCP of BDE** (nearest neighbours, XGBoost, neural network (MLP)): training 0.9742, test **0.9774**.
- No skill on the test part (the training class shares): 0.2693.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0020, +0.0045]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9741 (XGBoost), best combination 0.9776 (WSCDS of BDE).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of knn+xgb+mlp, test 0.9774; difference [+0.0020, +0.0045]: beat the best single model.

On the test part, 20 of 156 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 26 | 1 of 26 |
| Diversity strength | 5 of 26 | 2 of 26 |
| Performance | 6 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Davies et al. 2021, their feedforward network on all invariants (their notebook: about 80%) | 0.8 |
| Davies et al. 2021, their network on the three salient invariants alone (their notebook: about the same) | 0.8 |
| Davies et al. 2021, the natural-slope rule, rounded (their notebook: above 70%) | 0.7 |
| Reproduced here: The authors' own rule on our test knots: the natural slope halved, rounded to an even signature: accuracy | accuracy 0.7370 (all 243,718 knots: 0.7394) |
| Ours: best single, chosen on training (test part) | 0.9741 |
| Ours: CFA's choice, chosen on training (test part) | 0.9774 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9725 | 0.9741 | [0.9723, 0.9757] | - |
| cfa | WSCP of knn, xgb, mlp | 0.9742 | 0.9774 | [0.9757, 0.9789] | [+0.0020, +0.0045] beat the best single model |
| type:ASC | ASC of knn, xgb, mlp | 0.9742 | 0.9774 | [0.9758, 0.9790] | [+0.0021, +0.0046] beat the best single model |
| type:ARC | ARC of knn, xgb, mlp | 0.9717 | 0.9744 | [0.9728, 0.9760] | [-0.0008, +0.0014] no gain shown |
| type:WSCDS | WSCDS of knn, xgb, mlp | 0.9741 | 0.9776 | [0.9759, 0.9791] | [+0.0022, +0.0048] beat the best single model |
| type:WRCDS | WRCDS of xgb, mlp | 0.9725 | 0.9742 | [0.9724, 0.9757] | [+0.0000, +0.0002] no gain shown |
| type:WSCP | WSCP of knn, xgb, mlp | 0.9742 | 0.9774 | [0.9757, 0.9789] | [+0.0020, +0.0045] beat the best single model |
| type:WRCP | WRCP of knn, xgb, mlp | 0.9713 | 0.9741 | [0.9725, 0.9757] | [-0.0012, +0.0011] no gain shown |
| k2 | WSCP of knn, xgb | 0.9731 | 0.9752 | [0.9734, 0.9768] | [-0.0002, +0.0022] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 0.9742 | 0.9774 | [0.9757, 0.9789] | [+0.0020, +0.0045] beat the best single model |
| k4 | WSCP of lr, knn, xgb, mlp | 0.9726 | 0.9756 | [0.9739, 0.9773] | [+0.0003, +0.0027] beat the best single model |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.9701 | 0.9730 | [0.9711, 0.9747] | [-0.0024, +0.0002] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.8350 | 0.8350 | 0.8363 | 0.8363 | yes | A | 114.1 |
| nearest neighbours | neighbours | 0.9510 | 0.9510 | 0.9549 | 0.9549 | yes | B | 7.6 |
| SVM (RBF kernel) | kernel | 0.9295 | 0.9295 | 0.9313 | 0.9313 | yes | C | 277.7 |
| XGBoost | boosted trees | 0.9725 | 0.9725 | 0.9741 | 0.9741 | yes | D | 38.1 |
| neural network (MLP) | neural network | 0.9685 | 0.9685 | 0.9722 | 0.9722 | yes | E | 45.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | lr, knn, svm, xgb, mlp | xgb (ASC): 0.9318 | WRCDS of xgb+mlp: 0.9321 | [+0.0000, +0.0008] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | lr, mlp | 0.2155 | WRCDS | -0.0011 |
| AD | lr, xgb | 0.1927 | WRCDS | -0.0012 |
| AB | lr, knn | 0.1747 | WSCP | +0.0080 |
| CE | svm, mlp | 0.1351 | WSCDS | -0.0034 |
| CD | svm, xgb | 0.1133 | WRCDS | -0.0007 |
| BC | knn, svm | 0.1006 | WSCP | +0.0106 |
| AC | lr, svm | 0.0826 | WRCDS | +0.0000 |
| BE | knn, mlp | 0.0809 | WSCDS | +0.0032 |
| BD | knn, xgb | 0.0616 | WSCP | +0.0011 |
| DE | xgb, mlp | 0.0308 | ASC | +0.0022 |

## Notes

- 243,746 knots in the authors' file; the 28 with a signature seen fewer than 50 times (|signature| of 12 or 14) are left out so that every signature can be scored out of fold, which leaves 243,718 knots and 11 signatures. The commonest signature, 0, covers 26.8% of them, which is the level a model without skill reaches.
- The paper's measure is the share of knots whose signature is predicted exactly, and the signature is always even, so this is a classification over the even integers, as in the authors' own network.
- The authors' rule is not fitted on anything: it is the theorem's approximation, slope/2, rounded. It is scored here on the same test knots as everything else, so the comparison is exact rather than quoted.
- The three views are the paper's own division: the three invariants its saliency analysis singled out, the rest of the geometry, and the symmetry group. If the paper is right that the three carry nearly all of the information, the other two views should add little, and CFA over the views should not beat the pooled design by much.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

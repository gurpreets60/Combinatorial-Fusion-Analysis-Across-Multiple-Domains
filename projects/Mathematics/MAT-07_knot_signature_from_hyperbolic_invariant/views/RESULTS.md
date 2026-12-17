# MAT-07: Knot signature from hyperbolic invariants, one model per view (3 views)

Run 2026-12-16 18:20 (26.41 min). 243,718 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Davies A., Juhasz A., Lackenby M., Tomasev N. et al. (2021). Advancing mathematics by guiding human intuition with AI. Nature 600, 70-74; data and protocol from the authors' knot_theory notebook (github.com/google-deepmind/mathematics_conjectures)

## What was done, in order

1. **Split.** The paper's split: three quarters of the knots choose and an eighth validates (both the training part here), the last eighth is tested once: 213,253 training items and 30,465 test items (17 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2677; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = slope, B = geometry, C = symmetry. The best single model (slope) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **slope** (score form): training 0.9594, test **0.9635**.
- CFA's choice (chosen on training): **WSCP of AC** (slope, symmetry): training 0.9594, test **0.9636**.
- No skill on the test part (the training class shares): 0.2693.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0004, +0.0005]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9635 (slope), best combination 0.9636 (WSCP of AC).

On the test part, 1 of 24 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 1 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Davies et al. 2021, their feedforward network on all invariants (their notebook: about 80%) | 0.8 |
| Davies et al. 2021, their network on the three salient invariants alone (their notebook: about the same) | 0.8 |
| Davies et al. 2021, the natural-slope rule, rounded (their notebook: above 70%) | 0.7 |
| Reproduced here: The authors' own rule on our test knots: the natural slope halved, rounded to an even signature: accuracy | accuracy 0.7370 (all 243,718 knots: 0.7394) |
| Ours: best single, chosen on training (test part) | 0.9635 |
| Ours: CFA's choice, chosen on training (test part) | 0.9636 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of slope | 0.9594 | 0.9635 | [0.9615, 0.9656] | - |
| cfa | WSCP of slope, symmetry | 0.9594 | 0.9636 | [0.9615, 0.9656] | [-0.0004, +0.0005] no gain shown |
| type:ASC | ASC of slope, symmetry | 0.9591 | 0.9627 | [0.9607, 0.9649] | [-0.0016, +0.0001] no gain shown |
| type:ARC | ARC of slope, geometry | 0.9011 | 0.9067 | [0.9033, 0.9099] | [-0.0598, -0.0538] worse than the best single model |
| type:WSCDS | WSCDS of slope, geometry | 0.9578 | 0.9626 | [0.9607, 0.9647] | [-0.0017, +0.0000] no gain shown |
| type:WRCDS | WRCDS of slope, geometry, symmetry | 0.8981 | 0.9027 | [0.8993, 0.9060] | [-0.0638, -0.0577] worse than the best single model |
| type:WSCP | WSCP of slope, symmetry | 0.9594 | 0.9636 | [0.9615, 0.9656] | [-0.0004, +0.0005] no gain shown |
| type:WRCP | WRCP of slope, geometry | 0.8940 | 0.8994 | [0.8961, 0.9026] | [-0.0674, -0.0609] worse than the best single model |
| k2 | WSCP of slope, symmetry | 0.9594 | 0.9636 | [0.9615, 0.9656] | [-0.0004, +0.0005] no gain shown |
| k3 | WSCP of slope, geometry, symmetry | 0.9580 | 0.9627 | [0.9607, 0.9648] | [-0.0017, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| slope |  | 0.9594 | 0.9594 | 0.9635 | 0.9635 | yes | A | 379.6 |
| geometry |  | 0.8145 | 0.8145 | 0.8262 | 0.8262 | yes | B | 648.1 |
| symmetry |  | 0.2677 | 0.2677 | 0.2694 | 0.2694 | yes | C | 530.1 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | slope, geometry, symmetry | slope (ASC): 0.9110 | WSCP of slope+geometry: 0.9110 | [-0.0011, +0.0010] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | slope, symmetry | 0.8571 | WSCP | +0.0000 |
| BC | geometry, symmetry | 0.7725 | ASC | +0.0010 |
| AB | slope, geometry | 0.2504 | WSCP | -0.0006 |

## Notes

- 243,746 knots in the authors' file; the 28 with a signature seen fewer than 50 times (|signature| of 12 or 14) are left out so that every signature can be scored out of fold, which leaves 243,718 knots and 11 signatures. The commonest signature, 0, covers 26.8% of them, which is the level a model without skill reaches.
- The paper's measure is the share of knots whose signature is predicted exactly, and the signature is always even, so this is a classification over the even integers, as in the authors' own network.
- The authors' rule is not fitted on anything: it is the theorem's approximation, slope/2, rounded. It is scored here on the same test knots as everything else, so the comparison is exact rather than quoted.
- The three views are the paper's own division: the three invariants its saliency analysis singled out, the rest of the geometry, and the symmetry group. If the paper is right that the three carry nearly all of the information, the other two views should add little, and CFA over the views should not beat the pooled design by much.
- The views: slope (3 inputs: the three invariants the paper found salient: longitudinal translation and the two parts of the meridional translation), geometry (8 inputs: the other eight geometric invariants: volume, Chern-Simons, cusp volume, injectivity radius, the short geodesic and the two torsion degrees), symmetry (6 inputs: the knot's symmetry group, as indicators). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

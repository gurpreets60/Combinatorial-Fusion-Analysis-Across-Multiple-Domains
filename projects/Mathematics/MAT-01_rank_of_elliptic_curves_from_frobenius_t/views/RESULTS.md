# MAT-01: Rank of elliptic curves from Frobenius traces, one model per view (4 views)

Run 2026-12-16 19:16 (6.85 min). 214,072 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: He Y.-H., Lee K.-H., Oliver T. (2023). Machine learning invariants of arithmetic curves. Journal of Symbolic Computation 115, 478-491

## What was done, in order

1. **Split.** One random split (seed 0): 171,257 training items and 42,815 test items (58 inputs).
2. **Score.** 4 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.5158; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates and the best of the rest): A = traces, B = normalised, C = running_sums, D = invariants. The best single model (traces) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **traces** (score form): training 0.8118, test **0.8161**.
- CFA's choice (chosen on training): **ASC of AB** (traces, normalised): training 0.8118, test **0.8161**.
- No skill on the test part (the training class shares): 0.5158.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8161 (traces), best combination 0.8161 (ASC of AB).

On the test part, 0 of 66 combinations score better than the best single model, and 0 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 0 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| He, Lee & Oliver 2023, classifiers on the Frobenius traces (their words: high accuracies above 0.97) | 0.97 |
| Reproduced here: our mlp, rank 0 against rank 1 on the traces alone, 169,544 classes balanced, 5 random hold-outs (their set-up): accuracy, MCC | accuracy 0.8011 (sd 0.0029), MCC 0.6100 (sd 0.0044) |
| Reproduced here: our lr, rank 0 against rank 1 on the traces alone, 169,544 classes balanced, 5 random hold-outs (their set-up): accuracy, MCC | accuracy 0.7292 (sd 0.0010), MCC 0.4587 (sd 0.0019) |
| Ours: best single, chosen on training (test part) | 0.8161 |
| Ours: CFA's choice, chosen on training (test part) | 0.8161 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of traces | 0.8118 | 0.8161 | [0.8124, 0.8200] | - |
| cfa | ASC of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| k2 | ASC of traces, normalised | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| k3 | WRCDS of traces, normalised, running_sums | 0.8118 | 0.8161 | [0.8124, 0.8200] | [+0.0000, +0.0000] no gain shown |
| k4 | WRCDS of traces, normalised, running_sums, invariants | 0.8115 | 0.8154 | [0.8118, 0.8193] | [-0.0011, -0.0002] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| traces |  | 0.8118 | 0.8118 | 0.8161 | 0.8161 | yes | A | 107.2 |
| normalised |  | 0.8118 | 0.8118 | 0.8161 | 0.8161 | yes | B | 108.5 |
| running_sums |  | 0.7675 | 0.7675 | 0.7660 | 0.7660 | yes | C | 84.8 |
| invariants |  | 0.5198 | 0.5198 | 0.5189 | 0.5189 | yes | D | 88.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MCC | traces, normalised, running_sums, invariants | traces (ASC): 0.6807 | WSCP of traces+invariants: 0.6808 | [-0.0010, +0.0010] no gain shown |
| macro F1 | traces, normalised, running_sums, invariants | traces (ASC): 0.8251 | ASC of traces+normalised: 0.8251 | [+0.0000, +0.0000] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | traces, invariants | 0.6189 | WRCDS | +0.0000 |
| BD | normalised, invariants | 0.6189 | WRCDS | +0.0000 |
| CD | running_sums, invariants | 0.5390 | WRCDS | +0.0000 |
| AC | traces, running_sums | 0.0915 | WRCDS | -0.0007 |
| BC | normalised, running_sums | 0.0915 | WRCDS | -0.0007 |
| AB | traces, normalised | 0.0000 | ASC | +0.0000 |

## Notes

- Cremona's database up to conductor 50,000: 214,201 isogeny classes, of which 214,072 have rank 0, 1 or 2 (the 129 of rank 3 or more are left out). One row per isogeny class, since both the traces and the rank are the same for every curve in a class; the rank here is the Mordell-Weil rank recorded in the database.
- At a prime of bad reduction the database writes a sign rather than a number: + for split multiplicative reduction (a_p = 1), - for non-split (a_p = -1) and 0 for additive. These are read as those values, so the trace vector is complete.
- The published work classifies curves by rank from the traces alone and reports accuracies above 0.97; its exact sample and split are not given in reproducible detail, so the row above repeats the nearest thing: rank 0 against rank 1, balanced, on the traces alone.
- The three readings of the traces are not independent information: the normalisation and the running sums are functions of the traces. They are kept apart because number theory reads them apart, and because a model has to find such a transformation for itself from the raw traces.
- The views: traces (25 inputs: the first 25 Frobenius traces a_p, as the published work uses them), normalised (25 inputs: the same traces divided by the square root of p (the Sato-Tate normalisation)), running_sums (5 inputs: the running sums of a_p log(p)/p, the classical heuristic for the rank), invariants (3 inputs: the curve's other recorded invariants: conductor, how many curves are in its isogeny class, and the order of the torsion group). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# MAT-06: Hodge number h11 of Calabi-Yau threefolds (CICY), one model per view (4 views)

Run 2026-12-16 19:06 (27.09 min). 7,809 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Erbin H., Finotello R. (2021). Machine learning for complete intersection Calabi-Yau manifolds: a methodological study. Physical Review D 103, 126014; the list and the task are from Bull K., He Y.-H., Jejjala V., Mishra C. (2018). Machine learning CICY threefolds. Physics Letters B 785, 65-72

## What was done, in order

1. **Split.** One random split (seed 0): 6,247 training items and 1,562 test items (212 inputs).
2. **Score.** 4 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1873; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 1 of 6; 2 candidates; kept (the candidates and the best of the rest): A = matrix, B = size, C = row_degrees, D = column_degrees. The best single model (matrix) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **matrix** (score form): training 0.7773, test **0.7849**.
- CFA's choice (chosen on training): **WSCDS of AB** (matrix, size): training 0.7604, test **0.7599**.
- No skill on the test part (the training class shares): 0.1876.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0365, -0.0134]: **worse than the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7849 (matrix), best combination 0.7599 (WSCDS of AB).
- Over all 11 splits: CFA's choice ahead in **0**, tied in 0, behind in 11; mean difference **-0.0226** (sd 0.0036); corrected resampled t-test (Nadeau & Bengio 2003): t = -10.90, p < 0.001: **worse than the best single model**.

On the test part, 0 of 66 combinations score better than the best single model, and 10 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 11 | 0 of 11 |
| Diversity strength | 0 of 11 | 0 of 11 |
| Performance | 0 of 11 | 0 of 11 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7849 (matrix (ASC)) | mean 0.7929, range 0.7836 to 0.8073 |
| CFA's choice, test | 0.7599 (WSCDS of matrix+size) | mean 0.7702, range 0.7561 to 0.7875 |
| CFA minus best single | -0.0250, 95% CI [-0.0365, -0.0134] | mean -0.0226, sd 0.0036, range -0.0288 to -0.0186 |
| Verdict | worse than the best single model | CFA ahead in 0, tied in 0, behind in 11 |
| What each split's own bootstrap would conclude | worse than the best single model | beat: 0, no gain shown: 0, worse: 11 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -10.90, p < 0.001: worse than the best single model |

Between splits the best single model's test accuracy moved over 0.0237 and the difference over 0.0102 (one split's 95% interval is 0.0221 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | matrix (ASC): 0.7849 | yes | WSCDS of matrix+size | 0.7599 | -0.0250 [-0.0365, -0.0134] | worse than the best single model | 1 of 6 | 0% |
| 1 | matrix (ASC): 0.7990 | yes | WRCDS of matrix+row_degrees | 0.7778 | -0.0211 [-0.0333, -0.0096] | worse than the best single model | 4 of 6 | 0% |
| 2 | matrix (ASC): 0.7868 | yes | WRCDS of matrix+row_degrees | 0.7631 | -0.0237 [-0.0352, -0.0115] | worse than the best single model | 1 of 6 | 0% |
| 3 | matrix (ASC): 0.7849 | yes | WRCDS of matrix+row_degrees | 0.7561 | -0.0288 [-0.0403, -0.0173] | worse than the best single model | 4 of 6 | 0% |
| 4 | matrix (ASC): 0.8073 | yes | WRCDS of matrix+row_degrees | 0.7875 | -0.0198 [-0.0301, -0.0096] | worse than the best single model | 1 of 6 | 0% |
| 5 | matrix (ASC): 0.7977 | yes | WSCDS of matrix+size | 0.7702 | -0.0275 [-0.0397, -0.0147] | worse than the best single model | 2 of 6 | 0% |
| 6 | matrix (ASC): 0.7836 | yes | WRCDS of matrix+row_degrees | 0.7644 | -0.0192 [-0.0288, -0.0096] | worse than the best single model | 4 of 6 | 0% |
| 7 | matrix (ASC): 0.7990 | yes | WRCDS of matrix+row_degrees | 0.7798 | -0.0192 [-0.0288, -0.0096] | worse than the best single model | 4 of 6 | 0% |
| 8 | matrix (ASC): 0.7894 | yes | WRCDS of matrix+row_degrees | 0.7644 | -0.0250 [-0.0371, -0.0134] | worse than the best single model | 1 of 6 | 0% |
| 9 | matrix (ASC): 0.7855 | yes | WRCDS of matrix+row_degrees | 0.7644 | -0.0211 [-0.0320, -0.0096] | worse than the best single model | 1 of 6 | 0% |
| 10 | matrix (ASC): 0.8035 | yes | WRCDS of matrix+row_degrees | 0.7849 | -0.0186 [-0.0288, -0.0090] | worse than the best single model | 4 of 6 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Erbin & Finotello 2021, inception-like network, 70% of the list to train | 0.99 |
| Erbin & Finotello 2021, inception-like network, 30% of the list to train | 0.97 |
| Reproduced here: our mlp, 30% of the list to train (their set-up), 5 random splits: accuracy, macro F1 | accuracy 0.7271 (sd 0.0084), macro F1 0.6425 (sd 0.0197) |
| Reproduced here: our mlp, 70% of the list to train (their set-up), 5 random splits: accuracy, macro F1 | accuracy 0.7927 (sd 0.0122), macro F1 0.7342 (sd 0.0089) |
| Ours: best single, chosen on training (test part) | 0.7849 |
| Ours: CFA's choice, chosen on training (test part) | 0.7599 |
| Ours over 11 splits: best single, mean | 0.7929 |
| Ours over 11 splits: CFA's choice, mean | 0.7702 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of matrix | 0.7773 | 0.7849 | [0.7663, 0.8047] | - |
| cfa | WSCDS of matrix, size | 0.7604 | 0.7599 | [0.7413, 0.7810] | [-0.0365, -0.0134] worse than the best single model |
| type:ASC | ASC of matrix, size | 0.7492 | 0.7516 | [0.7324, 0.7734] | [-0.0467, -0.0192] worse than the best single model |
| type:ARC | ARC of matrix, size | 0.6999 | 0.6959 | [0.6748, 0.7202] | [-0.1063, -0.0711] worse than the best single model |
| type:WSCDS | WSCDS of matrix, size | 0.7604 | 0.7599 | [0.7413, 0.7810] | [-0.0365, -0.0134] worse than the best single model |
| type:WRCDS | WRCDS of matrix, row_degrees | 0.7575 | 0.7580 | [0.7375, 0.7785] | [-0.0378, -0.0160] worse than the best single model |
| type:WSCP | WSCP of matrix, size | 0.7576 | 0.7561 | [0.7369, 0.7778] | [-0.0410, -0.0160] worse than the best single model |
| type:WRCP | WRCP of matrix, row_degrees, column_degrees | 0.6928 | 0.6908 | [0.6690, 0.7132] | [-0.1127, -0.0730] worse than the best single model |
| k2 | WSCDS of matrix, size | 0.7604 | 0.7599 | [0.7413, 0.7810] | [-0.0365, -0.0134] worse than the best single model |
| k3 | WSCDS of matrix, size, column_degrees | 0.7279 | 0.7298 | [0.7087, 0.7529] | [-0.0723, -0.0378] worse than the best single model |
| k4 | WSCP of matrix, size, row_degrees, column_degrees | 0.6887 | 0.6953 | [0.6735, 0.7190] | [-0.1082, -0.0698] worse than the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| matrix |  | 0.7773 | 0.7773 | 0.7849 | 0.7849 | yes | A | 51.5 |
| size |  | 0.6541 | 0.6541 | 0.6479 | 0.6479 | yes | B | 32.1 |
| row_degrees |  | 0.6677 | 0.6677 | 0.6722 | 0.6722 | yes | C | 25.4 |
| column_degrees |  | 0.6563 | 0.6563 | 0.6440 | 0.6440 | yes | D | 30.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | matrix, size, row_degrees, column_degrees | matrix (ASC): 0.7351 | WSCDS of matrix+size: 0.7173 | [-0.0368, +0.0009] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | row_degrees, column_degrees | 0.2503 | ASC | +0.0013 |
| AC | matrix, row_degrees | 0.2394 | WRCDS | -0.0269 |
| BC | size, row_degrees | 0.2360 | WSCDS | +0.0006 |
| AD | matrix, column_degrees | 0.1758 | WSCDS | -0.0275 |
| AB | matrix, size | 0.1505 | WSCDS | -0.0250 |
| BD | size, column_degrees | 0.0319 | ASC | +0.0077 |

## Notes

- 7,890 manifolds in the list; the 22 whose Hodge numbers are not recorded and the 59 whose Hodge number is seen fewer than 25 times (h11 of 1, 14, 15, 16 or 19) are left out, which leaves 7,809 manifolds and 12 values of h11, about 1% of the list set aside.
- The published numbers come from training on 30% and on 70% of the list; both are reproduced above with our neural network on all four descriptions pooled, so the paper's figure and ours are on the same footing before CFA is brought in.
- h^(1,1) equals the number of projective spaces for 62% of the list, so the size view alone is a strong scoring system; this is why the published work treats the matrix itself as the interesting input.
- The rows and columns of a configuration matrix can be permuted without changing the manifold, so the padded matrix holds one arbitrary ordering of each; the row and column degree views are sorted, and so do not depend on the ordering.
- The views: matrix (180 inputs: the configuration matrix itself, padded with zeros to 12 by 15), size (5 inputs: how big it is: how many projective spaces and polynomials, the total degree, how many zeros), row_degrees (12 inputs: the sorted row sums: the dimension of each projective space plus one), column_degrees (15 inputs: the sorted column sums: the degree of each defining polynomial). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

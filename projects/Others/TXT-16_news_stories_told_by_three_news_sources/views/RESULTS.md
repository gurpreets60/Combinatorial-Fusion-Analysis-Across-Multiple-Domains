# TXT-16: Topic of a news story from three newsrooms' words (3-Sources), one model per view (3 views)

Run 2026-12-15 14:07 (8.9 min). 169 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Greene D. and Cunningham P. (2009). A Matrix Factorization Approach for Integrating Multiple Data Views. Lecture Notes in Computer Science 5781, 423-438 (the data set's paper)

## What was done, in order

1. **Split.** One random split (seed 0): 135 training items and 34 test items (10259 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3333; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 2 of 3; 3 candidates; kept (the candidates and the best of the rest): A = BBC, B = Reuters, C = The Guardian. The best single model (BBC) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **BBC** (score form): training 0.9111, test **0.9412**.
- CFA's choice (chosen on training): **WRCDS of ABC** (BBC, Reuters, The Guardian): training 0.9481, test **0.9412**.
- No skill on the test part (the training class shares): 0.3235.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.0000]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9412 (BBC), best combination 0.9412 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **5**, tied in 3, behind in 3; mean difference **+0.0107** (sd 0.0329); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.55, p = 0.591: **no gain shown**.

On the test part, 0 of 24 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 4 | 0 of 4 |
| Diversity strength | 0 of 4 | 0 of 4 |
| Performance | 0 of 4 | 0 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9412 (BBC (ASC)) | mean 0.9171, range 0.8529 to 0.9412 |
| CFA's choice, test | 0.9412 (WRCDS of BBC+Reuters+The Guardian) | mean 0.9278, range 0.8824 to 0.9706 |
| CFA minus best single | +0.0000, 95% CI [+0.0000, +0.0000] | mean +0.0107, sd 0.0329, range -0.0294 to +0.0588 |
| Verdict | no gain shown | CFA ahead in 5, tied in 3, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 11, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.55, p = 0.591: no gain shown |

Between splits the best single model's test accuracy moved over 0.0882 and the difference over 0.0882 (one split's 95% interval is 0.1231 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | BBC (ASC): 0.9412 | yes | WRCDS of BBC+Reuters+The Guardian | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown | 2 of 3 | 0% |
| 1 | The Guardian (ASC): 0.9118 | yes | ASC of BBC+Reuters+The Guardian | 0.9412 | +0.0294 [-0.0588, +0.1176] | no gain shown | 2 of 3 | 83% |
| 2 | BBC (ASC): 0.9118 | yes | WRCDS of BBC+Reuters+The Guardian | 0.9706 | +0.0588 [+0.0000, +0.1471] | no gain shown | 2 of 3 | 71% |
| 3 | The Guardian (ASC): 0.9118 | yes | ARC of Reuters+The Guardian | 0.9412 | +0.0294 [+0.0000, +0.0882] | no gain shown | 1 of 3 | 38% |
| 4 | The Guardian (ASC): 0.9412 | yes | WSCDS of BBC+Reuters+The Guardian | 0.9412 | +0.0000 [-0.0882, +0.0882] | no gain shown | 1 of 3 | 17% |
| 5 | The Guardian (ASC): 0.9118 | yes | ASC of Reuters+The Guardian | 0.8824 | -0.0294 [-0.0882, +0.0000] | no gain shown | 2 of 3 | 4% |
| 6 | The Guardian (ASC): 0.9412 | yes | WSCDS of BBC+Reuters+The Guardian | 0.9118 | -0.0294 [-0.0882, +0.0000] | no gain shown | 1 of 3 | 0% |
| 7 | BBC (ASC): 0.9118 | yes | ASC of BBC+Reuters | 0.9412 | +0.0294 [-0.0588, +0.1184] | no gain shown | 1 of 3 | 29% |
| 8 | The Guardian (ASC): 0.9412 | yes | ASC of BBC+The Guardian | 0.9118 | -0.0294 [-0.1176, +0.0588] | no gain shown | 2 of 3 | 58% |
| 9 | BBC (ASC): 0.8529 | yes | ASC of Reuters+The Guardian | 0.9118 | +0.0588 [-0.0588, +0.1765] | no gain shown | 2 of 3 | 83% |
| 10 | Reuters (ASC): 0.9118 | yes | WSCDS of Reuters+The Guardian | 0.9118 | +0.0000 [+0.0000, +0.0000] | no gain shown | 1 of 3 | 17% |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of BBC | 0.9111 | 0.9412 | [0.8529, 1.0000] | - |
| cfa | WRCDS of BBC, Reuters, The Guardian | 0.9481 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ASC | ASC of BBC, Reuters, The Guardian | 0.9333 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:ARC | ARC of BBC, Reuters, The Guardian | 0.9407 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCDS | WSCDS of BBC, Reuters, The Guardian | 0.9333 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCDS | WRCDS of BBC, Reuters, The Guardian | 0.9481 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WSCP | WSCP of BBC, Reuters, The Guardian | 0.9333 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of BBC, Reuters, The Guardian | 0.9481 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k2 | WRCDS of BBC, The Guardian | 0.9407 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |
| k3 | WRCDS of BBC, Reuters, The Guardian | 0.9481 | 0.9412 | [0.8529, 1.0000] | [+0.0000, +0.0000] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| BBC |  | 0.9111 | 0.9111 | 0.9412 | 0.9412 | yes | A | 14.7 |
| Reuters |  | 0.8963 | 0.8963 | 0.8824 | 0.8824 | yes | B | 16.2 |
| The Guardian |  | 0.8963 | 0.8963 | 0.9118 | 0.9118 | yes | C | 17.2 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | BBC, Reuters, The Guardian | BBC (ASC): 0.9023 | WRCDS of BBC+Reuters+The Guardian: 0.9171 | [-0.0417, +0.0556] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | BBC, The Guardian | 0.0401 | WRCDS | +0.0000 |
| BC | Reuters, The Guardian | 0.0343 | ASC | +0.0000 |
| AB | BBC, Reuters | 0.0337 | ASC | +0.0000 |

## Notes

- The paper clusters these stories (it reports normalised mutual information against the labels), so there is no published classification accuracy to compare with; the comparison here is between the two designs and the best single source.
- Only the 169 stories every source reported are used. The data set's own point is that coverage differs: 194 stories appeared in two sources and 53 in one, and those cannot be scored by all three systems.
- The terms were stemmed, stop-word filtered and frequency filtered by the data set's authors; the only step here is TF-IDF inside each view.
- The test part is 34 stories, so accuracy moves in steps of 0.029 and every design here lands on the same value: the result is a tie at a ceiling, not evidence either way. The eleven splits are the number to read.
- The views: BBC (3560 inputs), Reuters (3068 inputs), The Guardian (3631 inputs). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

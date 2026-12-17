# BIO-16: Plant species from three leaf descriptors (99 species), one model per view (3 views)

Run 2026-12-15 20:42 (33.97 min). 1,584 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Mallah C., Cope J. and Orwell J. (2013). Plant Leaf Classification Using Probabilistic Integration of Shape, Texture and Margin Features. Signal Processing, Pattern Recognition and Applications (SPPRA)

## What was done, in order

1. **Split.** One random split (seed 0): 1,267 training items and 317 test items (192 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0103; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = shape, B = margin, C = texture. The best single model (texture) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **texture** (score form): training 0.8232, test **0.8423**.
- CFA's choice (chosen on training): **WRCDS of ABC** (shape, margin, texture): training 0.9724, test **0.9874**.
- No skill on the test part (the training class shares): 0.0095.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.1104, +0.1893]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8423 (texture), best combination 0.9905 (ARC of ABC).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.1431** (sd 0.0189); corrected resampled t-test (Nadeau & Bengio 2003): t = 12.97, p < 0.001: **beat the best single model**.

On the test part, 24 of 24 combinations score better than the best single model, and 24 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8423 (texture (ASC)) | mean 0.8317, range 0.7918 to 0.8517 |
| CFA's choice, test | 0.9874 (WRCDS of shape+margin+texture) | mean 0.9748, range 0.9621 to 0.9874 |
| CFA minus best single | +0.1451, 95% CI [+0.1104, +0.1893] | mean +0.1431, sd 0.0189, range +0.1230 to +0.1703 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 11, no gain shown: 0, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 12.97, p < 0.001: beat the best single model |

Between splits the best single model's test accuracy moved over 0.0599 and the difference over 0.0473 (one split's 95% interval is 0.0875 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | texture (ASC): 0.8423 | yes | WRCDS of shape+margin+texture | 0.9874 | +0.1451 [+0.1104, +0.1893] | beat the best single model | 1 of 3 | 100% |
| 1 | texture (ASC): 0.8454 | yes | WRCDS of shape+margin+texture | 0.9748 | +0.1293 [+0.0882, +0.1735] | beat the best single model | 2 of 3 | 96% |
| 2 | margin (ASC): 0.8107 | yes | WRCDS of shape+margin+texture | 0.9779 | +0.1672 [+0.1230, +0.2177] | beat the best single model | 1 of 3 | 100% |
| 3 | texture (ASC): 0.8517 | yes | ARC of shape+margin+texture | 0.9748 | +0.1230 [+0.0820, +0.1640] | beat the best single model | 1 of 3 | 100% |
| 4 | margin (ASC): 0.8076 | yes | WSCP of shape+margin+texture | 0.9653 | +0.1577 [+0.1136, +0.2019] | beat the best single model | 1 of 3 | 100% |
| 5 | texture (ASC): 0.8139 | yes | WRCDS of shape+margin+texture | 0.9779 | +0.1640 [+0.1199, +0.2082] | beat the best single model | 2 of 3 | 100% |
| 6 | margin (ASC): 0.8423 | yes | WRCDS of shape+margin+texture | 0.9842 | +0.1420 [+0.1009, +0.1861] | beat the best single model | 1 of 3 | 96% |
| 7 | texture (ASC): 0.8517 | yes | ARC of shape+margin+texture | 0.9811 | +0.1293 [+0.0883, +0.1703] | beat the best single model | 1 of 3 | 100% |
| 8 | margin (ASC): 0.8391 | yes | ARC of shape+margin+texture | 0.9621 | +0.1230 [+0.0757, +0.1703] | beat the best single model | 2 of 3 | 96% |
| 9 | margin (ASC): 0.8517 | yes | ARC of shape+margin+texture | 0.9748 | +0.1230 [+0.0757, +0.1672] | beat the best single model | 1 of 3 | 100% |
| 10 | margin (ASC): 0.7918 | yes | WRCDS of shape+margin+texture | 0.9621 | +0.1703 [+0.1262, +0.2177] | beat the best single model | 1 of 3 | 100% |

## Beside the paper's numbers

| | Value |
|---|---|
| The paper is behind a paywall and no open copy gives its accuracy on this set, so there is no published number to compare with; the paper's design (integrating the three descriptors) is the design of the views half of this project | not checked |
| Ours: best single, chosen on training (test part) | 0.8423 |
| Ours: CFA's choice, chosen on training (test part) | 0.9874 |
| Ours over 11 splits: best single, mean | 0.8317 |
| Ours over 11 splits: CFA's choice, mean | 0.9748 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of texture | 0.8232 | 0.8423 | [0.7981, 0.8801] | - |
| cfa | WRCDS of shape, margin, texture | 0.9724 | 0.9874 | [0.9748, 0.9968] | [+0.1104, +0.1893] beat the best single model |
| type:ASC | ASC of shape, margin, texture | 0.9637 | 0.9716 | [0.9527, 0.9874] | [+0.0946, +0.1703] beat the best single model |
| type:ARC | ARC of shape, margin, texture | 0.9708 | 0.9905 | [0.9779, 1.0000] | [+0.1136, +0.1894] beat the best single model |
| type:WSCDS | WSCDS of shape, margin, texture | 0.9645 | 0.9779 | [0.9621, 0.9937] | [+0.1009, +0.1767] beat the best single model |
| type:WRCDS | WRCDS of shape, margin, texture | 0.9724 | 0.9874 | [0.9748, 0.9968] | [+0.1104, +0.1893] beat the best single model |
| type:WSCP | WSCP of shape, margin, texture | 0.9692 | 0.9779 | [0.9621, 0.9905] | [+0.1009, +0.1767] beat the best single model |
| type:WRCP | WRCP of shape, margin, texture | 0.9684 | 0.9874 | [0.9748, 0.9968] | [+0.1104, +0.1893] beat the best single model |
| k2 | ARC of margin, texture | 0.9582 | 0.9495 | [0.9243, 0.9716] | [+0.0726, +0.1483] beat the best single model |
| k3 | WRCDS of shape, margin, texture | 0.9724 | 0.9874 | [0.9748, 0.9968] | [+0.1104, +0.1893] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| shape |  | 0.6567 | 0.6567 | 0.6688 | 0.6688 | yes | A | 99.6 |
| margin |  | 0.8200 | 0.8200 | 0.8233 | 0.8233 | yes | B | 41.6 |
| texture |  | 0.8232 | 0.8232 | 0.8423 | 0.8423 | yes | C | 42.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | shape, margin, texture | texture (ASC): 0.8391 | WRCDS of shape+margin+texture: 0.9861 | [+0.1172, +0.1995] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | margin, texture | 0.0806 | ARC | +0.1073 |
| AC | shape, texture | 0.0781 | ARC | +0.0883 |
| AB | shape, margin | 0.0229 | ARC | +0.0568 |

## Notes

- The data set was made for fusion: three weak and different descriptors of the same leaf, 16 leaves per species.
- The three files carry no leaf number, and the shape file lists the species in a different order from the other two, so a leaf's three descriptors are paired by their place inside its species (each file grouped by species, then position). If a file's order inside a species differs, the three views then describe three leaves of one species rather than one leaf; every leaf of a species carries the same label, so the labels are right either way, and each view's own model is unaffected (it is trained and tested on its own rows).
- Acer Campestre has 15 rows in the texture file and 16 in the others (the readme says 1,600 rows for each feature), so that species is left out: 99 species, 1,584 leaves.
- Three leaves per species fall in the test part, so accuracy moves in steps of about 0.003.
- The views: shape (64 inputs: a normalised contour signature), margin (64 inputs: a histogram of edge detail), texture (64 inputs: a histogram of the interior). On each view the best of the five models on the training part is kept.
- The three descriptors are 192 numbers of one leaf in one file, so they can simply be pooled, and one model given all of them does better (0.9937) than CFA over the three views (0.9874). Fusing views pays when the views cannot be pooled, as with different sites, sensors or laboratories, or a system that publishes only a score; it is not a way to beat a model that already sees everything.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

# TXT-09: Newsgroup topic (20 Newsgroups), one model per view (3 views)

Run 2026-12-16 17:19 (10.44 min). 18,846 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Lang K. (1995). NewsWeeder: learning to filter netnews. Machine Learning Proceedings 1995, 331-339

## What was done, in order

1. **Split.** The collection's own split by date: 11,314 earlier posts choose, 7,532 later posts test: 11,314 training items and 7,532 test items (613 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.0530; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = words, B = chars, C = surface. The best single model (words) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **words** (score form): training 0.6906, test **0.6309**.
- CFA's choice (chosen on training): **WRCDS of AB** (words, chars): training 0.7024, test **0.6391**.
- No skill on the test part (the training class shares): 0.0530.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0025, +0.0130]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6309 (words), best combination 0.6508 (WSCP of ABC).

On the test part, 9 of 24 combinations score better than the best single model, and 9 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 4 | 1 of 4 |
| Diversity strength | 1 of 4 | 1 of 4 |
| Performance | 3 of 4 | 1 of 4 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of words | 0.6906 | 0.6309 | [0.6206, 0.6425] | - |
| cfa | WRCDS of words, chars | 0.7024 | 0.6391 | [0.6282, 0.6503] | [+0.0025, +0.0130] beat the best single model |
| type:ASC | ASC of words, chars, surface | 0.7017 | 0.6318 | [0.6211, 0.6426] | [-0.0069, +0.0077] no gain shown |
| type:ARC | ARC of words, chars | 0.6976 | 0.6403 | [0.6292, 0.6516] | [+0.0023, +0.0155] beat the best single model |
| type:WSCDS | WSCDS of words, chars, surface | 0.6980 | 0.5990 | [0.5887, 0.6103] | [-0.0406, -0.0238] worse than the best single model |
| type:WRCDS | WRCDS of words, chars | 0.7024 | 0.6391 | [0.6282, 0.6503] | [+0.0025, +0.0130] beat the best single model |
| type:WSCP | WSCP of words, chars, surface | 0.7015 | 0.6508 | [0.6401, 0.6617] | [+0.0135, +0.0263] beat the best single model |
| type:WRCP | WRCP of words, chars | 0.6975 | 0.6381 | [0.6273, 0.6492] | [-0.0003, +0.0139] no gain shown |
| k2 | WRCDS of words, chars | 0.7024 | 0.6391 | [0.6282, 0.6503] | [+0.0025, +0.0130] beat the best single model |
| k3 | ASC of words, chars, surface | 0.7017 | 0.6318 | [0.6211, 0.6426] | [-0.0069, +0.0077] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| words |  | 0.6906 | 0.6906 | 0.6309 | 0.6309 | yes | A | 270.3 |
| chars |  | 0.6785 | 0.6785 | 0.6166 | 0.6166 | yes | B | 265.4 |
| surface |  | 0.1913 | 0.1913 | 0.1757 | 0.1757 | yes | C | 83.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | words, chars, surface | words (ASC): 0.6144 | WRCDS of words+chars: 0.6213 | [+0.0013, +0.0118] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | chars, surface | 0.5095 | WSCP | -0.0024 |
| AC | words, surface | 0.4852 | WSCP | +0.0023 |
| AB | words, chars | 0.0276 | WRCDS | +0.0082 |

## Notes

- Lang's paper introduced this collection but measures a different task (filtering one reader's interesting articles, reported as precision in the top 10%), not 20-way topic accuracy, so there is no number of his to beat: ours is the first predictive number here.
- Headers, signatures and quoted replies are removed. With them, the group name and the sender's address make the task nearly trivial and published accuracies are much higher; the harder version is used here, as scikit-learn's own documentation recommends.
- Both TF-IDF vocabularies and both latent spaces are fitted on the 11,314 training posts only and applied unchanged to the test posts, so nothing about the test part shapes the representation. This is why a project on text needs an official split: with random splits repeated eleven times the representation would have to be built once over all the posts, and the test posts would have helped to choose the vocabulary.
- A post with nothing left after the removal (a few hundred are only a quoted reply) becomes an all-zero row; they are kept, since dropping them would change the official test set.
- The views: words (300 inputs: word TF-IDF (60,000 words, English stop words removed) cut to 300 latent dimensions), chars (300 inputs: character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches spelling and morphology), surface (13 inputs: 13 surface statistics of the post (length, word lengths, share of capitals and digits, punctuation, lines, share of distinct words) with no vocabulary at all). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

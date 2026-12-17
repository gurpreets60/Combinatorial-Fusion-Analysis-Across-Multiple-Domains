# TXT-08: Emotion in tweets (CARER), one model per view (3 views)

Run 2026-12-16 16:27 (6.28 min). 20,000 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Saravia E., Liu H.-C.T., Huang Y.-H., Wu J., Chen Y.-S. (2018). CARER: contextualized affect representations for emotion recognition. EMNLP 2018, 3687-3697

## What was done, in order

1. **Split.** The collection's own split: its 16,000 training and 2,000 validation tweets choose, its 2,000 test tweets test: 18,000 training items and 2,000 test items (610 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3370; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = words, B = chars, C = surface. The best single model (chars) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **chars** (score form): training 0.7534, test **0.7540**.
- CFA's choice (chosen on training): **WSCDS of AB** (words, chars): training 0.7802, test **0.7830**.
- No skill on the test part (the training class shares): 0.3475.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0145, +0.0435]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7540 (chars), best combination 0.7830 (WSCDS of AB).

On the test part, 5 of 24 combinations score better than the best single model, and 5 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 2 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 2 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Saravia et al. 2018, CARER (their enriched patterns), accuracy -- on their own data, not this split | 0.81 |
| ... their best comparison model (a word-vector CNN), same data | 0.69 |
| ... DeepMoji and a character CNN, same data | 0.63 |
| Ours: best single, chosen on training (test part) | 0.7540 |
| Ours: CFA's choice, chosen on training (test part) | 0.7830 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of chars | 0.7534 | 0.7540 | [0.7325, 0.7725] | - |
| cfa | WSCDS of words, chars | 0.7802 | 0.7830 | [0.7645, 0.8010] | [+0.0145, +0.0435] beat the best single model |
| type:ASC | ASC of words, chars | 0.7788 | 0.7815 | [0.7625, 0.7995] | [+0.0130, +0.0420] beat the best single model |
| type:ARC | ARC of words, chars | 0.7367 | 0.7415 | [0.7215, 0.7605] | [-0.0285, +0.0035] no gain shown |
| type:WSCDS | WSCDS of words, chars | 0.7802 | 0.7830 | [0.7645, 0.8010] | [+0.0145, +0.0435] beat the best single model |
| type:WRCDS | WRCDS of words, chars | 0.7300 | 0.7350 | [0.7155, 0.7560] | [-0.0380, +0.0000] no gain shown |
| type:WSCP | WSCP of words, chars | 0.7799 | 0.7815 | [0.7630, 0.7995] | [+0.0125, +0.0415] beat the best single model |
| type:WRCP | WRCP of words, chars | 0.7300 | 0.7350 | [0.7155, 0.7560] | [-0.0380, +0.0000] no gain shown |
| k2 | WSCDS of words, chars | 0.7802 | 0.7830 | [0.7645, 0.8010] | [+0.0145, +0.0435] beat the best single model |
| k3 | WSCP of words, chars, surface | 0.7722 | 0.7690 | [0.7495, 0.7875] | [-0.0005, +0.0295] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| words |  | 0.6886 | 0.6886 | 0.6950 | 0.6950 | yes | A | 157.0 |
| chars |  | 0.7534 | 0.7534 | 0.7540 | 0.7540 | yes | B | 146.4 |
| surface |  | 0.3467 | 0.3467 | 0.3520 | 0.3520 | yes | C | 67.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | words, chars, surface | chars (ASC): 0.6849 | WSCDS of words+chars: 0.7081 | [+0.0022, +0.0433] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | chars, surface | 0.4720 | WSCP | -0.0040 |
| AC | words, surface | 0.4070 | WSCP | -0.0030 |
| AB | words, chars | 0.0845 | WSCDS | +0.0290 |

## Notes

- The paper's numbers are quoted for context only and are not a benchmark our test part can be set against: its Table 5 uses Ekman's six emotions (sadness, disgust, anger, joy, surprise, fear) over a collection of more than two million tweets, while this public set is 20,000 tweets with love in place of disgust. The comparison is between its models, not with ours.
- The labels come from the hashtags the writers chose, so they record how a person labelled their own tweet, not an outside judgement of it; the hashtag itself is not in the text.
- Both TF-IDF vocabularies and both latent spaces are fitted on the 18,000 choosing tweets only and applied unchanged to the 2,000 test tweets.
- Class sizes in the whole collection: joy 6,761, sadness 5,797, anger 2,709, fear 2,373, love 1,641, surprise 719. Surprise is the class every model finds hardest.
- The views: words (300 inputs: word TF-IDF cut to 300 latent dimensions), chars (300 inputs: character 3- to 5-gram TF-IDF cut to 300 latent dimensions), surface (10 inputs: ten surface statistics of the tweet (lengths, share of capitals, punctuation, first-person words, negations) with no vocabulary at all). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

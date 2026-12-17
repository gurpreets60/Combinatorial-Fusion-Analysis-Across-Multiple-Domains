# TXT-03: News topic (AG News), one model per view (4 views)

Run 2026-12-16 17:44 (14.27 min). 127,600 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Zhang X., Zhao J., LeCun Y. (2015). Character-level convolutional networks for text classification. NIPS 2015, 649-657 (arXiv:1509.01626), Table 4

## What was done, in order

1. **Split.** The collection's own split: 120,000 articles choose, 7,600 test (1,900 of each class): 120,000 training items and 7,600 test items (912 inputs).
2. **Score.** 4 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2500; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates and the best of the rest): A = words, B = ngrams, C = chars, D = surface. The best single model (words) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **words** (score form): training 0.9021, test **0.9003**.
- CFA's choice (chosen on training): **WSCP of ABCD** (words, ngrams, chars, surface): training 0.9121, test **0.9103**.
- No skill on the test part (the training class shares): 0.2500.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0058, +0.0141]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9003 (words), best combination 0.9105 (ASC of ABC).

On the test part, 29 of 66 combinations score better than the best single model, and 33 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 7 of 11 | 2 of 11 |
| Diversity strength | 4 of 11 | 4 of 11 |
| Performance | 10 of 11 | 2 of 11 |

## Beside the paper's numbers

| | Value |
|---|---|
| Zhang et al. 2015, word n-grams with TF-IDF (their best model on AG News), accuracy | 0.9236 |
| Zhang et al. 2015, word n-grams without TF-IDF | 0.9204 |
| Zhang et al. 2015, their best character network (large, lookup table) | 0.9145 |
| Zhang et al. 2015, large word2vec convolutional network | 0.9008 |
| Zhang et al. 2015, bag of words with TF-IDF | 0.8964 |
| Zhang et al. 2015, LSTM | 0.8606 |
| Zhang et al. 2015, large character convolutional network (the paper's own method) | 0.8718 |
| Ours: best single, chosen on training (test part) | 0.9003 |
| Ours: CFA's choice, chosen on training (test part) | 0.9103 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of words | 0.9021 | 0.9003 | [0.8938, 0.9068] | - |
| cfa | WSCP of words, ngrams, chars, surface | 0.9121 | 0.9103 | [0.9037, 0.9168] | [+0.0058, +0.0141] beat the best single model |
| type:ASC | ASC of words, ngrams, chars, surface | 0.9121 | 0.9100 | [0.9034, 0.9165] | [+0.0055, +0.0139] beat the best single model |
| type:ARC | ARC of words, ngrams, chars | 0.9058 | 0.9050 | [0.8986, 0.9118] | [+0.0004, +0.0091] beat the best single model |
| type:WSCDS | WSCDS of words, ngrams, chars | 0.9113 | 0.9103 | [0.9036, 0.9168] | [+0.0057, +0.0143] beat the best single model |
| type:WRCDS | WRCDS of words, ngrams, chars | 0.9081 | 0.9067 | [0.9003, 0.9136] | [+0.0022, +0.0107] beat the best single model |
| type:WSCP | WSCP of words, ngrams, chars, surface | 0.9121 | 0.9103 | [0.9037, 0.9168] | [+0.0058, +0.0141] beat the best single model |
| type:WRCP | WRCP of words, ngrams, chars | 0.9035 | 0.9036 | [0.8971, 0.9101] | [-0.0014, +0.0080] no gain shown |
| k2 | ASC of words, chars | 0.9101 | 0.9076 | [0.9013, 0.9141] | [+0.0032, +0.0112] beat the best single model |
| k3 | WSCP of words, ngrams, chars | 0.9114 | 0.9096 | [0.9032, 0.9162] | [+0.0054, +0.0134] beat the best single model |
| k4 | WSCP of words, ngrams, chars, surface | 0.9121 | 0.9103 | [0.9037, 0.9168] | [+0.0058, +0.0141] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| words |  | 0.9021 | 0.9021 | 0.9003 | 0.9003 | yes | A | 189.0 |
| ngrams |  | 0.8504 | 0.8504 | 0.8545 | 0.8545 | yes | B | 236.6 |
| chars |  | 0.8978 | 0.8978 | 0.8989 | 0.8989 | yes | C | 189.8 |
| surface |  | 0.5012 | 0.5012 | 0.5142 | 0.5142 | yes | D | 190.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | words, ngrams, chars, surface | words (ASC): 0.9002 | WSCP of words+ngrams+chars+surface: 0.9102 | [+0.0057, +0.0141] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | chars, surface | 0.5667 | WSCP | +0.0017 |
| AD | words, surface | 0.5645 | WSCP | +0.0009 |
| BD | ngrams, surface | 0.5011 | WSCP | +0.0062 |
| BC | ngrams, chars | 0.0895 | WSCP | +0.0016 |
| AB | words, ngrams | 0.0870 | WSCP | +0.0036 |
| AC | words, chars | 0.0040 | ASC | +0.0074 |

## Notes

- The paper's own character networks are beaten on AG News by a plain bag of word n-grams with TF-IDF (7.64% error against 8.55% for their best network and 12.82% for the large character network): on 120,000 short news items the classical representation wins, which is why the n-gram view is one of the four here.
- The paper reports test error; it is turned into accuracy above by subtracting from one, so that every number in this report reads the same way.
- All three vocabularies and all three latent spaces are fitted on the 120,000 choosing articles only and applied unchanged to the 7,600 test articles.
- Each item is the title and description joined, as in the paper; the HTML escapes the collection carries (&#39; and \\ for a line break) are left as they are, and the apostrophe count in the surface view picks some of them up.
- The views: words (300 inputs: word TF-IDF (English stop words removed) cut to 300 latent dimensions), ngrams (300 inputs: word pairs and triples (TF-IDF) cut to 300 latent dimensions -- the paper's best model is of this kind), chars (300 inputs: character 3- to 5-gram TF-IDF cut to 300 latent dimensions), surface (12 inputs: twelve surface statistics of the article (lengths, capitals, digits, brackets, currency and percent signs) with no vocabulary at all). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

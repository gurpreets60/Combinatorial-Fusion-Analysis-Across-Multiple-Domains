# TXT-07: Hate speech vs offensive language, one model per view (3 views)

Run 2026-12-16 19:39 (3.53 min). 24,783 rows. Measure: weighted F1 (each class by its share) (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Davidson T., Warmsley D., Macy M., Weber I. (2017). Automated hate speech detection and the problem of offensive language. ICWSM 2017, 512-515 (arXiv:1703.04009)

## What was done, in order

1. **Split.** One stratified 80/20 split fixed before the representations are built (19,826 tweets choose, 4,957 test), so the vocabulary never sees a test tweet: 19,826 training items and 4,957 test items (612 inputs).
2. **Score.** 3 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of weighted F1 (each class by its share): 0.6759; 3 of 3 models beat it. Cognitive diversity of the 3 pairs, sorted: the knee is at pair 1 of 3; 2 candidates; kept (the candidates and the best of the rest): A = words, B = chars, C = surface. The best single model (chars) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **chars** (score form): training 0.8874, test **0.8889**.
- CFA's choice (chosen on training): **WSCDS of AB** (words, chars): training 0.8939, test **0.8925**.
- No skill on the test part (the training class shares): 0.6757.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0009, +0.0082]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8889 (chars), best combination 0.8926 (ASC of AB).

On the test part, 3 of 24 combinations score better than the best single model, and 3 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 1 of 4 | 0 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Davidson et al. 2017, their logistic regression on TF-IDF, part-of-speech n-grams, readability and sentiment features, overall precision | 0.91 |
| ... overall recall | 0.9 |
| ... overall F1 | 0.9 |
| ... precision for the hate class alone | 0.44 |
| ... recall for the hate class alone | 0.61 |
| Ours: best single, chosen on training (test part) | 0.8889 |
| Ours: CFA's choice, chosen on training (test part) | 0.8925 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of chars | 0.8874 | 0.8889 | [0.8790, 0.8978] | - |
| cfa | WSCDS of words, chars | 0.8939 | 0.8925 | [0.8822, 0.9019] | [-0.0009, +0.0082] no gain shown |
| type:ASC | ASC of words, chars | 0.8938 | 0.8926 | [0.8824, 0.9021] | [-0.0008, +0.0083] no gain shown |
| type:ARC | ARC of words, chars | 0.8869 | 0.8854 | [0.8758, 0.8944] | [-0.0086, +0.0013] no gain shown |
| type:WSCDS | WSCDS of words, chars | 0.8939 | 0.8925 | [0.8822, 0.9019] | [-0.0009, +0.0082] no gain shown |
| type:WRCDS | WRCDS of words, chars | 0.8878 | 0.8884 | [0.8785, 0.8974] | [-0.0016, +0.0005] no gain shown |
| type:WSCP | WSCP of words, chars | 0.8938 | 0.8926 | [0.8824, 0.9021] | [-0.0008, +0.0083] no gain shown |
| type:WRCP | WRCP of words, chars | 0.8885 | 0.8873 | [0.8771, 0.8970] | [-0.0075, +0.0047] no gain shown |
| k2 | WSCDS of words, chars | 0.8939 | 0.8925 | [0.8822, 0.9019] | [-0.0009, +0.0082] no gain shown |
| k3 | WRCDS of words, chars, surface | 0.8810 | 0.8822 | [0.8718, 0.8921] | [-0.0110, -0.0028] worse than the best single model |

## Every model

Training = out-of-fold weighted F1 (each class by its share); test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| words |  | 0.8871 | 0.8871 | 0.8861 | 0.8861 | yes | A | 83.0 |
| chars |  | 0.8874 | 0.8874 | 0.8889 | 0.8889 | yes | B | 79.1 |
| surface |  | 0.7168 | 0.7168 | 0.7199 | 0.7199 | yes | C | 44.3 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | words, chars, surface | words (ASC): 0.6907 | ARC of words+chars: 0.6962 | [-0.0057, +0.0167] no gain shown |
| accuracy | words, chars, surface | chars (ASC): 0.9014 | WSCDS of words+chars: 0.9044 | [-0.0012, +0.0075] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | words, surface | 0.1861 | WRCDS | -0.0133 |
| BC | chars, surface | 0.1842 | WRCDS | -0.0147 |
| AB | words, chars | 0.0050 | WSCDS | +0.0036 |

## Notes

- The paper's numbers come from 5-fold cross-validation over all 24,802 of their labelled tweets (the public file has 24,783); ours come from one 80/20 split, so they are close but not the same set-up. Their overall F1 is the share-weighted F1 used here as the measure.
- Almost 40% of hate-speech tweets were misclassified by the paper's best model: its precision and recall for that class alone were 0.44 and 0.61 while the overall F1 was 0.90, because the offensive class is 77% of the data. Macro F1, which counts the three classes equally, is reported beside the weighted one for that reason.
- The split is drawn here rather than inside the project, so that both TF-IDF vocabularies and both latent spaces could be fitted on the 19,826 training tweets alone. A random split repeated eleven times would have required one representation built over all the tweets, which would have let the test tweets help choose the vocabulary.
- The tweets are quoted verbatim in the data, slurs included; nothing is censored or filtered here, since the character n-grams are precisely what carries the signal the paper is about.
- The views: words (300 inputs: word TF-IDF cut to 300 latent dimensions), chars (300 inputs: character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches the spellings used to get slurs past filters), surface (12 inputs: twelve surface statistics of the tweet (lengths, share of capitals, punctuation, hashtags, mentions, links) with no vocabulary at all). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

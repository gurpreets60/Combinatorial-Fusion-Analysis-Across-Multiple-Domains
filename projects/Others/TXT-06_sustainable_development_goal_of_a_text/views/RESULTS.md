# TXT-06: Sustainable Development Goal of a text, one model per view (4 views)

Run 2026-12-16 17:03 (14.15 min). 17,852 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: OSDG, UNDP IICPSD SDG AI Lab, PPMI (2021). OSDG Community Dataset (OSDG-CD), Zenodo, 10.5281/zenodo.5550238. The lab's own CFA work on this problem: Hsu D.F., LaFleur M.T., Orazbek I. (2022). Improving SDG classification precision using combinatorial fusion. Sensors 22, 1067; Xu J., LaFleur M.L., Schweikert C., Hsu D.F. (2025). Enhancing SDG-text classification with combinatorial fusion analysis and generative AI. IEEE PICom 2025

## What was done, in order

1. **Split.** One stratified 80/20 split fixed before the representations are built, so no vocabulary sees a test paragraph: 14,281 training items and 3,571 test items (912 inputs).
2. **Score.** 4 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1372; 4 of 4 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 4 of 6; 4 candidates; kept (the candidates and the best of the rest): A = words, B = ngrams, C = chars, D = surface. The best single model (words) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **words** (score form): training 0.8547, test **0.8561**.
- CFA's choice (chosen on training): **WSCP of ABC** (words, ngrams, chars): training 0.8705, test **0.8729**.
- No skill on the test part (the training class shares): 0.1372.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0092, +0.0244]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8561 (words), best combination 0.8729 (WSCP of ABC).

On the test part, 22 of 66 combinations score better than the best single model, and 25 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 6 of 11 | 1 of 11 |
| Diversity strength | 5 of 11 | 1 of 11 |
| Performance | 8 of 11 | 1 of 11 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of words | 0.8547 | 0.8561 | [0.8443, 0.8670] | - |
| cfa | WSCP of words, ngrams, chars | 0.8705 | 0.8729 | [0.8619, 0.8838] | [+0.0092, +0.0244] beat the best single model |
| type:ASC | ASC of words, chars | 0.8698 | 0.8715 | [0.8608, 0.8827] | [+0.0084, +0.0224] beat the best single model |
| type:ARC | ARC of words, chars | 0.8637 | 0.8608 | [0.8488, 0.8723] | [-0.0022, +0.0115] no gain shown |
| type:WSCDS | WSCDS of words, chars | 0.8700 | 0.8709 | [0.8605, 0.8824] | [+0.0078, +0.0216] beat the best single model |
| type:WRCDS | WRCDS of words, chars | 0.8617 | 0.8583 | [0.8468, 0.8703] | [-0.0059, +0.0104] no gain shown |
| type:WSCP | WSCP of words, ngrams, chars | 0.8705 | 0.8729 | [0.8619, 0.8838] | [+0.0092, +0.0244] beat the best single model |
| type:WRCP | WRCP of words, chars | 0.8617 | 0.8583 | [0.8468, 0.8703] | [-0.0059, +0.0104] no gain shown |
| k2 | WSCDS of words, chars | 0.8700 | 0.8709 | [0.8605, 0.8824] | [+0.0078, +0.0216] beat the best single model |
| k3 | WSCP of words, ngrams, chars | 0.8705 | 0.8729 | [0.8619, 0.8838] | [+0.0092, +0.0244] beat the best single model |
| k4 | WSCP of words, ngrams, chars, surface | 0.8700 | 0.8723 | [0.8614, 0.8827] | [+0.0087, +0.0238] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| words |  | 0.8547 | 0.8547 | 0.8561 | 0.8561 | yes | A | 228.7 |
| ngrams |  | 0.7128 | 0.7128 | 0.7247 | 0.7247 | yes | B | 251.7 |
| chars |  | 0.8499 | 0.8499 | 0.8524 | 0.8524 | yes | C | 225.4 |
| surface |  | 0.1773 | 0.1773 | 0.1803 | 0.1803 | yes | D | 133.9 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | words, ngrams, chars, surface | words (ASC): 0.8018 | WSCP of words+chars+surface: 0.8246 | [+0.0125, +0.0332] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | words, surface | 0.7355 | WSCP | -0.0006 |
| CD | chars, surface | 0.7278 | WSCP | -0.0011 |
| BD | ngrams, surface | 0.6165 | WSCP | -0.0011 |
| AB | words, ngrams | 0.2106 | WSCP | +0.0048 |
| BC | ngrams, chars | 0.1971 | WSCP | +0.0045 |
| AC | words, chars | 0.0145 | WSCDS | +0.0148 |

## Notes

- The lab's own CFA papers are on this problem but not on this measure, so no number of theirs is quoted as a benchmark. The 2022 Sensors paper reports precision at k (k = 1, 3, 5, 8) for ranking documents under each goal, not accuracy over the goals; the 2025 PICom paper's abstract states 96.73%, but it is behind a paywall, so which goals, which split and which models that refers to could not be checked. Both are recorded here so the comparison can be made when the set-up is known.
- Of the 32,120 rows in the file, 17,852 are kept by the collection's own acceptance rule (agreement above 0.5 and more positive than negative votes). Each kept paragraph is counted as being about the goal it was shown with.
- The goals are very unevenly represented, so macro F1, which counts every goal the same, is reported beside accuracy. SDG 17 (partnerships) is not in the collection, which is why there are 16 classes and not 17.
- All three vocabularies and all three latent spaces are fitted on the training paragraphs only.
- The views: words (300 inputs: word TF-IDF (English stop words removed) cut to 300 latent dimensions), ngrams (300 inputs: word pairs and triples (TF-IDF) cut to 300 latent dimensions), chars (300 inputs: character 3- to 5-gram TF-IDF cut to 300 latent dimensions), surface (12 inputs: twelve surface statistics of the paragraph (lengths, digits, capitals, punctuation) with no vocabulary at all). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

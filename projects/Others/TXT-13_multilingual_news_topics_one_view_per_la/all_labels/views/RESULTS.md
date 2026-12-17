# TXT-13: Reuters news topic in five languages, plenty of labels, one model per view (5 views)

Run 2026-12-16 19:34 (10.91 min). 18,758 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Amini M.R., Usunier N., Goutte C. (2009). Learning from multiple partially observed views - an application to multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36

## What was done, in order

1. **Split.** A stratified split: 15,006 stories choose, 3,752 test: 15,006 training items and 3,752 test items (1500 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2720; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 4 of 10; 5 candidates; kept (the candidates and the best of the rest): A = EN, B = FR, C = GR, D = IT, E = SP. The best single model (EN) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **EN** (score form): training 0.8792, test **0.8777**.
- CFA's choice (chosen on training): **WSCDS of ACD** (EN, GR, IT): training 0.8883, test **0.8811**.
- No skill on the test part (the training class shares): 0.2721.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0016, +0.0083]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8777 (EN), best combination 0.8841 (WSCP of ABC).

On the test part, 43 of 156 combinations score better than the best single model, and 99 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 12 of 26 | 1 of 26 |
| Diversity strength | 15 of 26 | 1 of 26 |
| Performance | 13 of 26 | 1 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of EN | 0.8792 | 0.8777 | [0.8670, 0.8878] | - |
| cfa | WSCDS of EN, GR, IT | 0.8883 | 0.8811 | [0.8710, 0.8921] | [-0.0016, +0.0083] no gain shown |
| type:ASC | ASC of EN, GR, IT, SP | 0.8878 | 0.8777 | [0.8667, 0.8886] | [-0.0064, +0.0061] no gain shown |
| type:ARC | ARC of EN, FR, GR, IT | 0.8844 | 0.8718 | [0.8609, 0.8827] | [-0.0133, +0.0008] no gain shown |
| type:WSCDS | WSCDS of EN, GR, IT | 0.8883 | 0.8811 | [0.8710, 0.8921] | [-0.0016, +0.0083] no gain shown |
| type:WRCDS | WRCDS of EN, FR, GR, IT, SP | 0.8839 | 0.8745 | [0.8638, 0.8851] | [-0.0096, +0.0037] no gain shown |
| type:WSCP | WSCP of EN, GR, IT | 0.8880 | 0.8809 | [0.8707, 0.8910] | [-0.0027, +0.0093] no gain shown |
| type:WRCP | WRCP of EN, FR, GR, IT, SP | 0.8846 | 0.8763 | [0.8659, 0.8873] | [-0.0075, +0.0056] no gain shown |
| k2 | WSCDS of EN, IT | 0.8851 | 0.8793 | [0.8683, 0.8902] | [-0.0035, +0.0061] no gain shown |
| k3 | WSCDS of EN, GR, IT | 0.8883 | 0.8811 | [0.8710, 0.8921] | [-0.0016, +0.0083] no gain shown |
| k4 | WSCDS of EN, FR, GR, IT | 0.8878 | 0.8801 | [0.8697, 0.8907] | [-0.0032, +0.0077] no gain shown |
| k5 | WSCP of EN, FR, GR, IT, SP | 0.8876 | 0.8798 | [0.8691, 0.8902] | [-0.0040, +0.0085] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| EN |  | 0.8792 | 0.8792 | 0.8777 | 0.8777 | yes | A | 131.0 |
| FR |  | 0.8686 | 0.8686 | 0.8657 | 0.8657 | yes | B | 126.5 |
| GR |  | 0.8594 | 0.8594 | 0.8545 | 0.8545 | yes | C | 127.7 |
| IT |  | 0.8606 | 0.8606 | 0.8497 | 0.8497 | yes | D | 130.7 |
| SP |  | 0.8633 | 0.8633 | 0.8507 | 0.8507 | yes | E | 126.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | EN, FR, GR, IT, SP | EN (ASC): 0.8602 | WSCDS of EN+GR+IT: 0.8628 | [-0.0032, +0.0084] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AD | EN, IT | 0.0817 | WSCDS | +0.0016 |
| AC | EN, GR | 0.0744 | WSCDS | +0.0032 |
| AE | EN, SP | 0.0515 | ASC | +0.0019 |
| BD | FR, IT | 0.0423 | WSCP | +0.0032 |
| AB | EN, FR | 0.0399 | WSCP | +0.0019 |
| BC | FR, GR | 0.0357 | WSCP | +0.0077 |
| DE | IT, SP | 0.0307 | ASC | +0.0123 |
| CE | GR, SP | 0.0242 | WSCP | +0.0120 |
| BE | FR, SP | 0.0119 | WSCP | +0.0027 |
| CD | GR, IT | 0.0084 | WSCDS | +0.0133 |

## Notes

- 18,758 stories written in English, each indexed in five languages after machine translation; the topics are C15 (5,102), CCAT (4,331), E21 (1,234), ECAT (2,055), GCAT (4,829), M11 (1,207).
- Each language's own vocabulary is reduced to a latent space fitted on the training stories only, so the test stories shape neither the vocabulary nor the space.
- The paper's own numbers are not a benchmark for this project: it classifies one topic against the rest, with ten labelled stories per view, and reports accuracies from 0.559 (one language) to 0.860 (majority voting over the five). Its finding is about when the views help: 'when there are enough labeled examples (around 500 for these 3 classes), the artificial views do not provide any additional useful information over the original-language examples'. That is why this project is run twice.
- The translated views are not independent information in the usual sense: they are the same story seen through a translation system. What differs between them is the indexing and the vocabulary of each language.
- This run has the usual training part, the regime in which the paper reports that the translated views add nothing.
- The views: EN (300 inputs: English, as written), FR (300 inputs: French translation), GR (300 inputs: German translation), IT (300 inputs: Italian translation), SP (300 inputs: Spanish translation). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

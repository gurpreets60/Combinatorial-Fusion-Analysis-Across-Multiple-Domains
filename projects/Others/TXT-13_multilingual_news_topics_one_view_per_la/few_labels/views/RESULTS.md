# TXT-13: Reuters news topic in five languages, 500 labels, one model per view (5 views)

Run 2026-12-16 19:35 (0.88 min). 18,758 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Amini M.R., Usunier N., Goutte C. (2009). Learning from multiple partially observed views - an application to multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36

## What was done, in order

1. **Split.** A stratified split with few labels: 500 stories choose, 18,258 test: 500 training items and 18,258 test items (500 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2720; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates and the best of the rest): A = EN, B = FR, C = GR, D = IT, E = SP. The best single model (GR) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **GR** (score form): training 0.7480, test **0.7247**.
- CFA's choice (chosen on training): **ASC of ABCE** (EN, FR, GR, SP): training 0.7740, test **0.7607**.
- No skill on the test part (the training class shares): 0.2720.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0312, +0.0409]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7649 (EN), best combination 0.7746 (WSCDS of AC).

On the test part, 112 of 156 combinations score better than the best single model, and 59 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 22 of 26 | 16 of 26 |
| Diversity strength | 11 of 26 | 23 of 26 |
| Performance | 22 of 26 | 18 of 26 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of GR | 0.7480 | 0.7247 | [0.7186, 0.7309] | - |
| cfa | ASC of EN, FR, GR, SP | 0.7740 | 0.7607 | [0.7546, 0.7671] | [+0.0312, +0.0409] beat the best single model |
| type:ASC | ASC of EN, FR, GR, SP | 0.7740 | 0.7607 | [0.7546, 0.7671] | [+0.0312, +0.0409] beat the best single model |
| type:ARC | ARC of EN, GR, SP | 0.7720 | 0.7397 | [0.7336, 0.7461] | [+0.0096, +0.0202] beat the best single model |
| type:WSCDS | WSCDS of EN, FR, GR, IT | 0.7620 | 0.7686 | [0.7627, 0.7744] | [+0.0392, +0.0489] beat the best single model |
| type:WRCDS | WRCDS of EN, GR, SP | 0.7720 | 0.7576 | [0.7519, 0.7642] | [+0.0284, +0.0377] beat the best single model |
| type:WSCP | WSCP of EN, FR, GR, SP | 0.7720 | 0.7608 | [0.7551, 0.7669] | [+0.0313, +0.0410] beat the best single model |
| type:WRCP | WRCP of EN, GR, IT, SP | 0.7740 | 0.7476 | [0.7416, 0.7534] | [+0.0172, +0.0285] beat the best single model |
| k2 | WRCDS of GR, IT | 0.7660 | 0.7352 | [0.7290, 0.7415] | [+0.0073, +0.0141] beat the best single model |
| k3 | ARC of EN, GR, SP | 0.7720 | 0.7397 | [0.7336, 0.7461] | [+0.0096, +0.0202] beat the best single model |
| k4 | ASC of EN, FR, GR, SP | 0.7740 | 0.7607 | [0.7546, 0.7671] | [+0.0312, +0.0409] beat the best single model |
| k5 | ARC of EN, FR, GR, IT, SP | 0.7680 | 0.7530 | [0.7468, 0.7590] | [+0.0232, +0.0337] beat the best single model |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| EN |  | 0.7140 | 0.7140 | 0.7649 | 0.7649 | yes | A | 9.6 |
| FR |  | 0.7160 | 0.7160 | 0.7198 | 0.7198 | yes | B | 9.9 |
| GR |  | 0.7480 | 0.7480 | 0.7247 | 0.7247 | yes | C | 9.9 |
| IT |  | 0.6960 | 0.6960 | 0.7064 | 0.7064 | yes | D | 10.0 |
| SP |  | 0.7080 | 0.7080 | 0.6066 | 0.6066 | yes | E | 10.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | EN, FR, GR, IT, SP | GR (ASC): 0.6748 | WRCDS of EN+GR+SP: 0.7165 | [+0.0358, +0.0476] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DE | IT, SP | 0.2823 | WRCP | -0.0110 |
| AE | EN, SP | 0.2652 | WRCP | -0.0885 |
| CE | GR, SP | 0.2541 | WRCDS | -0.0059 |
| BE | FR, SP | 0.2258 | ARC | -0.0883 |
| BD | FR, IT | 0.0786 | ARC | -0.0088 |
| AD | EN, IT | 0.0677 | WSCP | -0.0006 |
| CD | GR, IT | 0.0578 | WRCDS | +0.0105 |
| AB | EN, FR | 0.0443 | ASC | +0.0021 |
| BC | FR, GR | 0.0341 | WSCP | +0.0176 |
| AC | EN, GR | 0.0226 | WRCDS | -0.0190 |

## Notes

- 18,758 stories written in English, each indexed in five languages after machine translation; the topics are C15 (5,102), CCAT (4,331), E21 (1,234), ECAT (2,055), GCAT (4,829), M11 (1,207).
- Each language's own vocabulary is reduced to a latent space fitted on the training stories only, so the test stories shape neither the vocabulary nor the space.
- The paper's own numbers are not a benchmark for this project: it classifies one topic against the rest, with ten labelled stories per view, and reports accuracies from 0.559 (one language) to 0.860 (majority voting over the five). Its finding is about when the views help: 'when there are enough labeled examples (around 500 for these 3 classes), the artificial views do not provide any additional useful information over the original-language examples'. That is why this project is run twice.
- The translated views are not independent information in the usual sense: they are the same story seen through a translation system. What differs between them is the indexing and the vocabulary of each language.
- This run keeps only 500 labelled stories, the number at which the paper says the views stop helping, so it sits at the crossover the paper describes.
- The views: EN (100 inputs: English, as written), FR (100 inputs: French translation), GR (100 inputs: German translation), IT (100 inputs: Italian translation), SP (100 inputs: Spanish translation). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

# TXT-04: Truthfulness of political statements (LIAR), one model per view (5 views)

Run 2026-12-16 16:40 (7.97 min). 12,836 rows. Measure: accuracy (higher is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Wang W.Y. (2017). "Liar, liar pants on fire": a new benchmark dataset for fake news detection. ACL 2017, 422-426, Table 2

## What was done, in order

1. **Split.** The collection's own split: 10,269 training and 1,284 validation statements choose, 1,283 test statements test: 11,553 training items and 1,283 test items (503 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.2052; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 8 of 10; 5 candidates; kept (the candidates and the best of the rest): A = statement, B = speaker, C = history, D = subjects, E = venue. The best single model (history) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **history** (score form): training 0.6440, test **0.6524**.
- CFA's choice (chosen on training): **WSCP of BCD** (speaker, history, subjects): training 0.6500, test **0.6648**.
- No skill on the test part (the training class shares): 0.2081.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0023, +0.0257]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6524 (history), best combination 0.6711 (WSCDS of ABCD).

On the test part, 45 of 156 combinations score better than the best single model, and 89 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 15 of 26 | 0 of 26 |
| Diversity strength | 15 of 26 | 0 of 26 |
| Performance | 15 of 26 | 0 of 26 |

## Beside the paper's numbers

| | Value |
|---|---|
| Wang 2017, hybrid CNN on text and all meta-data (the paper's best), test accuracy | 0.274 |
| Wang 2017, CNN on the text alone (best text-only model) | 0.27 |
| Wang 2017, hybrid CNN on text and job title | 0.258 |
| Wang 2017, SVM on the text | 0.255 |
| Wang 2017, logistic regression on the text | 0.247 |
| Wang 2017, bi-directional LSTM on the text | 0.233 |
| Wang 2017, always answering the commonest grade | 0.208 |
| Ours: best single, chosen on training (test part) | 0.6524 |
| Ours: CFA's choice, chosen on training (test part) | 0.6648 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of history | 0.6440 | 0.6524 | [0.6251, 0.6781] | - |
| cfa | WSCP of speaker, history, subjects | 0.6500 | 0.6648 | [0.6376, 0.6890] | [-0.0023, +0.0257] no gain shown |
| type:ASC | ASC of speaker, history | 0.6479 | 0.6602 | [0.6337, 0.6859] | [-0.0086, +0.0257] no gain shown |
| type:ARC | ARC of speaker, history | 0.4210 | 0.4193 | [0.3920, 0.4458] | [-0.2627, -0.2065] worse than the best single model |
| type:WSCDS | WSCDS of speaker, history | 0.6493 | 0.6641 | [0.6376, 0.6890] | [-0.0016, +0.0257] no gain shown |
| type:WRCDS | WRCDS of statement, history | 0.4704 | 0.4926 | [0.4638, 0.5191] | [-0.1855, -0.1356] worse than the best single model |
| type:WSCP | WSCP of speaker, history, subjects | 0.6500 | 0.6648 | [0.6376, 0.6890] | [-0.0023, +0.0257] no gain shown |
| type:WRCP | WRCP of speaker, history | 0.3188 | 0.2954 | [0.2712, 0.3203] | [-0.3866, -0.3242] worse than the best single model |
| k2 | WSCDS of speaker, history | 0.6493 | 0.6641 | [0.6376, 0.6890] | [-0.0016, +0.0257] no gain shown |
| k3 | WSCP of speaker, history, subjects | 0.6500 | 0.6648 | [0.6376, 0.6890] | [-0.0023, +0.0257] no gain shown |
| k4 | WSCP of speaker, history, subjects, venue | 0.6483 | 0.6648 | [0.6376, 0.6890] | [-0.0023, +0.0273] no gain shown |
| k5 | WSCP of statement, speaker, history, subjects, venue | 0.6409 | 0.6656 | [0.6391, 0.6913] | [-0.0031, +0.0281] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| statement |  | 0.2486 | 0.2486 | 0.2455 | 0.2455 | yes | A | 167.3 |
| speaker |  | 0.2414 | 0.2414 | 0.2338 | 0.2338 | yes | B | 80.7 |
| history |  | 0.6440 | 0.6440 | 0.6524 | 0.6524 | yes | C | 73.6 |
| subjects |  | 0.2174 | 0.2174 | 0.2299 | 0.2299 | yes | D | 71.0 |
| venue |  | 0.2059 | 0.2059 | 0.2159 | 0.2159 | yes | E | 82.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | statement, speaker, history, subjects, venue | history (ASC): 0.6586 | WSCP of speaker+history+subjects: 0.6691 | [-0.0020, +0.0225] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AE | statement, venue | 0.6013 | ASC | +0.0062 |
| CE | history, venue | 0.5575 | WSCP | +0.0039 |
| AD | statement, subjects | 0.5427 | WSCDS | -0.0031 |
| CD | history, subjects | 0.5099 | ASC | +0.0133 |
| AB | statement, speaker | 0.5081 | ASC | +0.0055 |
| BC | speaker, history | 0.4693 | WSCDS | +0.0117 |
| AC | statement, history | 0.4014 | WSCP | +0.0094 |
| BE | speaker, venue | 0.1086 | ASC | +0.0062 |
| DE | subjects, venue | 0.0679 | WSCP | +0.0086 |
| BD | speaker, subjects | 0.0669 | WSCP | +0.0109 |

## Notes

- Every published model on this collection sits between 0.21 and 0.28, so the task is close to the floor: six grades of a short sentence, with no evidence beyond who said it. The paper's gain from adding meta-data to the text is +0.004 (0.270 to 0.274), which is the margin a combination has to improve on.
- The credit-history counts in the file include the statement's own grading, which would hand the answer to any model that reads them. One is subtracted from the matching count here, so the history view holds only the speaker's earlier record. Note that the counts cover five of the six grades: PolitiFact's 'true' has no column, so a speaker's true statements are visible only as the gap between the total and the other grades.
- The statement's own TF-IDF vocabulary and latent space are fitted on the 11,553 choosing statements only.
- The views are the paper's own division of the evidence: text, speaker, record, subject and venue. The pooled design gives the five models all of it at once, which is the usual way to use meta-data.
- The views: statement (300 inputs: the words of the statement: TF-IDF of words and word pairs cut to 300 latent dimensions), speaker (4 inputs: who said it: speaker, job title, state and party as categories), history (11 inputs: the speaker's record: how many of their earlier statements fell in each grade, as counts and shares, with this statement's own grade removed), subjects (125 inputs: the subject tags PolitiFact attached), venue (63 inputs: where it was said). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

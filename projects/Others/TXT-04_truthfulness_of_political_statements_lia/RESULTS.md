# TXT-04: Truthfulness of political statements (LIAR), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Truthfulness of political statements (LIAR), all inputs pooled (five models) | 12,836 | accuracy | 6 of 10 | XGBoost 0.4716 | WSCP of xgb+mlp 0.4692 | [-0.0171, +0.0125] | no gain shown | one split only |
| [views](views/RESULTS.md) Truthfulness of political statements (LIAR), one model per view (5 views) | 12,836 | accuracy | 8 of 10 | history 0.6524 | WSCP of speaker+history+subjects 0.6648 | [-0.0023, +0.0257] | no gain shown | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 503 inputs, chosen on the training part): XGBoost, accuracy 0.4716 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.4692 | -0.0023 [-0.0171, +0.0125] | no gain shown |
| Best single view model (history) | 0.6524 | +0.1808 [+0.1504, +0.2097] | beat the best single model |
| CFA over the views | 0.6648 | +0.1933 [+0.1637, +0.2214] | beat the best single model |

Model kept per view on the main split: the words of the statement: TF-IDF of words and word pairs cut to 300 latent dimensions: svm, who said it: speaker, job title, state and party as categories: lr, the speaker's record: how many of their earlier statements fell in each grade, as counts and shares, with this statement's own grade removed: xgb, the subject tags PolitiFact attached: mlp, where it was said: lr.

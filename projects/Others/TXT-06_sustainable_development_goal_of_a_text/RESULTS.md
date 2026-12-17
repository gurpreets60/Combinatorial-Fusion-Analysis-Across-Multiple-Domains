# TXT-06: Sustainable Development Goal of a text, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Sustainable Development Goal of a text, all inputs pooled (five models) | 17,852 | accuracy | 7 of 10 | XGBoost 0.8521 | WSCP of xgb+mlp 0.8720 | [+0.0137, +0.0260] | beat the best single model | one split only |
| [views](views/RESULTS.md) Sustainable Development Goal of a text, one model per view (4 views) | 17,852 | accuracy | 4 of 6 | words 0.8561 | WSCP of words+ngrams+chars 0.8729 | [+0.0092, +0.0244] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 912 inputs, chosen on the training part): XGBoost, accuracy 0.8521 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8720 | +0.0199 [+0.0137, +0.0260] | beat the best single model |
| Best single view model (words) | 0.8561 | +0.0039 [-0.0050, +0.0134] | no gain shown |
| CFA over the views | 0.8729 | +0.0207 [+0.0123, +0.0294] | beat the best single model |

Model kept per view on the main split: word TF-IDF (English stop words removed) cut to 300 latent dimensions: mlp, word pairs and triples (TF-IDF) cut to 300 latent dimensions: mlp, character 3- to 5-gram TF-IDF cut to 300 latent dimensions: mlp, twelve surface statistics of the paragraph (lengths, digits, capitals, punctuation) with no vocabulary at all: mlp.

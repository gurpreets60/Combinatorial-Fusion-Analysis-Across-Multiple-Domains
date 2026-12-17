# TXT-07: Hate speech vs offensive language, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Hate speech vs offensive language, all inputs pooled (five models) | 24,783 | weighted F1 (each class by its share) | 4 of 10 | logistic regression 0.8910 | WSCDS of lr+mlp 0.8891 | [-0.0061, +0.0023] | no gain shown | one split only |
| [views](views/RESULTS.md) Hate speech vs offensive language, one model per view (3 views) | 24,783 | weighted F1 (each class by its share) | 1 of 3 | chars 0.8889 | WSCDS of words+chars 0.8925 | [-0.0009, +0.0082] | no gain shown | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 612 inputs, chosen on the training part): logistic regression, weighted F1 (each class by its share) 0.8910 on the main split's test part.

| Main split | weighted F1 (each class by its share) | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8891 | -0.0020 [-0.0061, +0.0023] | no gain shown |
| Best single view model (chars) | 0.8889 | -0.0022 [-0.0085, +0.0039] | no gain shown |
| CFA over the views | 0.8925 | +0.0014 [-0.0033, +0.0069] | no gain shown |

Model kept per view on the main split: word TF-IDF cut to 300 latent dimensions: lr, character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches the spellings used to get slurs past filters: lr, twelve surface statistics of the tweet (lengths, share of capitals, punctuation, hashtags, mentions, links) with no vocabulary at all: xgb.

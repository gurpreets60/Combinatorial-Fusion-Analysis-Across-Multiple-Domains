# TXT-08: Emotion in tweets (CARER), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Emotion in tweets (CARER), all inputs pooled (five models) | 20,000 | accuracy | 5 of 10 | neural network (MLP) 0.7905 | WSCDS of lr+knn+mlp 0.7965 | [-0.0040, +0.0150] | no gain shown | one split only |
| [views](views/RESULTS.md) Emotion in tweets (CARER), one model per view (3 views) | 20,000 | accuracy | 1 of 3 | chars 0.7540 | WSCDS of words+chars 0.7830 | [+0.0145, +0.0435] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 610 inputs, chosen on the training part): neural network (MLP), accuracy 0.7905 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.7965 | +0.0060 [-0.0040, +0.0150] | no gain shown |
| Best single view model (chars) | 0.7540 | -0.0365 [-0.0530, -0.0195] | worse than the best single model |
| CFA over the views | 0.7830 | -0.0075 [-0.0215, +0.0070] | no gain shown |

Model kept per view on the main split: word TF-IDF cut to 300 latent dimensions: mlp, character 3- to 5-gram TF-IDF cut to 300 latent dimensions: mlp, ten surface statistics of the tweet (lengths, share of capitals, punctuation, first-person words, negations) with no vocabulary at all: mlp.

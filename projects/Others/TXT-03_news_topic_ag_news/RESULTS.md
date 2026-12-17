# TXT-03: News topic (AG News), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) News topic (AG News), all inputs pooled (five models) | 127,600 | accuracy | 5 of 10 | neural network (MLP) 0.9061 | WSCP of knn+xgb+mlp 0.9125 | [+0.0029, +0.0101] | beat the best single model | one split only |
| [views](views/RESULTS.md) News topic (AG News), one model per view (4 views) | 127,600 | accuracy | 4 of 6 | words 0.9003 | WSCP of words+ngrams+chars+surface 0.9103 | [+0.0058, +0.0141] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 912 inputs, chosen on the training part): neural network (MLP), accuracy 0.9061 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9125 | +0.0064 [+0.0029, +0.0101] | beat the best single model |
| Best single view model (words) | 0.9003 | -0.0058 [-0.0111, -0.0001] | worse than the best single model |
| CFA over the views | 0.9103 | +0.0042 [-0.0005, +0.0091] | no gain shown |

Model kept per view on the main split: word TF-IDF (English stop words removed) cut to 300 latent dimensions: mlp, word pairs and triples (TF-IDF) cut to 300 latent dimensions -- the paper's best model is of this kind: mlp, character 3- to 5-gram TF-IDF cut to 300 latent dimensions: mlp, twelve surface statistics of the article (lengths, capitals, digits, brackets, currency and percent signs) with no vocabulary at all: mlp.

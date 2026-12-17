# TXT-09: Newsgroup topic (20 Newsgroups), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Newsgroup topic (20 Newsgroups), all inputs pooled (five models) | 18,846 | accuracy | 5 of 10 | SVM (RBF kernel) 0.6364 | ASC of knn+svm+xgb+mlp 0.6680 | [+0.0247, +0.0388] | beat the best single model | one split only |
| [views](views/RESULTS.md) Newsgroup topic (20 Newsgroups), one model per view (3 views) | 18,846 | accuracy | 1 of 3 | words 0.6309 | WRCDS of words+chars 0.6391 | [+0.0025, +0.0130] | beat the best single model | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 613 inputs, chosen on the training part): SVM (RBF kernel), accuracy 0.6364 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.6680 | +0.0316 [+0.0247, +0.0388] | beat the best single model |
| Best single view model (words) | 0.6309 | -0.0054 [-0.0122, +0.0016] | no gain shown |
| CFA over the views | 0.6391 | +0.0028 [-0.0035, +0.0086] | no gain shown |

Model kept per view on the main split: word TF-IDF (60,000 words, English stop words removed) cut to 300 latent dimensions: svm, character 3- to 5-gram TF-IDF cut to 300 latent dimensions, which catches spelling and morphology: svm, 13 surface statistics of the post (length, word lengths, share of capitals and digits, punctuation, lines, share of distinct words) with no vocabulary at all: mlp.

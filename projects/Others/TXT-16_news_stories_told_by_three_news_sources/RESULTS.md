# TXT-16: Topic of a news story from three newsrooms' words (3-Sources), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Topic of a news story from three newsrooms' words (3-Sources), all inputs pooled (five models) | 169 | accuracy | 2 of 10 | neural network (MLP) 0.9412 | WSCDS of knn+mlp 0.9412 | [+0.0000, +0.0000] | no gain shown | 2 of 11 |
| [views](views/RESULTS.md) Topic of a news story from three newsrooms' words (3-Sources), one model per view (3 views) | 169 | accuracy | 2 of 3 | BBC 0.9412 | WRCDS of BBC+Reuters+The Guardian 0.9412 | [+0.0000, +0.0000] | no gain shown | 5 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 10259 inputs, chosen on the training part): neural network (MLP), accuracy 0.9412 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown |
| Best single view model (BBC) | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown |
| CFA over the views | 0.9412 | +0.0000 [+0.0000, +0.0000] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0080, ahead in 2 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -0.52, p = 0.618: no gain shown.

Model kept per view on the main split: BBC: mlp, Reuters: mlp, The Guardian: mlp.

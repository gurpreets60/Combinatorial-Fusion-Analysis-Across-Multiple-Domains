# BIO-16: Plant species from three leaf descriptors (99 species), pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Plant species from three leaf descriptors (99 species), all inputs pooled (five models) | 1,584 | accuracy | 1 of 10 | logistic regression 0.9937 | ASC of svm+mlp 0.9874 | [-0.0158, +0.0000] | no gain shown | 1 of 11 |
| [views](views/RESULTS.md) Plant species from three leaf descriptors (99 species), one model per view (3 views) | 1,584 | accuracy | 1 of 3 | texture 0.8423 | WRCDS of shape+margin+texture 0.9874 | [+0.1104, +0.1893] | beat the best single model | 11 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 192 inputs, chosen on the training part): logistic regression, accuracy 0.9937 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9874 | -0.0063 [-0.0158, +0.0000] | no gain shown |
| Best single view model (texture) | 0.8423 | -0.1514 [-0.1956, -0.1167] | worse than the best single model |
| CFA over the views | 0.9874 | -0.0063 [-0.0158, +0.0000] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark (+ = CFA better): mean -0.0158, ahead in 0 of 11; corrected resampled t-test (Nadeau & Bengio 2003): t = -3.50, p = 0.006: worse than the best single model.

Model kept per view on the main split: a normalised contour signature: mlp, a histogram of edge detail: lr, a histogram of the interior: lr.

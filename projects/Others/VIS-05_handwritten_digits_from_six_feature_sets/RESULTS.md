# VIS-05: handwritten digits, pooled inputs or one model per feature set

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Handwritten digits, all six feature sets pooled (five models) | 2,000 | accuracy | 5 of 10 | logistic regression 0.9850 | ASC of xgb+mlp 0.9975 | [+0.0025, +0.0250] | beat the best single model | 8 of 11 |
| [views](views/RESULTS.md) Handwritten digits, one model per feature set (six views) | 2,000 | accuracy | 6 of 15 | pix 0.9900 | WRCP of fou+fac+kar+pix+zer+mor 0.9875 | [-0.0100, +0.0050] | no gain shown | 6 of 11 |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 649 inputs, chosen on the training part): lr, accuracy 0.9850 on the main split's test part.

| Main split (seed 0) | Accuracy | Minus the benchmark (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.9975 | [+0.0025, +0.0250] | beat the best single model |
| Best single view model (pix) | 0.9900 | [-0.0075, +0.0175] | no gain shown |
| CFA over the six views | 0.9875 | [-0.0075, +0.0125] | no gain shown |

Over 11 splits, CFA over the views minus the benchmark: mean +0.0011, ahead in 5 of 11; corrected resampled t-test (Nadeau & Bengio 2003) t = 0.40, p = 0.7007: no gain shown.

Model kept per feature set on the main split (best training-part accuracy of the five): Fourier coefficients: xgb, profile correlations: lr, Karhunen-Loeve coefficients: svm, pixel averages: svm, Zernike moments: svm, morphological features: mlp.

Paper's set-up (500 training, 1,000 test, one stratified draw): their set-up (500 training, 1,000 test), CFA over the six views: 2.60% error; ... best single view model: 4.30% error (fac); ... best single model on all inputs pooled: 3.30% error (xgb); ... CFA over the five models on all inputs pooled: 1.60% error. The paper's best: 1.5% error.

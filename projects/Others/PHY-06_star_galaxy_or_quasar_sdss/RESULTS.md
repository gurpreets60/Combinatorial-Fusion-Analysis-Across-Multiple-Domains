# PHY-06 Star, galaxy or quasar (SDSS DR17): with and without the redshift

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [photometry_only](photometry_only/RESULTS.md) Star, galaxy or quasar (SDSS DR17, photometry only) | 100,000 | macro F1 | 5 of 10 | neural network (MLP) 0.9250 | ASC of xgb+mlp 0.9282 | [+0.0012, +0.0052] | beat the best single model | one split only |
| [with_redshift](with_redshift/RESULTS.md) Star, galaxy or quasar (SDSS DR17, with redshift) | 100,000 | macro F1 | 7 of 10 | XGBoost 0.9879 | ASC of xgb+mlp 0.9878 | [-0.0007, +0.0006] | no gain shown | one split only |

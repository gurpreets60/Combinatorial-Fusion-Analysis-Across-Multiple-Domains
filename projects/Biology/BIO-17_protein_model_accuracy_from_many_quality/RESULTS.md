# BIO-17: accuracy of CASP14 server models from the estimation groups

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pearson](pearson/RESULTS.md) Accuracy of CASP14 server models from 68 estimation groups (pearson) | 9,498 | mean Pearson correlation per group | 212 of 2211 | QA263 0.9372 | WSCP of QA263+QA446 0.9268 | [-0.0309, +0.0031] | no gain shown | 6 of 11 |
| [top1](top1/RESULTS.md) Accuracy of CASP14 server models from 68 estimation groups (top1) | 9,498 | mean target of the item scored highest in each group | 208 of 1953 | QA198 0.6898 | WSCDS of QA198+QA446 0.6711 | [-0.0749, +0.0176] | no gain shown | 3 of 11 |

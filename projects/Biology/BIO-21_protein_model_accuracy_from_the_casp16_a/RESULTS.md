# BIO-21: accuracy of CASP16 assembly models from the estimation groups

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pearson](pearson/RESULTS.md) Accuracy of CASP16 assembly models from 23 estimation groups (pearson) | 12,021 | mean Pearson correlation per group | 47 of 253 | QA314 0.7260 | WSCDS of QA027+QA148+QA314+QA345+QA425 0.7637 | [-0.0500, +0.1205] | no gain shown | 11 of 11 |
| [top1](top1/RESULTS.md) Accuracy of CASP16 assembly models from 23 estimation groups (top1) | 12,021 | mean target of the item scored highest in each group | 26 of 153 | QA110 0.7861 | WSCP of QA110+QA441 0.7887 | [+0.0001, +0.0053] | beat the best single model | 2 of 11 |

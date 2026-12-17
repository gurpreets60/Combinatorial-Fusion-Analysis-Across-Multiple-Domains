# BIO-14: clinical variant pathogenicity (ProteinGym)

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [all](all/RESULTS.md) Variant pathogenicity, all 30 predictors (17 trained on clinical labels) | 62,727 | mean AUC per group | 39 of 435 | ClinPred 0.9730 | WSCP of ClinPred+MetaRNN+TranceptEVE_L 0.9804 | [+0.0004, +0.0145] | beat the best single model | 11 of 11 |
| [zero_shot](zero_shot/RESULTS.md) Variant pathogenicity, 13 predictors without clinical labels | 62,727 | mean AUC per group | 6 of 78 | PoET 0.9230 | WSCDS of TranceptEVE_L+GEMME 0.9306 | [-0.0019, +0.0178] | no gain shown | 11 of 11 |

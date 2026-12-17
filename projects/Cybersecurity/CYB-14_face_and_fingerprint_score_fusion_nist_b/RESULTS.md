# CYB-14: face and fingerprint score fusion (NIST BSSR1)

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [face](face/RESULTS.md) Two face matchers (3,000 people) | 1,006,000 | genuine accept rate at a false accept rate of 0.01% | 1 of 1 | face C 0.6947 | WSCP of face C+face G 0.7580 | [+0.0340, +0.0803] | beat the best single model | 20 of 20 |
| [fingerprint](fingerprint/RESULTS.md) Two index fingers (6,000 people, one matcher) | 1,006,000 | genuine accept rate at a false accept rate of 0.01% | 1 of 1 | right index 0.8270 | ASC of left index+right index 0.9083 | [+0.0701, +0.0945] | beat the best single model | 20 of 20 |
| [multimodal](multimodal/RESULTS.md) Face and fingerprint (517 people, four matchers) | 267,289 | genuine accept rate at a false accept rate of 0.01% | 3 of 6 | right index 0.8610 | ASC of face C+face G+left index+right index 1.0000 | [+0.0969, +0.1868] | beat the best single model | 20 of 20 |

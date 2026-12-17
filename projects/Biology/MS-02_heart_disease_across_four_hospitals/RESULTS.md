# MS-02 Heart disease: trained in Cleveland, tested in three other hospitals

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [budapest](budapest/RESULTS.md) Heart disease: trained in Cleveland, tested in Budapest | 597 | AUC | 3 of 10 | logistic regression 0.8776 | WSCP of knn+svm+xgb+mlp 0.8825 | [-0.0099, +0.0201] | no gain shown | one split only |
| [long_beach](long_beach/RESULTS.md) Heart disease: trained in Cleveland, tested in Long Beach VA | 503 | AUC | 3 of 10 | logistic regression 0.7405 | WSCP of knn+svm+xgb+mlp 0.7309 | [-0.0482, +0.0301] | no gain shown | one split only |
| [switzerland](switzerland/RESULTS.md) Heart disease: trained in Cleveland, tested in Zurich and Basel | 426 | AUC | 3 of 10 | logistic regression 0.7413 | WSCP of knn+svm+xgb+mlp 0.7826 | [-0.0342, +0.1394] | no gain shown | one split only |

# SWE-01 Defective software modules (NASA MDP, cleaned D''): 12 projects

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [CM1](CM1/RESULTS.md) Defective software modules (NASA CM1) | 327 | AUC | 5 of 10 | XGBoost 0.7543 | WSCP of svm+xgb 0.7716 | [-0.1138, +0.1452] | no gain shown | 5 of 11 |
| [JM1](JM1/RESULTS.md) Defective software modules (NASA JM1) | 7,782 | AUC | 5 of 10 | neural network (MLP) 0.7121 | WSCP of lr+knn+svm+xgb+mlp 0.7341 | [+0.0033, +0.0403] | beat the best single model | one split only |
| [KC1](KC1/RESULTS.md) Defective software modules (NASA KC1) | 1,183 | AUC | 3 of 10 | logistic regression 0.6818 | WSCP of lr+svm+xgb 0.7386 | [+0.0059, +0.1174] | beat the best single model | 11 of 11 |
| [KC3](KC3/RESULTS.md) Defective software modules (NASA KC3) | 194 | AUC | 5 of 10 | SVM (RBF kernel) 0.6205 | WSCP of lr+knn+svm+xgb 0.6562 | [-0.1082, +0.1706] | no gain shown | 9 of 11 |
| [MC1](MC1/RESULTS.md) Defective software modules (NASA MC1) | 1,988 | AUC | 5 of 10 | XGBoost 0.8235 | ARC of knn+xgb 0.8338 | [-0.0102, +0.0371] | no gain shown | 5 of 11 |
| [MC2](MC2/RESULTS.md) Defective software modules (NASA MC2) | 125 | AUC | 7 of 10 | XGBoost 0.6319 | WSCDS of knn+xgb+mlp 0.6250 | [-0.1090, +0.0769] | no gain shown | 7 of 11 |
| [MW1](MW1/RESULTS.md) Defective software modules (NASA MW1) | 253 | AUC | 2 of 10 | logistic regression 0.7435 | ASC of svm+mlp 0.7696 | [-0.2254, +0.3092] | no gain shown | 8 of 11 |
| [PC1](PC1/RESULTS.md) Defective software modules (NASA PC1) | 705 | AUC | 6 of 10 | XGBoost 0.8818 | WSCDS of lr+knn+xgb+mlp 0.8508 | [-0.1001, +0.0313] | no gain shown | 8 of 11 |
| [PC2](PC2/RESULTS.md) Defective software modules (NASA PC2) | 745 | AUC | 5 of 10 | SVM (RBF kernel) 0.9041 | WSCDS of knn+svm+xgb+mlp 0.9201 | [-0.0608, +0.1285] | no gain shown | 8 of 11 |
| [PC3](PC3/RESULTS.md) Defective software modules (NASA PC3) | 1,077 | AUC | 1 of 10 | logistic regression 0.8005 | ARC of svm+xgb 0.7997 | [-0.0910, +0.0756] | no gain shown | 6 of 11 |
| [PC4](PC4/RESULTS.md) Defective software modules (NASA PC4) | 1,287 | AUC | 6 of 10 | XGBoost 0.9222 | WSCDS of lr+xgb 0.9229 | [-0.0234, +0.0241] | no gain shown | 6 of 11 |
| [PC5](PC5/RESULTS.md) Defective software modules (NASA PC5) | 1,711 | AUC | 2 of 10 | XGBoost 0.7828 | WSCP of knn+svm+xgb 0.8030 | [+0.0005, +0.0431] | beat the best single model | 9 of 11 |

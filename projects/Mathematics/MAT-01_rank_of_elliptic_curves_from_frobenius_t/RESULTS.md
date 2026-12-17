# MAT-01: Rank of elliptic curves from Frobenius traces, pooled inputs or one model per view

One run per data set; each sub-folder has its own RESULTS.md.

| Data set | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead |
|---|---|---|---|---|---|---|---|---|
| [pooled](pooled/RESULTS.md) Rank of elliptic curves from Frobenius traces, all inputs pooled (five models) | 214,072 | accuracy | 2 of 10 | neural network (MLP) 0.8797 | WSCDS of xgb+mlp 0.8789 | [-0.0025, +0.0008] | no gain shown | one split only |
| [views](views/RESULTS.md) Rank of elliptic curves from Frobenius traces, one model per view (4 views) | 214,072 | accuracy | 4 of 6 | traces 0.8161 | ASC of traces+normalised 0.8161 | [+0.0000, +0.0000] | no gain shown | one split only |

## The two designs against one benchmark

The benchmark is the best single model of the pooled design (all 58 inputs, chosen on the training part): neural network (MLP), accuracy 0.8797 on the main split's test part.

| Main split | accuracy | Better than the benchmark by (95% CI) | Verdict |
|---|---|---|---|
| CFA over the five models, pooled inputs | 0.8789 | -0.0008 [-0.0025, +0.0008] | no gain shown |
| Best single view model (traces) | 0.8161 | -0.0636 [-0.0671, -0.0605] | worse than the best single model |
| CFA over the views | 0.8161 | -0.0636 [-0.0671, -0.0605] | worse than the best single model |

Model kept per view on the main split: the first 25 Frobenius traces a_p, as the published work uses them: mlp, the same traces divided by the square root of p (the Sato-Tate normalisation): mlp, the running sums of a_p log(p)/p, the classical heuristic for the rank: svm, the curve's other recorded invariants: conductor, how many curves are in its isogeny class, and the order of the torsion group: mlp.

# FIN-16: Weekly Dow Jones stock returns

Run 2026-12-13 05:40 (0.0 min). 750 rows. Measure: RMSE (lower is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Brown M.S., Pelosi M.J., Dirska H. (2013). Dynamic-radius species-conserving genetic algorithm for the financial forecasting of Dow Jones index stocks. Machine Learning and Data Mining in Pattern Recognition (MLDM 2013), Lecture Notes in Computer Science 7988, 27-41

## What was done, in order

1. **Split.** The paper's split, the first quarter of 2011 for training and the second for testing: 360 training items and 390 test items (11 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 2.4935; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = ridge regression, B = XGBoost, C = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **XGBoost** (rank form): training 2.4820, test **2.8504**.
- CFA's choice (chosen on training): **WRCDS of AB** (ridge regression, XGBoost): training 2.4816, test **2.8434**.
- No skill on the test part (the training mean): 2.8380.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0084, +0.0205]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 2.8345 (ridge regression), best combination 2.8350 (WSCP of AC).
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WRCDS of ridge+xgb, test 2.8453; difference [-0.0072, +0.0159]: no gain shown.

On the test part, 24 of 24 combinations score better than the best single model, and 6 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 4 | 4 of 4 |
| Diversity strength | 4 of 4 | 4 of 4 |
| Performance | 4 of 4 | 4 of 4 |

## Beside the paper's numbers

| | Value |
|---|---|
| Brown et al. 2013: a genetic algorithm picks each week's stock; no open copy of its returns could be checked | not checked |
| Reproduced here: mean weekly change of the stock picked by our ridge (%) | 0.558 |
| Reproduced here: mean weekly change of the stock picked by our knn (%) | -0.434 |
| Reproduced here: mean weekly change of the stock picked by our svr (%) | 0.224 |
| Reproduced here: mean weekly change of the stock picked by our xgb (%) | 0.547 |
| Reproduced here: mean weekly change of the stock picked by our mlp (%) | 0.558 |
| Reproduced here: ... picked by the best single model (chosen on training) (%) | 0.547 |
| Reproduced here: ... picked by CFA's choice (chosen on training) (%) | -0.014 |
| Reproduced here: ... all 30 stocks, equal weights (no model) (%) | 0.194 |
| Reproduced here: ... the best stock each week (hindsight) (%) | 4.3 |
| Ours: best single, chosen on training (test part) | 2.8504 |
| Ours: CFA's choice, chosen on training (test part) | 2.8434 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of xgb | 2.4820 | 2.8504 | [2.6140, 3.0871] | - |
| cfa | WRCDS of ridge, xgb | 2.4816 | 2.8434 | [2.6080, 3.0791] | [-0.0084, +0.0205] no gain shown |
| type:ASC | ASC of ridge, xgb | 2.4858 | 2.8428 | [2.6069, 3.0789] | [-0.0072, +0.0219] no gain shown |
| type:ARC | ARC of ridge, xgb | 2.4823 | 2.8419 | [2.6045, 3.0783] | [-0.0099, +0.0245] no gain shown |
| type:WSCDS | WSCDS of ridge, xgb | 2.4865 | 2.8408 | [2.6060, 3.0779] | [-0.0068, +0.0265] no gain shown |
| type:WRCDS | WRCDS of ridge, xgb | 2.4816 | 2.8434 | [2.6080, 3.0791] | [-0.0084, +0.0205] no gain shown |
| type:WSCP | WSCP of ridge, xgb | 2.4858 | 2.8428 | [2.6069, 3.0789] | [-0.0072, +0.0219] no gain shown |
| type:WRCP | WRCP of ridge, xgb | 2.4823 | 2.8419 | [2.6044, 3.0783] | [-0.0099, +0.0246] no gain shown |
| k2 | WRCDS of ridge, xgb | 2.4816 | 2.8434 | [2.6080, 3.0791] | [-0.0084, +0.0205] no gain shown |
| k3 | WRCDS of ridge, xgb, mlp | 2.4848 | 2.8394 | [2.6042, 3.0771] | [-0.0088, +0.0288] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| ridge regression | linear | 2.4915 | 2.4897 | 2.8345 | 2.8353 | yes | A | 0.0 |
| nearest neighbours | neighbours | 2.4916 | 2.4899 | 2.8356 | 2.8358 | yes |  | 0.2 |
| SVR (RBF kernel) | kernel | 2.4932 | 2.4929 | 2.8371 | 2.8367 | yes |  | 0.0 |
| XGBoost | boosted trees | 2.4844 | 2.4820 | 2.8547 | 2.8504 | yes | B | 1.1 |
| neural network (MLP) | neural network | 2.4934 | 2.4920 | 2.8368 | 2.8355 | yes | C | 1.4 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | ridge, xgb, mlp | ridge (ARC): 2.1684 | WRCP of ridge+xgb: 2.1713 | [-0.0169, +0.0117] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | ridge, mlp | 0.1670 | WRCDS | +0.0002 |
| BC | xgb, mlp | 0.1081 | WRCDS | -0.0073 |
| AB | ridge, xgb | 0.0817 | WRCDS | -0.0082 |

## Notes

- Next week's open and close prices are left out: they contain the answer.
- The stock is a category (30 levels, one-hot); the first week of each stock has no previous-week volume, which is filled with the training median.
- The paper is behind Springer's paywall.
- No model has skill here: on training every model is within 0.4% of the no-skill RMSE, and on the test part none is below predicting the training mean (2.838). The weekly picks (from -0.43% to +0.56% a week, against +0.19% for holding all 30 stocks) are therefore noise, CFA's included.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

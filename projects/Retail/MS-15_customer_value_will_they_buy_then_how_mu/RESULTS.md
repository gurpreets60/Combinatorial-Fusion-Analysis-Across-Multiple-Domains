# MS-15: customer value: will they buy, then how much (Online Retail II)

Run 2026-12-13 08:22 (0.5 min). Phase 2 (five very different models, knee only) at each step.

Paper to compare with: Chen D., Sain S.L., Guo K. (2012). Data mining for the online retail industry: a case study of RFM model-based customer segmentation using data mining. Journal of Database Marketing & Customer Strategy Management 19(3), 197-208

## What was done, in order

1. **Customers and answers.** 5,224 customers who bought before 1 September 2011 (product lines only); 2,245 bought again between 1 September and 30 November 2011.
2. **Split.** One random split (seed 0), stratified by buying: 80% training, 20% test, the same customers in both steps.
3. **Step 1.** Will the customer buy in the quarter (AUC); five models, CFA's choice and the best single model chosen on the training part.
4. **Step 2.** For the buyers: log(1 + spend in the quarter) (RMSE), with step 1's score as an input (out of fold on the training part).
5. **Combine.** Expected spend = probability of buying x spend if buying, for every test customer; the probability is step 1's score through a logistic curve fitted on the training part, the spend is step 2's prediction with Duan's smearing factor. Built once from CFA's choice at both steps, once from the best single model at both steps.
6. **Judge.** RMSE in pounds over all test customers, and the share of the quarter's spend made by the top 10% of test customers by expected spend; paired bootstrap of the test customers (1,000 resamples).

## The two steps (CFA's choice passed on)

| Step | Customers (training / test) | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) |
|---|---|---|---|---|
| [1. buys in the next quarter](1_buy/RESULTS.md) | 4,179 / 1,045 | neural network (MLP) (ASC) 0.8088 | WRCDS of lr+svm+xgb 0.8041 | [-0.0118, +0.0026] no gain shown |
| [2. spend if buying, log(1 + pounds)](2_spend/RESULTS.md) | 1,796 / 449 | neural network (MLP) (ASC) 0.9276 | WSCP of ridge+svr+xgb+mlp 0.9132 | [-0.0002, +0.0286] no gain shown |

## Combined: expected spend in the quarter, all test customers

| Forecast | RMSE (pounds) | Top-decile capture |
|---|---|---|
| two steps, CFA's choice at both | 1,570 | 49.0% |
| two steps, best single model at both | 1,836 | 48.8% |
| last 90 days' spend | 2,011 | 42.6% |
| same quarter a year before | 1,830 | 42.8% |

RMSE, single-model forecast minus CFA forecast (+ = CFA closer), 95% interval [+4.4, +812.4] pounds: **CFA better**.
Top-decile capture, CFA minus single model, 95% interval [-1.0, +1.9] points: **no gain shown**.

Picks: CFA model, step 1 WRCDS of lr+svm+xgb, step 2 WSCP of ridge+svr+xgb+mlp (smearing 1.32); single-model, step 1 neural network (MLP) (ASC), step 2 neural network (MLP) (ASC) (smearing 1.33).

## Beside the paper

Chen et al. (2012) segmented this retailer's customers by recency, frequency and monetary value (k-means and decision trees); they did not forecast spend, so there is no number to compare with. Our inputs include the same three measures.

## Notes

- Product lines only: postage, fees, manual adjustments and gift vouchers (stock codes not starting with a digit) are left out.
- The workbook's two sheets overlap on 1-9 December 2010; those days are kept once.
- Customers first seen in the quarter (601) have no history and are not part of this question.
- RMSE in pounds is dominated by a few large wholesale customers; the top-decile capture shows how well customers are ranked.

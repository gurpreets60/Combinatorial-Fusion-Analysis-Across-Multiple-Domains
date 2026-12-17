# MS-23: Supply chain: late-delivery risk, then shipping days (DataCo)

Run 2026-12-13 08:19 (10.75 min). A chain of 2 steps; each step is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) with its own folder and RESULTS.md.

Paper to compare with: Dwivedi A., Kadian K., Gardiner B., Pandey S. (2025). Supply chain analytics: a performance evaluation of machine learning, statistical and time-series models. Baltic Journal of Modern Computing 13(2), 453-485

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer), whole groups on one side; the same items are test items in every step.
2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's choice and the best single model chosen on the training part.
3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on the whole training part (stacked generalisation, Wolpert 1992).
4. **Later steps.** Ordinary projects with these extra inputs.
5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, 1,000 resamples).

## Each step (CFA's choice passed on)

| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|---|---|
| [1. late or not](1_late/RESULTS.md) | 144,415 / 36,104 | F1 | XGBoost (ASC) 0.7220 | ASC of lr+svm+xgb 0.7232 | [-0.0015, +0.0038] | no gain shown | one split only |
| [2. real shipping days](2_days/RESULTS.md) | 144,415 / 36,104 | MAE | ridge regression (ASC) 0.9789 | WSCDS of ridge+xgb 0.9783 | [-0.0000, +0.0012] | no gain shown | one split only |

## End to end: the chain passing CFA's choice on against the chain passing the best single model on

| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|
| 1. late or not | ASC of lr+svm+xgb 0.7232 | XGBoost (ASC) 0.7220 | [-0.0015, +0.0038] | no gain shown | one split only |
| 2. real shipping days | WSCDS of ridge+xgb 0.9783 | ridge regression (ASC) 0.9779 | [-0.0010, +0.0001] | no gain shown | one split only |

Step 1 is the same in both chains, so its end-to-end row repeats its own comparison.

## Notes

- Late means the real shipping days exceed the scheduled days (an input), so the two steps ask nearly the same question in two forms: a yes/no and a number of days.
- Left out because they are recorded after delivery and give the answer away: real shipping days (the step 2 answer), delivery status, shipping date, order status. Left out as names and codes: customer names, street, e-mail, password, zip codes, IDs.
- 180,519 rows: one split. The SVM and SVR are replaced by a kernel approximation (Nystroem) and XGBoost runs on the GPU.

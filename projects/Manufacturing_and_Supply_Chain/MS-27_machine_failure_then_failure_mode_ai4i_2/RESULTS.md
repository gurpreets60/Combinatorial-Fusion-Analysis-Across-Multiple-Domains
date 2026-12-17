# MS-27: Machine failure, then failure mode (AI4I 2020)

Run 2026-12-13 08:33 (5.46 min). A chain of 2 steps; each step is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) with its own folder and RESULTS.md.

Paper to compare with: Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by failure and failure mode); the same items are test items in every step.
2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's choice and the best single model chosen on the training part.
3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on the whole training part (stacked generalisation, Wolpert 1992).
4. **Later steps.** Ordinary projects with these extra inputs (some steps use only some items; see the table).
5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, 1,000 resamples).
6. **Extra splits** (small data set). Steps 1-5 repeated on 10 more random splits (seeds 1-10), the whole chain each time; the one-split and the eleven-split answers are both recorded.

## Each step (CFA's choice passed on)

| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|---|---|
| [1. failure or not](1_failure/RESULTS.md) | 8,000 / 2,000 | F1 | XGBoost (ASC) 0.7445 | WSCP of xgb+mlp 0.7612 | [-0.0184, +0.0527] | no gain shown | CFA ahead in 6 of 11; corrected t-test p = 0.935, no gain shown |
| [2. failure mode (failures with one known mode)](2_mode/RESULTS.md) | 245 / 61 | accuracy | neural network (MLP) (ASC) 0.9672 | ASC of knn+xgb+mlp 0.9672 | [-0.0492, +0.0492] | no gain shown | CFA ahead in 2 of 11; corrected t-test p = 0.894, no gain shown |

## End to end: the chain passing CFA's choice on against the chain passing the best single model on

| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|
| 1. failure or not | WSCP of xgb+mlp 0.7612 | XGBoost (ASC) 0.7445 | [-0.0184, +0.0527] | no gain shown | CFA chain ahead in 6 of 11; corrected t-test p = 0.935, no gain shown |
| 2. failure mode (failures with one known mode) | ASC of knn+xgb+mlp 0.9672 | neural network (MLP) (ASC) 0.9672 | [-0.0492, +0.0492] | no gain shown | CFA chain ahead in 5 of 11; corrected t-test p = 0.923, no gain shown |

Step 1 is the same in both chains, so its end-to-end row repeats its own comparison.

## End to end: failures caught with the right mode

| Chain | Test failures with one known mode | Flagged as a failure by step 1 | ... and given the right mode by step 2 |
|---|---|---|---|
| CFA's choice at both steps | 61 | 47 (77%) | 45 (74%) |
| best single model at both steps | 61 | 47 (77%) | 46 (75%) |

Over 11 splits, flagged and given the right mode: CFA chain 68.3% on average, single chain 70.3%; the CFA chain ahead in 5, level in 0, behind in 6.

## Notes

- Left out of step 2: 24 failures with two or three modes, 9 failures with no recorded mode, and the random failures (19 records, 18 of them not flagged as machine failures; random by design, so not predictable).
- Step 2 learns and is judged on true failures; the end-to-end table joins it with step 1's labels.
- The five mode columns are left out of the inputs: they are the answers.
- Machine failures: 339 of 10,000 (3.4%): small by the rarest-class rule, so 10 extra splits.

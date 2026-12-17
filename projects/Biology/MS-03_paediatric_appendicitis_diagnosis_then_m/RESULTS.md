# MS-03: Paediatric appendicitis: diagnosis, then management, then severity

Run 2026-12-13 07:58 (7.49 min). A chain of 3 steps; each step is an ordinary CFA project (phase 2: five very different models, selection by the knee of cognitive diversity only) with its own folder and RESULTS.md.

Paper to compare with: Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer); the same items are test items in every step.
2. **Step 1.** An ordinary project: out-of-fold scores on the training part (5 folds), test part scored once, CFA's choice and the best single model chosen on the training part.
3. **Pass on.** The score of step 1's choice became an input of every later step: on the training part its out-of-fold score (no item's score came from models that saw it), on the test part the score of models refit on the whole training part (stacked generalisation, Wolpert 1992).
4. **Later steps.** Ordinary projects with these extra inputs.
5. **End to end.** The whole chain was run twice, passing CFA's choice on, and passing the best single model on; at every step the first chain's CFA choice is compared with the second chain's best single model (paired bootstrap, 1,000 resamples).
6. **Extra splits** (small data set). Steps 1-5 repeated on 10 more random splits (seeds 1-10), the whole chain each time; the one-split and the eleven-split answers are both recorded.

## Each step (CFA's choice passed on)

| Step | Items (training / test) | Measure | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|---|---|
| [1. appendicitis or not](1_diagnosis/RESULTS.md) | 624 / 156 | AUC | XGBoost (ASC) 0.9780 | WSCP of svm+xgb 0.9804 | [-0.0010, +0.0073] | no gain shown | CFA ahead in 7 of 11; corrected t-test p = 1.000, no gain shown |
| [2. surgical or conservative management](2_management/RESULTS.md) | 624 / 156 | AUC | logistic regression (ASC) 0.9712 | ASC of lr+xgb+mlp 0.9693 | [-0.0122, +0.0075] | no gain shown | CFA ahead in 8 of 11; corrected t-test p = 0.209, no gain shown |
| [3. complicated or uncomplicated](3_severity/RESULTS.md) | 624 / 156 | AUC | XGBoost (ASC) 0.9593 | ARC of svm+xgb+mlp 0.9713 | [+0.0004, +0.0279] | beat the best single model | CFA ahead in 8 of 11; corrected t-test p = 0.376, no gain shown |

## End to end: the chain passing CFA's choice on against the chain passing the best single model on

| Step | CFA chain (test) | Single chain (test) | Difference (95% CI) | Verdict | Extra splits |
|---|---|---|---|---|---|
| 1. appendicitis or not | WSCP of svm+xgb 0.9804 | XGBoost (ASC) 0.9780 | [-0.0010, +0.0073] | no gain shown | CFA chain ahead in 7 of 11; corrected t-test p = 1.000, no gain shown |
| 2. surgical or conservative management | ASC of lr+xgb+mlp 0.9693 | logistic regression (ASC) 0.9700 | [-0.0110, +0.0096] | no gain shown | CFA chain ahead in 8 of 11; corrected t-test p = 0.193, no gain shown |
| 3. complicated or uncomplicated | ARC of svm+xgb+mlp 0.9713 | SVM (RBF kernel) (ASC) 0.9718 | [-0.0117, +0.0100] | no gain shown | CFA chain ahead in 7 of 11; corrected t-test p = 0.338, no gain shown |

Step 1 is the same in both chains, so its end-to-end row repeats its own comparison.

## Notes

- Inputs as in MED-09 (52). Step 1 asks MED-09's question on the same random split (seed 0), but the training items are kept in file order, so its folds, and its numbers, differ slightly from MED-09's own run.
- Management: surgical = primary surgical (270), secondary surgical (26) or simultaneous appendectomy (1); conservative 483. Severity: complicated 119 (all treated surgically); uncomplicated 661, which includes the 317 children without appendicitis, as in the paper.
- The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), so the numbers are related, not the same experiment.
- Missing inputs: numbers get the training median, categories a 'missing' level.

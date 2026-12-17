# MS-27: Machine failure, then failure mode (AI4I 2020), step 1 of 2: failure or not

Run 2026-12-13 08:33 (0.03 min). 10,000 rows. Measure: F1 (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Matzka S. (2020). Explainable artificial intelligence for predictive maintenance applications. 2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by failure and failure mode); the same items are test items in every step: 8,000 training items and 2,000 test items (6 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of F1: 0.0655; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 5 of 10; 5 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = nearest neighbours, C = SVM (RBF kernel), D = XGBoost, E = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.7327, test **0.7445**.
- CFA's choice (chosen on training): **WSCP of DE** (XGBoost, neural network (MLP)): training 0.7505, test **0.7612**.
- No skill on the test part (the training class shares): 0.0658.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0184, +0.0527]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7445 (XGBoost), best combination 0.7612 (ASC of DE).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0019** (sd 0.0389); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.08, p = 0.935: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of xgb+mlp, test 0.7612; difference [-0.0184, +0.0527]: no gain shown.

On the test part, 14 of 156 combinations score better than the best single model, and 22 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 3 of 26 | 1 of 26 |
| Diversity strength | 3 of 26 | 1 of 26 |
| Performance | 6 of 26 | 0 of 26 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7445 (xgb (ASC)) | mean 0.7227, range 0.6250 to 0.7727 |
| CFA's choice, test | 0.7612 (WSCP of xgb+mlp) | mean 0.7246, range 0.6102 to 0.7820 |
| CFA minus best single | +0.0167, 95% CI [-0.0184, +0.0527] | mean +0.0019, sd 0.0389, range -0.0907 to +0.0537 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 8, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.08, p = 0.935: no gain shown |

Between splits the best single model's test F1 moved over 0.1477 and the difference over 0.1444 (one split's 95% interval is 0.1135 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7445 | yes | WSCP of xgb+mlp | 0.7612 | +0.0167 [-0.0184, +0.0527] | no gain shown | 5 of 10 | 9% |
| 1 | xgb (ASC): 0.7519 | yes | ARC of xgb+mlp | 0.6612 | -0.0907 [-0.1744, -0.0058] | worse than the best single model | 5 of 10 | 0% |
| 2 | xgb (ASC): 0.6917 | yes | WSCDS of lr+xgb+mlp | 0.7164 | +0.0247 [-0.0300, +0.0812] | no gain shown | 5 of 10 | 21% |
| 3 | xgb (ASC): 0.7419 | yes | WSCP of xgb+mlp | 0.7143 | -0.0276 [-0.0980, +0.0333] | no gain shown | 5 of 10 | 3% |
| 4 | xgb (ASC): 0.7234 | yes | WSCP of xgb+mlp | 0.7200 | -0.0034 [-0.0562, +0.0545] | no gain shown | 5 of 10 | 10% |
| 5 | xgb (ASC): 0.6250 | yes | WSCDS of xgb+mlp | 0.6102 | -0.0148 [-0.0777, +0.0504] | no gain shown | 5 of 10 | 6% |
| 6 | xgb (ASC): 0.7143 | yes | WSCP of svm+xgb+mlp | 0.7680 | +0.0537 [+0.0044, +0.1053] | beat the best single model | 5 of 10 | 26% |
| 7 | xgb (ASC): 0.7143 | yes | WSCP of lr+xgb | 0.7591 | +0.0448 [+0.0080, +0.0869] | beat the best single model | 5 of 10 | 44% |
| 8 | xgb (ASC): 0.7727 | yes | ASC of xgb+mlp | 0.7820 | +0.0092 [-0.0419, +0.0597] | no gain shown | 5 of 10 | 10% |
| 9 | xgb (ASC): 0.7344 | yes | ARC of xgb+mlp | 0.7338 | -0.0006 [-0.0572, +0.0595] | no gain shown | 5 of 10 | 7% |
| 10 | xgb (ASC): 0.7353 | yes | WSCP of lr+xgb+mlp | 0.7442 | +0.0089 [-0.0559, +0.0737] | no gain shown | 5 of 10 | 8% |

## Beside the paper's numbers

| | Value |
|---|---|
| Matzka 2020: introduces the data set and an explainable model; no open copy of its numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7445 |
| Ours: CFA's choice, chosen on training (test part) | 0.7612 |
| Ours over 11 splits: best single, mean | 0.7227 |
| Ours over 11 splits: CFA's choice, mean | 0.7246 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.7327 | 0.7445 | [0.6560, 0.8169] | - |
| cfa | WSCP of xgb, mlp | 0.7505 | 0.7612 | [0.6720, 0.8299] | [-0.0184, +0.0527] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.7490 | 0.7612 | [0.6720, 0.8299] | [-0.0184, +0.0527] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.7405 | 0.7500 | [0.6545, 0.8250] | [-0.0398, +0.0494] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.7490 | 0.7612 | [0.6720, 0.8299] | [-0.0184, +0.0527] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.7391 | 0.7482 | [0.6511, 0.8276] | [-0.0454, +0.0531] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.7505 | 0.7612 | [0.6720, 0.8299] | [-0.0184, +0.0527] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.7378 | 0.7376 | [0.6423, 0.8144] | [-0.0547, +0.0395] no gain shown |
| k2 | WSCP of xgb, mlp | 0.7505 | 0.7612 | [0.6720, 0.8299] | [-0.0184, +0.0527] no gain shown |
| k3 | WSCP of knn, xgb, mlp | 0.7481 | 0.7465 | [0.6610, 0.8202] | [-0.0377, +0.0457] no gain shown |
| k4 | WSCP of knn, svm, xgb, mlp | 0.7407 | 0.7211 | [0.6315, 0.7927] | [-0.0683, +0.0212] no gain shown |
| k5 | WSCP of lr, knn, svm, xgb, mlp | 0.7280 | 0.7172 | [0.6285, 0.7920] | [-0.0837, +0.0253] no gain shown |

## Every model

Training = out-of-fold F1; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.4328 | 0.4328 | 0.4143 | 0.4143 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.5497 | 0.5497 | 0.5389 | 0.5389 | yes | B | 0.3 |
| SVM (RBF kernel) | kernel | 0.6031 | 0.6031 | 0.5938 | 0.5938 | yes | C | 0.6 |
| XGBoost | boosted trees | 0.7327 | 0.7327 | 0.7445 | 0.7445 | yes | D | 0.9 |
| neural network (MLP) | neural network | 0.6641 | 0.6641 | 0.6897 | 0.6897 | yes | E | 23.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| AUC | lr, knn, svm, xgb, mlp | mlp (ASC): 0.9576 | WSCDS of xgb+mlp: 0.9676 | [+0.0021, +0.0225] beat the best single model |
| average precision | lr, knn, svm, xgb, mlp | xgb (ASC): 0.7800 | WSCP of xgb+mlp: 0.8074 | [-0.0112, +0.0729] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | svm, xgb | 0.2817 | ASC | +0.0017 |
| CE | svm, mlp | 0.2742 | WRCDS | -0.0009 |
| BC | knn, svm | 0.2702 | WSCDS | +0.0074 |
| AC | lr, svm | 0.2589 | WSCDS | -0.0131 |
| AD | lr, xgb | 0.0674 | WSCP | +0.0160 |
| BD | knn, xgb | 0.0638 | ASC | -0.0038 |
| AE | lr, mlp | 0.0568 | WSCP | -0.0058 |
| BE | knn, mlp | 0.0518 | WSCP | -0.0140 |
| DE | xgb, mlp | 0.0243 | WSCP | +0.0167 |
| AB | lr, knn | 0.0171 | WSCP | -0.0018 |

## In the chain

Step 1 of 2. Scores passed on from earlier steps: none (first step).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCP of xgb+mlp | 0.7612 |
| best single passed on, best single here | XGBoost (ASC) | 0.7445 |

Difference (+ = the CFA chain better), 95% interval [-0.0184, +0.0527]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 6, behind in 5, mean difference +0.0019; corrected resampled t-test p = 0.935: **no gain shown**.

## Notes

- Step 1 of a 2-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): none (first step). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Left out of step 2: 24 failures with two or three modes, 9 failures with no recorded mode, and the random failures (19 records, 18 of them not flagged as machine failures; random by design, so not predictable).
- Step 2 learns and is judged on true failures; the end-to-end table joins it with step 1's labels.
- The five mode columns are left out of the inputs: they are the answers.
- Machine failures: 339 of 10,000 (3.4%): small by the rarest-class rule, so 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

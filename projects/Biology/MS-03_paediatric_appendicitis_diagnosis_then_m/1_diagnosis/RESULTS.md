# MS-03: Paediatric appendicitis: diagnosis, then management, then severity, step 1 of 3: appendicitis or not

Run 2026-12-13 07:58 (0.01 min). 780 rows. Measure: AUC (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Marcinkevičs R., Reis Wolfertstetter P., Klimiene U., Chin-Cheong K., Paschke A., Zerres J., Denzinger M., Niederberger D., Wellmann S., Ozkan E., Knorr C., Vogt J.E. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. Medical Image Analysis 91, 103042

## What was done, in order

1. **Split.** The chain's split: one random split (seed 0), made once (stratified by step 1's answer); the same items are test items in every step: 624 training items and 156 test items (52 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of AUC: 0.5000; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 2 of 10; 3 candidates; kept (the candidates (knee only, no performance cut)): A = SVM (RBF kernel), B = XGBoost, C = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 24 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.9770, test **0.9780**.
- CFA's choice (chosen on training): **WSCP of AB** (SVM (RBF kernel), XGBoost): training 0.9781, test **0.9804**.
- No skill on the test part (the training class shares): 0.5000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0010, +0.0073]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9780 (XGBoost), best combination 0.9804 (ASC of AB).
- Over all 11 splits: CFA's choice ahead in **7**, tied in 0, behind in 4; mean difference **-0.0000** (sd 0.0040); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.00, p = 1.000: **no gain shown**.
- Reference without the selection (all 5 models, 156 combinations): CFA's choice WSCP of svm+xgb, test 0.9804; difference [-0.0010, +0.0073]: no gain shown.

On the test part, 3 of 24 combinations score better than the best single model, and 5 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 1 of 4 | 0 of 4 |
| Diversity strength | 1 of 4 | 0 of 4 |
| Performance | 1 of 4 | 0 of 4 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9780 (xgb (ASC)) | mean 0.9846, range 0.9746 to 0.9949 |
| CFA's choice, test | 0.9804 (WSCP of svm+xgb) | mean 0.9846, range 0.9734 to 0.9940 |
| CFA minus best single | +0.0024, 95% CI [-0.0010, +0.0073] | mean -0.0000, sd 0.0040, range -0.0073 to +0.0068 |
| Verdict | no gain shown | CFA ahead in 7, tied in 0, behind in 4 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.00, p = 1.000: no gain shown |

Between splits the best single model's test AUC moved over 0.0203 and the difference over 0.0142 (one split's 95% interval is 0.0135 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.9780 | yes | WSCP of svm+xgb | 0.9804 | +0.0024 [-0.0010, +0.0073] | no gain shown | 2 of 10 | 12% |
| 1 | xgb (ASC): 0.9949 | yes | WSCDS of svm+xgb | 0.9940 | -0.0009 [-0.0057, +0.0023] | no gain shown | 2 of 10 | 0% |
| 2 | xgb (ASC): 0.9793 | yes | ASC of svm+xgb | 0.9734 | -0.0060 [-0.0143, +0.0005] | no gain shown | 7 of 10 | 0% |
| 3 | xgb (ASC): 0.9884 | yes | WSCP of svm+xgb | 0.9903 | +0.0019 [-0.0024, +0.0070] | no gain shown | 2 of 10 | 38% |
| 4 | xgb (ASC): 0.9920 | yes | WSCP of svm+xgb | 0.9846 | -0.0073 [-0.0184, -0.0003] | worse than the best single model | 2 of 10 | 0% |
| 5 | xgb (ASC): 0.9821 | yes | ASC of svm+xgb | 0.9833 | +0.0012 [-0.0057, +0.0087] | no gain shown | 2 of 10 | 50% |
| 6 | xgb (ASC): 0.9746 | yes | WSCDS of svm+xgb | 0.9814 | +0.0068 [-0.0038, +0.0195] | no gain shown | 2 of 10 | 67% |
| 7 | xgb (ASC): 0.9773 | yes | ASC of svm+xgb | 0.9778 | +0.0005 [-0.0043, +0.0059] | no gain shown | 2 of 10 | 8% |
| 8 | xgb (ASC): 0.9816 | yes | WSCP of svm+xgb | 0.9828 | +0.0012 [-0.0043, +0.0091] | no gain shown | 7 of 10 | 3% |
| 9 | xgb (ASC): 0.9932 | yes | ASC of svm+xgb | 0.9910 | -0.0022 [-0.0107, +0.0043] | no gain shown | 2 of 10 | 21% |
| 10 | xgb (ASC): 0.9896 | yes | ASC of svm+xgb | 0.9920 | +0.0024 [-0.0030, +0.0105] | no gain shown | 2 of 10 | 50% |

## Beside the paper's numbers

| | Value |
|---|---|
| Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC | 0.8 |
| ... AUPR | 0.92 |
| Ours: best single, chosen on training (test part) | 0.9780 |
| Ours: CFA's choice, chosen on training (test part) | 0.9804 |
| Ours over 11 splits: best single, mean | 0.9846 |
| Ours over 11 splits: CFA's choice, mean | 0.9846 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.9770 | 0.9780 | [0.9530, 0.9959] | - |
| cfa | WSCP of svm, xgb | 0.9781 | 0.9804 | [0.9580, 0.9960] | [-0.0010, +0.0073] no gain shown |
| type:ASC | ASC of svm, xgb | 0.9781 | 0.9804 | [0.9580, 0.9960] | [-0.0010, +0.0073] no gain shown |
| type:ARC | ARC of svm, xgb | 0.9752 | 0.9749 | [0.9488, 0.9938] | [-0.0135, +0.0061] no gain shown |
| type:WSCDS | WSCDS of svm, xgb | 0.9778 | 0.9788 | [0.9560, 0.9949] | [-0.0045, +0.0068] no gain shown |
| type:WRCDS | WRCDS of svm, xgb | 0.9767 | 0.9773 | [0.9511, 0.9949] | [-0.0080, +0.0064] no gain shown |
| type:WSCP | WSCP of svm, xgb | 0.9781 | 0.9804 | [0.9580, 0.9960] | [-0.0010, +0.0073] no gain shown |
| type:WRCP | WRCP of svm, xgb | 0.9752 | 0.9749 | [0.9488, 0.9938] | [-0.0135, +0.0061] no gain shown |
| k2 | WSCP of svm, xgb | 0.9781 | 0.9804 | [0.9580, 0.9960] | [-0.0010, +0.0073] no gain shown |
| k3 | WSCDS of svm, xgb, mlp | 0.9766 | 0.9761 | [0.9514, 0.9943] | [-0.0109, +0.0060] no gain shown |

## Every model

Training = out-of-fold AUC; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.9668 | 0.9668 | 0.9601 | 0.9601 | yes |  | 0.3 |
| nearest neighbours | neighbours | 0.8901 | 0.8901 | 0.9157 | 0.9153 | yes |  | 0.2 |
| SVM (RBF kernel) | kernel | 0.9594 | 0.9594 | 0.9623 | 0.9621 | yes | A | 0.0 |
| XGBoost | boosted trees | 0.9770 | 0.9770 | 0.9780 | 0.9778 | yes | B | 1.5 |
| neural network (MLP) | neural network | 0.9531 | 0.9531 | 0.9635 | 0.9636 | yes | C | 1.8 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| average precision | svm, xgb, mlp | xgb (ASC): 0.9885 | WSCP of svm+xgb: 0.9894 | [-0.0008, +0.0030] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AB | svm, xgb | 0.3084 | WSCP | +0.0024 |
| AC | svm, mlp | 0.2684 | ARC | +0.0008 |
| BC | xgb, mlp | 0.0704 | WSCDS | -0.0014 |

## In the chain

Step 1 of 3. Scores passed on from earlier steps: none (first step).

The whole chain was also run passing the best single model on at every step instead of CFA's choice. Both chains, this step, same test items:

| Chain | Its pick at this step (chosen on training) | Test |
|---|---|---|
| CFA's choice passed on, CFA's choice here | WSCP of svm+xgb | 0.9804 |
| best single passed on, best single here | XGBoost (ASC) | 0.9780 |

Difference (+ = the CFA chain better), 95% interval [-0.0010, +0.0073]: **no gain shown**.

Over 11 splits (each with its own chain): the CFA chain ahead in 7, behind in 4, mean difference -0.0000; corrected resampled t-test p = 1.000: **no gain shown**.

## Notes

- Step 1 of a 3-step chain (the chain's RESULTS.md is one folder up). Scores passed on from earlier steps (CFA's choice of each): none (first step). On the training part they are out-of-fold scores, on the test part scores of models refit on the whole training part.
- Inputs as in MED-09 (52). Step 1 asks MED-09's question on the same random split (seed 0), but the training items are kept in file order, so its folds, and its numbers, differ slightly from MED-09's own run.
- Management: surgical = primary surgical (270), secondary surgical (26) or simultaneous appendectomy (1); conservative 483. Severity: complicated 119 (all treated surgically); uncomplicated 661, which includes the 317 children without appendicitis, as in the paper.
- The paper's models read the ultrasound images (579 children); here only the tabular data are used (780 children), so the numbers are related, not the same experiment.
- Missing inputs: numbers get the training median, categories a 'missing' level.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

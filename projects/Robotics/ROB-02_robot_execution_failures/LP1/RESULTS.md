# ROB-02: Robot execution failures, LP1: failures in approach to grasp position

Run 2026-12-13 06:27 (0.4 min). 88 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Lopes L.S., Camarinha-Matos L.M. (1998). Feature transformation strategies for a robot learning problem. In Liu H., Motoda H. (eds), Feature Extraction, Construction and Selection, Springer, 375-391

## What was done, in order

1. **Split.** One random split (seed 0): 70 training items and 18 test items (90 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.3857; 4 of 5 models beat it. Cognitive diversity of the 6 pairs, sorted: the knee is at pair 3 of 6; 4 candidates; kept (the candidates (knee only, no performance cut)): A = logistic regression, B = SVM (RBF kernel), C = XGBoost, D = neural network (MLP). The best single model (XGBoost) is among them.
   Every group of two or more of them x 6 types = 66 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **XGBoost** (score form): training 0.8143, test **0.7222**.
- CFA's choice (chosen on training): **ASC of CD** (XGBoost, neural network (MLP)): training 0.8286, test **0.7778**.
- No skill on the test part (the training class shares): 0.3889.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0000, +0.1667]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.7222 (SVM (RBF kernel)), best combination 0.8889 (WRCDS of BC).
- Over all 11 splits: CFA's choice ahead in **2**, tied in 4, behind in 5; mean difference **-0.0404** (sd 0.0827); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.83, p = 0.427: **no gain shown**.
- Reference without the selection (all 4 models, 66 combinations): CFA's choice ASC of xgb+mlp, test 0.7778; difference [+0.0000, +0.1667]: no gain shown.

On the test part, 20 of 66 combinations score better than the best single model, and 21 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 4 of 11 | 2 of 11 |
| Diversity strength | 3 of 11 | 3 of 11 |
| Performance | 4 of 11 | 4 of 11 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.7222 (xgb (ASC)) | mean 0.8081, range 0.7222 to 0.8889 |
| CFA's choice, test | 0.7778 (ASC of xgb+mlp) | mean 0.7677, range 0.6111 to 0.8889 |
| CFA minus best single | +0.0556, 95% CI [+0.0000, +0.1667] | mean -0.0404, sd 0.0827, range -0.2222 to +0.0556 |
| Verdict | no gain shown | CFA ahead in 2, tied in 4, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 10, worse: 1 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.83, p = 0.427: no gain shown |

Between splits the best single model's test accuracy moved over 0.1667 and the difference over 0.2778 (one split's 95% interval is 0.2273 wide on average). The best single model was among the selected models in 7 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | xgb (ASC): 0.7222 | yes | ASC of xgb+mlp | 0.7778 | +0.0556 [+0.0000, +0.1667] | no gain shown | 3 of 6 | 30% |
| 1 | xgb (ASC): 0.7778 | no | ARC of lr+mlp | 0.7222 | -0.0556 [-0.3333, +0.1667] | no gain shown | 2 of 6 | 21% |
| 2 | xgb (ASC): 0.8333 | yes | ASC of lr+xgb | 0.7778 | -0.0556 [-0.1667, +0.0000] | no gain shown | 7 of 10 | 0% |
| 3 | xgb (ASC): 0.8889 | no | WRCDS of lr+mlp | 0.8889 | +0.0000 [-0.1667, +0.1667] | no gain shown | 2 of 6 | 0% |
| 4 | xgb (ASC): 0.7778 | yes | WSCP of xgb+mlp | 0.7778 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 6% |
| 5 | xgb (ASC): 0.8333 | yes | WSCP of lr+xgb | 0.7222 | -0.1111 [-0.2778, +0.1111] | no gain shown | 5 of 10 | 2% |
| 6 | xgb (ASC): 0.8333 | no | WRCP of lr+svm | 0.6111 | -0.2222 [-0.4444, -0.0556] | worse than the best single model | 1 of 6 | 0% |
| 7 | xgb (ASC): 0.8333 | yes | ASC of xgb+mlp | 0.8333 | +0.0000 [+0.0000, +0.0000] | no gain shown | 6 of 10 | 1% |
| 8 | xgb (ASC): 0.7778 | yes | ASC of xgb+mlp | 0.8333 | +0.0556 [+0.0000, +0.1667] | no gain shown | 3 of 10 | 56% |
| 9 | xgb (ASC): 0.8333 | yes | WRCDS of xgb+mlp | 0.8333 | +0.0000 [+0.0000, +0.0000] | no gain shown | 3 of 6 | 5% |
| 10 | xgb (ASC): 0.7778 | no | WRCP of lr+svm | 0.6667 | -0.1111 [-0.3333, +0.0556] | no gain shown | 1 of 6 | 0% |

## Beside the paper's numbers

| | Value |
|---|---|
| Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked | not checked |
| Ours: best single, chosen on training (test part) | 0.7222 |
| Ours: CFA's choice, chosen on training (test part) | 0.7778 |
| Ours over 11 splits: best single, mean | 0.8081 |
| Ours over 11 splits: CFA's choice, mean | 0.7677 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of xgb | 0.8143 | 0.7222 | [0.5000, 0.8889] | - |
| cfa | ASC of xgb, mlp | 0.8286 | 0.7778 | [0.5556, 0.9444] | [+0.0000, +0.1667] no gain shown |
| type:ASC | ASC of xgb, mlp | 0.8286 | 0.7778 | [0.5556, 0.9444] | [+0.0000, +0.1667] no gain shown |
| type:ARC | ARC of xgb, mlp | 0.7714 | 0.7222 | [0.5000, 0.8889] | [-0.1667, +0.1667] no gain shown |
| type:WSCDS | WSCDS of xgb, mlp | 0.8286 | 0.7778 | [0.5556, 0.9444] | [+0.0000, +0.1667] no gain shown |
| type:WRCDS | WRCDS of xgb, mlp | 0.8286 | 0.6667 | [0.4444, 0.8889] | [-0.1667, +0.0000] no gain shown |
| type:WSCP | WSCP of xgb, mlp | 0.8286 | 0.7222 | [0.5000, 0.8889] | [+0.0000, +0.0000] no gain shown |
| type:WRCP | WRCP of xgb, mlp | 0.7571 | 0.7222 | [0.5000, 0.8889] | [-0.1667, +0.1667] no gain shown |
| k2 | ASC of xgb, mlp | 0.8286 | 0.7778 | [0.5556, 0.9444] | [+0.0000, +0.1667] no gain shown |
| k3 | ASC of lr, xgb, mlp | 0.8143 | 0.7778 | [0.5556, 0.9444] | [+0.0000, +0.1667] no gain shown |
| k4 | WRCDS of lr, svm, xgb, mlp | 0.7714 | 0.7222 | [0.5000, 0.8889] | [-0.2222, +0.2222] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| logistic regression | linear | 0.7000 | 0.7000 | 0.6111 | 0.6111 | yes | A | 0.0 |
| nearest neighbours | neighbours | 0.3714 | 0.3714 | 0.3333 | 0.3333 | no |  | 0.3 |
| SVM (RBF kernel) | kernel | 0.6000 | 0.6000 | 0.7222 | 0.7222 | yes | B | 0.0 |
| XGBoost | boosted trees | 0.8143 | 0.8143 | 0.7222 | 0.7222 | yes | C | 0.9 |
| neural network (MLP) | neural network | 0.6714 | 0.6714 | 0.6667 | 0.6667 | yes | D | 2.1 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | svm, mlp | 0.4131 | ASC | +0.0000 |
| AB | lr, svm | 0.3813 | WRCDS | +0.0556 |
| CD | xgb, mlp | 0.2493 | ASC | +0.0556 |
| AC | lr, xgb | 0.2488 | WSCDS | +0.0000 |
| BC | svm, xgb | 0.1839 | WRCDS | +0.1667 |
| AD | lr, mlp | 0.1457 | WSCDS | +0.0000 |

## Notes

- 88 items: tiny, so the test part has about 18 items and one split says little; 10 extra splits.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

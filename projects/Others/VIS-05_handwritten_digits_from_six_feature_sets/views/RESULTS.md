# VIS-05: Handwritten digits, one model per feature set (six views)

Run 2026-12-13 22:54 (16.21 min). 2,000 rows. Measure: accuracy (higher is better). Phase 2: five very different models, selection by the knee of cognitive diversity only.

Paper to compare with: Jain A.K., Duin R.P.W., Mao J. (2000). Statistical pattern recognition: a review. IEEE Transactions on Pattern Analysis and Machine Intelligence 22(1), 4-37 (Section 6.4)

## What was done, in order

1. **Split.** One random split (seed 0): 1,600 training items and 400 test items (649 inputs).
2. **Score.** 6 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of accuracy: 0.1000; 6 of 6 models beat it. Cognitive diversity of the 15 pairs, sorted: the knee is at pair 6 of 15; 6 candidates; kept (the candidates (knee only, no performance cut)): A = fou, B = fac, C = kar, D = pix, E = zer, F = mor. The best single model (pix) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **pix** (score form): training 0.9775, test **0.9900**.
- CFA's choice (chosen on training): **WRCP of ABCDEF** (fou, fac, kar, pix, zer, mor): training 0.9869, test **0.9875**.
- No skill on the test part (the training class shares): 0.1000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0100, +0.0050]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9900 (pix), best combination 0.9975 (ASC of ACDE).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 2, behind in 3; mean difference **+0.0020** (sd 0.0057); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.62, p = 0.551: **no gain shown**.
- Reference without the selection (all 6 models, 342 combinations): CFA's choice WRCP of fou+fac+kar+pix+zer+mor, test 0.9875; difference [-0.0100, +0.0050]: no gain shown.

On the test part, 66 of 342 combinations score better than the best single model, and 147 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 11 of 57 | 9 of 57 |
| Diversity strength | 21 of 57 | 5 of 57 |
| Performance | 13 of 57 | 7 of 57 |

## One split or 11

Why small data sets get extra splits: the same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9900 (pix (ASC)) | mean 0.9811, range 0.9600 to 0.9925 |
| CFA's choice, test | 0.9875 (WRCP of fou+fac+kar+pix+zer+mor) | mean 0.9832, range 0.9625 to 0.9950 |
| CFA minus best single | -0.0025, 95% CI [-0.0100, +0.0050] | mean +0.0020, sd 0.0057, range -0.0075 to +0.0125 |
| Verdict | no gain shown | CFA ahead in 6, tied in 2, behind in 3 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.62, p = 0.551: no gain shown |

Between splits the best single model's test accuracy moved over 0.0325 and the difference over 0.0200 (one split's 95% interval is 0.0173 wide on average). The best single model was among the selected models in 10 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | pix (ASC): 0.9900 | yes | WRCP of fou+fac+kar+pix+zer+mor | 0.9875 | -0.0025 [-0.0100, +0.0050] | no gain shown | 6 of 15 | 19% |
| 1 | pix (ASC): 0.9725 | yes | ASC of fou+fac+kar+pix+mor | 0.9825 | +0.0100 [+0.0000, +0.0250] | no gain shown | 6 of 15 | 60% |
| 2 | pix (ASC): 0.9600 | yes | ARC of fac+kar+pix+mor | 0.9625 | +0.0025 [-0.0100, +0.0150] | no gain shown | 10 of 15 | 53% |
| 3 | pix (ASC): 0.9775 | yes | WSCDS of fac+pix+mor | 0.9775 | +0.0000 [-0.0100, +0.0100] | no gain shown | 2 of 15 | 17% |
| 4 | pix (ASC): 0.9900 | yes | ARC of fac+pix+zer+mor | 0.9825 | -0.0075 [-0.0175, +0.0000] | no gain shown | 12 of 15 | 7% |
| 5 | pix (ASC): 0.9825 | yes | WSCP of fou+fac+kar+zer+mor | 0.9950 | +0.0125 [+0.0025, +0.0250] | beat the best single model | 10 of 15 | 44% |
| 6 | pix (ASC): 0.9825 | yes | ASC of fac+pix+mor | 0.9875 | +0.0050 [-0.0050, +0.0150] | no gain shown | 6 of 15 | 49% |
| 7 | pix (ASC): 0.9775 | yes | WSCP of fac+pix+mor | 0.9800 | +0.0025 [-0.0050, +0.0100] | no gain shown | 2 of 15 | 12% |
| 8 | pix (ASC): 0.9925 | yes | WSCP of fou+fac+pix+mor | 0.9925 | +0.0000 [-0.0075, +0.0075] | no gain shown | 7 of 15 | 6% |
| 9 | pix (ASC): 0.9850 | no | WSCP of fac+kar+mor | 0.9825 | -0.0025 [-0.0075, +0.0000] | no gain shown | 2 of 15 | 0% |
| 10 | pix (ASC): 0.9825 | yes | ASC of fou+fac+kar+pix+zer+mor | 0.9850 | +0.0025 [+0.0000, +0.0075] | no gain shown | 6 of 15 | 30% |

## Beside the paper's numbers

| | Value |
|---|---|
| Jain et al. 2000, best overall error (trained combiner over the six feature sets; 500 training, 1,000 test) | 0.015 |
| Reproduced here: their set-up (500 training, 1,000 test), CFA over the six views | 2.60% error |
| Reproduced here: ... best single view model | 4.30% error (fac) |
| Reproduced here: ... best single model on all inputs pooled | 3.30% error (xgb) |
| Reproduced here: ... CFA over the five models on all inputs pooled | 1.60% error |
| Ours: best single, chosen on training (test part) | 0.9900 |
| Ours: CFA's choice, chosen on training (test part) | 0.9875 |
| Ours over 11 splits: best single, mean | 0.9811 |
| Ours over 11 splits: CFA's choice, mean | 0.9832 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of pix | 0.9775 | 0.9900 | [0.9775, 0.9975] | - |
| cfa | WRCP of fou, fac, kar, pix, zer, mor | 0.9869 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |
| type:ASC | ASC of fac, pix, mor | 0.9856 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| type:ARC | ARC of fac, pix, zer, mor | 0.9862 | 0.9825 | [0.9675, 0.9925] | [-0.0200, +0.0025] no gain shown |
| type:WSCDS | WSCDS of fou, fac, kar, mor | 0.9850 | 0.9900 | [0.9800, 0.9975] | [-0.0100, +0.0100] no gain shown |
| type:WRCDS | WRCDS of fou, fac, kar, zer, mor | 0.9850 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |
| type:WSCP | WSCP of fou, fac, pix, mor | 0.9856 | 0.9900 | [0.9800, 0.9975] | [-0.0100, +0.0100] no gain shown |
| type:WRCP | WRCP of fou, fac, kar, pix, zer, mor | 0.9869 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |
| k2 | ASC of fac, mor | 0.9806 | 0.9875 | [0.9750, 0.9975] | [-0.0151, +0.0100] no gain shown |
| k3 | ASC of fac, pix, mor | 0.9856 | 0.9850 | [0.9725, 0.9950] | [-0.0150, +0.0050] no gain shown |
| k4 | ARC of fac, pix, zer, mor | 0.9862 | 0.9825 | [0.9675, 0.9925] | [-0.0200, +0.0025] no gain shown |
| k5 | ARC of fou, fac, kar, zer, mor | 0.9856 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |
| k6 | WRCP of fou, fac, kar, pix, zer, mor | 0.9869 | 0.9875 | [0.9750, 0.9975] | [-0.0100, +0.0050] no gain shown |

## Every model

Training = out-of-fold accuracy; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| fou |  | 0.8319 | 0.8319 | 0.8350 | 0.8350 | yes | A | 20.3 |
| fac |  | 0.9744 | 0.9744 | 0.9775 | 0.9775 | yes | B | 24.0 |
| kar |  | 0.9712 | 0.9712 | 0.9825 | 0.9825 | yes | C | 15.0 |
| pix |  | 0.9775 | 0.9775 | 0.9900 | 0.9900 | yes | D | 13.8 |
| zer |  | 0.8350 | 0.8350 | 0.8400 | 0.8400 | yes | E | 15.6 |
| mor |  | 0.7569 | 0.7569 | 0.7350 | 0.7350 | yes | F | 7.7 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| macro F1 | fou, fac, kar, pix, zer, mor | pix (ASC): 0.9900 | WRCP of fou+fac+kar+pix+zer+mor: 0.9876 | [-0.0111, +0.0059] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | fac, pix | 0.8421 | WSCDS | +0.0025 |
| AD | fou, pix | 0.7550 | WSCDS | +0.0025 |
| DF | pix, mor | 0.5906 | WSCP | -0.0075 |
| DE | pix, zer | 0.5611 | WSCDS | +0.0000 |
| CD | kar, pix | 0.5351 | ASC | +0.0000 |
| BF | fac, mor | 0.3737 | ASC | +0.0100 |
| BC | fac, kar | 0.3195 | ASC | +0.0025 |
| BE | fac, zer | 0.2946 | WSCP | -0.0025 |
| AC | fou, kar | 0.2769 | WRCDS | +0.0075 |
| AE | fou, zer | 0.2590 | WRCP | +0.0425 |
| EF | zer, mor | 0.2518 | WSCP | -0.0050 |
| CF | kar, mor | 0.2507 | WSCP | -0.0050 |
| AF | fou, mor | 0.2450 | ASC | +0.0375 |
| AB | fou, fac | 0.1725 | WSCDS | +0.0050 |
| CE | kar, zer | 0.0307 | WSCP | +0.0025 |

## Notes

- Two designs on the same splits (seed 0 and 1-10): pooled/ (five models on all 649 inputs) and views/ (one model per feature set, the best of the five on the training part). The project's RESULTS.md compares them.
- Model kept per feature set, main split: Fourier coefficients xgb, profile correlations lr, Karhunen-Loeve coefficients svm, pixel averages svm, Zernike moments svm, morphological features mlp

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

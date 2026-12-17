# CYB-15: Anomalies without labels, ten detectors, 47 data sets

Run 2026-12-14 18:56 (0.46 min). 345,175 rows. Measure: mean AUC per group (higher is better). 10 ready-made scoring systems.

Paper to compare with: Han S., Hu X., Huang H., Jiang M., Zhao Y. (2022). ADBench: anomaly detection benchmark. NeurIPS Datasets and Benchmarks

## What was done, in order

1. **Split.** One random split (seed 0): 185 training and 50 test scored parts (five per data set); none is divided.
2. **Score.** Ten unsupervised detectors (PyOD's default settings), fitted without labels. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the scored parts (five per data set), then averaged.
3. **Choose (training part only).** Chance level of mean AUC per group: 0.5039; 10 of 10 models beat it. Cognitive diversity of the 45 pairs, sorted: the knee is at pair 7 of 45; 8 candidates; kept (the best performers of the candidates): A = isolation forest, B = PCA, C = CBLOF, D = HBOS, E = COPOD, F = ECOD. The best single model (isolation forest) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples of its 10 groups of items that belong together).
6. **Extra splits** (ten more random splits of the data sets). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **isolation forest** (score form): training 0.7397, test **0.8437**.
- CFA's choice (chosen on training): **WSCDS of ACE** (isolation forest, CBLOF, COPOD): training 0.7503, test **0.8552**.
- No skill on the test part (random scores): 0.5121.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0020, +0.0216]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8540 (CBLOF), best combination 0.8576 (WSCDS of CE).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0230** (sd 0.0187); corrected resampled t-test (Nadeau & Bengio 2003): t = 2.04, p = 0.068: **no gain shown**.

On the test part, 168 of 342 combinations score better than the best single model, and 73 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 28 of 57 | 29 of 57 |
| Diversity strength | 29 of 57 | 25 of 57 |
| Performance | 28 of 57 | 29 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8437 (isolation forest (ASC)) | mean 0.7534, range 0.6712 to 0.8437 |
| CFA's choice, test | 0.8552 (WSCDS of isolation forest+CBLOF+COPOD) | mean 0.7764, range 0.6753 to 0.8552 |
| CFA minus best single | +0.0115, 95% CI [+0.0020, +0.0216] | mean +0.0230, sd 0.0187, range +0.0028 to +0.0622 |
| Verdict | beat the best single model | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | beat the best single model | beat: 3, no gain shown: 8, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 2.04, p = 0.068: no gain shown |

Between splits the best single model's test mean AUC per group moved over 0.1725 and the difference over 0.0594 (one split's 95% interval is 0.0656 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | isolation forest (ASC): 0.8437 | yes | WSCDS of isolation forest+CBLOF+COPOD | 0.8552 | +0.0115 [+0.0020, +0.0216] | beat the best single model | 7 of 45 | 49% |
| 1 | isolation forest (ASC): 0.7399 | yes | WSCDS of isolation forest+nearest neighbours+CBLOF+ECOD | 0.7565 | +0.0166 [-0.0247, +0.0548] | no gain shown | 7 of 45 | 60% |
| 2 | isolation forest (ASC): 0.6712 | yes | WSCDS of isolation forest+nearest neighbours+CBLOF | 0.6753 | +0.0041 [-0.0335, +0.0347] | no gain shown | 8 of 45 | 84% |
| 3 | isolation forest (ASC): 0.8220 | yes | WSCP of isolation forest+nearest neighbours+CBLOF | 0.8499 | +0.0278 [-0.0032, +0.0658] | no gain shown | 7 of 45 | 91% |
| 4 | CBLOF (ASC): 0.7266 | yes | WSCDS of isolation forest+CBLOF | 0.7888 | +0.0622 [+0.0079, +0.1233] | beat the best single model | 9 of 45 | 100% |
| 5 | isolation forest (ASC): 0.7418 | yes | WSCP of isolation forest+nearest neighbours+CBLOF | 0.7696 | +0.0278 [-0.0051, +0.0662] | no gain shown | 6 of 45 | 95% |
| 6 | isolation forest (ASC): 0.6924 | yes | WSCDS of isolation forest+CBLOF+COPOD | 0.6952 | +0.0028 [-0.0169, +0.0197] | no gain shown | 10 of 45 | 13% |
| 7 | isolation forest (ASC): 0.7736 | yes | WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD | 0.7908 | +0.0172 [-0.0060, +0.0384] | no gain shown | 8 of 45 | 56% |
| 8 | isolation forest (ASC): 0.7736 | yes | WSCP of isolation forest+nearest neighbours | 0.7940 | +0.0204 [-0.0230, +0.0671] | no gain shown | 6 of 45 | 88% |
| 9 | CBLOF (ASC): 0.7721 | yes | WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD | 0.8235 | +0.0514 [+0.0146, +0.1013] | beat the best single model | 7 of 45 | 100% |
| 10 | isolation forest (ASC): 0.7301 | yes | WSCDS of isolation forest+CBLOF+COPOD | 0.7412 | +0.0111 [-0.0117, +0.0291] | no gain shown | 6 of 45 | 37% |

## Beside the paper's numbers

| | Value |
|---|---|
| ADBench, isolation forest, mean AUC over the 47 sets | 0.7617 |
| ADBench, nearest neighbours, mean AUC over the 47 sets | 0.6987 |
| ADBench, local outlier factor, mean AUC over the 47 sets | 0.615 |
| ADBench, one-class SVM, mean AUC over the 47 sets | 0.6998 |
| ADBench, PCA, mean AUC over the 47 sets | 0.736 |
| ADBench, CBLOF, mean AUC over the 47 sets | 0.7447 |
| ADBench, HBOS, mean AUC over the 47 sets | 0.7404 |
| ADBench, LODA, mean AUC over the 47 sets | 0.6493 |
| ADBench, COPOD, mean AUC over the 47 sets | 0.7439 |
| ADBench, ECOD, mean AUC over the 47 sets | 0.7395 |
| Reproduced here: isolation forest, mean AUC over the 47 sets (paper 0.762) | 0.762 |
| Reproduced here: nearest neighbours, mean AUC over the 47 sets (paper 0.699) | 0.72 |
| Reproduced here: local outlier factor, mean AUC over the 47 sets (paper 0.615) | 0.651 |
| Reproduced here: one-class SVM, mean AUC over the 47 sets (paper 0.700) | 0.694 |
| Reproduced here: PCA, mean AUC over the 47 sets (paper 0.736) | 0.734 |
| Reproduced here: CBLOF, mean AUC over the 47 sets (paper 0.745) | 0.753 |
| Reproduced here: HBOS, mean AUC over the 47 sets (paper 0.740) | 0.745 |
| Reproduced here: LODA, mean AUC over the 47 sets (paper 0.649) | 0.753 |
| Reproduced here: COPOD, mean AUC over the 47 sets (paper 0.744) | 0.746 |
| Reproduced here: ECOD, mean AUC over the 47 sets (paper 0.740) | 0.741 |
| Reproduced here: average of all ten | 0.769 |
| Reproduced here: best single, chosen on other sets | 0.7532 |
| Reproduced here: CFA, chosen on other sets | 0.7764 |
| Reproduced here: best single detector, chosen on other sets | 0.7532 |
| Reproduced here: CFA's choice, chosen on other sets | 0.7764 |
| Ours: best single, chosen on training (test part) | 0.8437 |
| Ours: CFA's choice, chosen on training (test part) | 0.8552 |
| Ours over 11 splits: best single, mean | 0.7534 |
| Ours over 11 splits: CFA's choice, mean | 0.7764 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of isolation forest | 0.7397 | 0.8437 | [0.7319, 0.9318] | - |
| cfa | WSCDS of isolation forest, CBLOF, COPOD | 0.7503 | 0.8552 | [0.7491, 0.9358] | [+0.0020, +0.0216] beat the best single model |
| type:ASC | ASC of isolation forest, CBLOF | 0.7498 | 0.8547 | [0.7552, 0.9322] | [-0.0036, +0.0286] no gain shown |
| type:ARC | ARC of isolation forest, CBLOF, HBOS | 0.7460 | 0.8540 | [0.7590, 0.9313] | [-0.0029, +0.0292] no gain shown |
| type:WSCDS | WSCDS of isolation forest, CBLOF, COPOD | 0.7503 | 0.8552 | [0.7491, 0.9358] | [+0.0020, +0.0216] beat the best single model |
| type:WRCDS | WRCDS of isolation forest, CBLOF, HBOS | 0.7455 | 0.8522 | [0.7553, 0.9309] | [-0.0048, +0.0255] no gain shown |
| type:WSCP | WSCP of isolation forest, CBLOF | 0.7497 | 0.8546 | [0.7549, 0.9322] | [-0.0035, +0.0283] no gain shown |
| type:WRCP | WRCP of isolation forest, CBLOF, HBOS | 0.7457 | 0.8540 | [0.7590, 0.9313] | [-0.0032, +0.0294] no gain shown |
| k2 | ASC of isolation forest, CBLOF | 0.7498 | 0.8547 | [0.7552, 0.9322] | [-0.0036, +0.0286] no gain shown |
| k3 | WSCDS of isolation forest, CBLOF, COPOD | 0.7503 | 0.8552 | [0.7491, 0.9358] | [+0.0020, +0.0216] beat the best single model |
| k4 | WSCDS of isolation forest, CBLOF, HBOS, COPOD | 0.7479 | 0.8534 | [0.7489, 0.9339] | [+0.0013, +0.0193] beat the best single model |
| k5 | WSCDS of isolation forest, CBLOF, HBOS, COPOD, ECOD | 0.7458 | 0.8501 | [0.7391, 0.9367] | [-0.0030, +0.0172] no gain shown |
| k6 | WSCDS of isolation forest, PCA, CBLOF, HBOS, COPOD, ECOD | 0.7426 | 0.8459 | [0.7257, 0.9378] | [-0.0126, +0.0165] no gain shown |

## Every model

The mean AUC per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| isolation forest |  | 0.7397 | 0.7397 | 0.8437 | 0.8437 | yes | A | 0.0 |
| nearest neighbours |  | 0.6893 | 0.6893 | 0.8349 | 0.8349 | yes |  | 0.0 |
| local outlier factor |  | 0.6248 | 0.6248 | 0.7471 | 0.7471 | yes |  | 0.0 |
| one-class SVM |  | 0.6723 | 0.6723 | 0.7752 | 0.7752 | yes |  | 0.0 |
| PCA |  | 0.7087 | 0.7087 | 0.8298 | 0.8298 | yes | B | 0.0 |
| CBLOF |  | 0.7260 | 0.7260 | 0.8540 | 0.8540 | yes | C | 0.0 |
| HBOS |  | 0.7232 | 0.7232 | 0.8251 | 0.8251 | yes | D | 0.0 |
| LODA |  | 0.7297 | 0.7297 | 0.8396 | 0.8396 | yes |  | 0.0 |
| COPOD |  | 0.7223 | 0.7223 | 0.8321 | 0.8321 | yes | E | 0.0 |
| ECOD |  | 0.7197 | 0.7197 | 0.8201 | 0.8201 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BD | PCA, HBOS | 0.1634 | WRCDS | +0.0031 |
| AB | isolation forest, PCA | 0.1553 | WSCP | -0.0063 |
| BF | PCA, ECOD | 0.1473 | WSCP | +0.0006 |
| BE | PCA, COPOD | 0.1425 | WSCP | +0.0054 |
| CD | CBLOF, HBOS | 0.1402 | WRCP | -0.0008 |
| BC | PCA, CBLOF | 0.1369 | WSCP | -0.0105 |
| CF | CBLOF, ECOD | 0.1343 | WSCDS | -0.0028 |
| CE | CBLOF, COPOD | 0.1308 | WSCP | +0.0015 |
| AC | isolation forest, CBLOF | 0.1266 | ASC | +0.0007 |
| DF | HBOS, ECOD | 0.0811 | WSCDS | +0.0087 |
| AF | isolation forest, ECOD | 0.0767 | WSCDS | -0.0057 |
| DE | HBOS, COPOD | 0.0737 | WSCDS | +0.0040 |
| AE | isolation forest, COPOD | 0.0718 | WSCDS | -0.0004 |
| AD | isolation forest, HBOS | 0.0708 | WSCP | -0.0015 |
| EF | COPOD, ECOD | 0.0469 | WRCDS | -0.0020 |

## All 47 data sets

Mean AUC over the 47 sets, each set counting once. For each fifth of the sets, the choices were made on the other four fifths, so no label of a set was used for it.

| | Mean AUC, 47 sets | Paper (Table D4) | Best of the ten in |
|---|---|---|---|
| isolation forest | 0.7618 | 0.7617 | 7 sets |
| nearest neighbours | 0.7203 | 0.6987 | 10 sets |
| local outlier factor | 0.6508 | 0.6150 | 4 sets |
| one-class SVM | 0.6942 | 0.6998 | 1 sets |
| PCA | 0.7344 | 0.7360 | 4 sets |
| CBLOF | 0.7533 | 0.7447 | 5 sets |
| HBOS | 0.7448 | 0.7404 | 4 sets |
| LODA | 0.7531 | 0.6493 | 0 sets |
| COPOD | 0.7457 | 0.7439 | 7 sets |
| ECOD | 0.7410 | 0.7395 | 5 sets |
| average of all ten (scaled scores) | 0.7690 | - | - |
| best single detector, chosen on the other sets | 0.7532 | - | - |
| **CFA's choice, chosen on the other sets** | **0.7764** | - | - |
| the best detector of each set, if its labels were known | 0.8242 | - | - |

CFA minus the best single detector: +0.0232, 95% interval [+0.0103, +0.0388] (1,000 resamples of the sets); better on 37, worse on 9 of 47 sets. CFA's choices: WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD; WSCDS of isolation forest+CBLOF+COPOD; WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD; WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD; WSCDS of isolation forest+nearest neighbours+CBLOF+COPOD. Every set: `by_set.csv`.

## Notes

- Five 70/30 splits of each of the 47 sets; a set's five test parts stay on the same side of the split.
- The paper enlarges sets below 1,000 rows by drawing rows again; here they keep their size, so no row is scored by a detector that was fitted on a copy of it.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

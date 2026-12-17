# BIO-17: Accuracy of CASP14 server models from 68 estimation groups (pearson)

Run 2026-12-14 20:14 (0.03 min). 9,498 rows. Measure: mean Pearson correlation per group (higher is better). 68 ready-made scoring systems.

Paper to compare with: Kwon S., Won J., Kryshtafovych A., Seok C. (2021). Assessment of protein model structure accuracy estimation in CASP14: old and new challenges. Proteins 89(12), 1940-1948

## What was done, in order

1. **Split.** One random split (seed 0): 45 training and 12 test targets; none is divided.
2. **Score.** Global accuracy estimates of 68 CASP14 estimation (EMA) groups for each stage-2 server model; a missing estimate (0.6% of them) is the mean of the groups that scored the model. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the targets, then averaged.
3. **Choose (training part only).** Chance level of mean Pearson correlation per group: 0.0033; 67 of 68 models beat it. Cognitive diversity of the 2211 pairs, sorted: the knee is at pair 212 of 2211; 62 candidates; kept (the best performers of the candidates): A = QA075, B = QA198, C = QA214, D = QA263, E = QA433, F = QA446. The best single model (QA263) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the targets). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **QA263** (score form): training 0.8531, test **0.9372**.
- CFA's choice (chosen on training): **WSCP of DF** (QA263, QA446): training 0.8646, test **0.9268**.
- No skill on the test part (random scores): -0.0134.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0309, +0.0031]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.9372 (QA263), best combination 0.9302 (WSCP of AD).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0031** (sd 0.0107); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.48, p = 0.643: **no gain shown**.

On the test part, 0 of 342 combinations score better than the best single model, and 75 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 57 | 0 of 57 |
| Diversity strength | 0 of 57 | 0 of 57 |
| Performance | 0 of 57 | 0 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.9372 (QA263 (ASC)) | mean 0.8825, range 0.8097 to 0.9372 |
| CFA's choice, test | 0.9268 (WSCP of QA263+QA446) | mean 0.8855, range 0.8054 to 0.9351 |
| CFA minus best single | -0.0104, 95% CI [-0.0309, +0.0031] | mean +0.0031, sd 0.0107, range -0.0113 to +0.0232 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.48, p = 0.643: no gain shown |

Between splits the best single model's test mean Pearson correlation per group moved over 0.1275 and the difference over 0.0345 (one split's 95% interval is 0.0372 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | QA263 (ASC): 0.9372 | yes | WSCP of QA263+QA446 | 0.9268 | -0.0104 [-0.0309, +0.0031] | no gain shown | 212 of 2211 | 0% |
| 1 | QA263 (ASC): 0.9180 | yes | WSCDS of QA024+QA263+QA446 | 0.9261 | +0.0080 [-0.0103, +0.0352] | no gain shown | 217 of 2278 | 32% |
| 2 | QA263 (ASC): 0.9011 | yes | WSCP of QA198+QA263+QA446 | 0.9045 | +0.0034 [-0.0102, +0.0209] | no gain shown | 324 of 2278 | 4% |
| 3 | QA263 (ASC): 0.8097 | yes | WSCP of QA263+QA446 | 0.8054 | -0.0043 [-0.0125, +0.0045] | no gain shown | 285 of 2278 | 0% |
| 4 | QA263 (ASC): 0.8761 | yes | WSCP of QA263+QA446+QA460 | 0.8648 | -0.0113 [-0.0403, +0.0107] | no gain shown | 309 of 2278 | 1% |
| 5 | QA263 (ASC): 0.9207 | yes | WSCP of QA263+QA446 | 0.9275 | +0.0068 [-0.0082, +0.0196] | no gain shown | 249 of 2278 | 7% |
| 6 | QA263 (ASC): 0.8212 | yes | WSCP of QA263+QA446 | 0.8383 | +0.0171 [+0.0016, +0.0369] | beat the best single model | 329 of 2278 | 14% |
| 7 | QA263 (ASC): 0.8778 | yes | WSCP of QA263+QA446+QA460 | 0.8774 | -0.0004 [-0.0079, +0.0075] | no gain shown | 295 of 2211 | 2% |
| 8 | QA263 (ASC): 0.9188 | yes | ASC of QA024+QA263+QA446 | 0.9245 | +0.0057 [-0.0235, +0.0387] | no gain shown | 308 of 2278 | 10% |
| 9 | QA263 (ASC): 0.8147 | yes | WSCP of QA263+QA446+QA460 | 0.8106 | -0.0041 [-0.0379, +0.0178] | no gain shown | 299 of 2278 | 8% |
| 10 | QA263 (ASC): 0.9119 | yes | WSCP of QA263+QA446 | 0.9351 | +0.0232 [+0.0089, +0.0427] | beat the best single model | 251 of 2278 | 23% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: QA263 alone, mean over all 57 targets | 0.8708 |
| Reproduced here: QA446 alone, mean over all 57 targets | 0.8601 |
| Reproduced here: QA075 alone, mean over all 57 targets | 0.8453 |
| Reproduced here: QA214 alone, mean over all 57 targets | 0.8402 |
| Reproduced here: QA433 alone, mean over all 57 targets | 0.8392 |
| Reproduced here: best single group, chosen on other targets (five folds), mean over all targets | 0.8708 |
| Reproduced here: CFA's choice, chosen on other targets (five folds), mean over all targets | 0.8733 |
| Ours: best single, chosen on training (test part) | 0.9372 |
| Ours: CFA's choice, chosen on training (test part) | 0.9268 |
| Ours over 11 splits: best single, mean | 0.8825 |
| Ours over 11 splits: CFA's choice, mean | 0.8855 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of QA263 | 0.8531 | 0.9372 | [0.9103, 0.9604] | - |
| cfa | WSCP of QA263, QA446 | 0.8646 | 0.9268 | [0.8870, 0.9574] | [-0.0309, +0.0031] no gain shown |
| type:ASC | ASC of QA263, QA446 | 0.8646 | 0.9268 | [0.8870, 0.9574] | [-0.0309, +0.0031] no gain shown |
| type:ARC | ARC of QA198, QA214, QA263, QA446 | 0.7608 | 0.7964 | [0.7401, 0.8485] | [-0.2014, -0.0844] worse than the best single model |
| type:WSCDS | WSCDS of QA263, QA446 | 0.8641 | 0.9238 | [0.8815, 0.9559] | [-0.0371, +0.0021] no gain shown |
| type:WRCDS | WRCDS of QA198, QA214, QA263, QA446 | 0.7614 | 0.7977 | [0.7405, 0.8495] | [-0.2009, -0.0822] worse than the best single model |
| type:WSCP | WSCP of QA263, QA446 | 0.8646 | 0.9268 | [0.8870, 0.9574] | [-0.0309, +0.0031] no gain shown |
| type:WRCP | WRCP of QA198, QA214, QA263, QA446 | 0.7607 | 0.7963 | [0.7399, 0.8486] | [-0.2015, -0.0843] worse than the best single model |
| k2 | WSCP of QA263, QA446 | 0.8646 | 0.9268 | [0.8870, 0.9574] | [-0.0309, +0.0031] no gain shown |
| k3 | WSCDS of QA198, QA263, QA446 | 0.8612 | 0.9253 | [0.8921, 0.9519] | [-0.0252, -0.0010] worse than the best single model |
| k4 | WSCP of QA198, QA214, QA263, QA446 | 0.8588 | 0.9252 | [0.8959, 0.9511] | [-0.0225, -0.0016] worse than the best single model |
| k5 | WSCP of QA075, QA198, QA214, QA263, QA446 | 0.8555 | 0.9226 | [0.8954, 0.9483] | [-0.0257, -0.0040] worse than the best single model |
| k6 | WSCDS of QA075, QA198, QA214, QA263, QA433, QA446 | 0.8525 | 0.9196 | [0.8930, 0.9455] | [-0.0290, -0.0068] worse than the best single model |

## Every model

The mean Pearson correlation per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| QA000 |  | 0.6419 | 0.5674 | 0.7017 | 0.5868 | yes |  | 0.0 |
| QA002 |  | 0.6456 | 0.5728 | 0.7034 | 0.5883 | yes |  | 0.0 |
| QA024 |  | 0.8061 | 0.6712 | 0.8516 | 0.6458 | yes |  | 0.0 |
| QA032 |  | 0.8170 | 0.7178 | 0.8995 | 0.7547 | yes |  | 0.0 |
| QA035 |  | 0.8131 | 0.7176 | 0.8915 | 0.7615 | yes |  | 0.0 |
| QA066 |  | 0.5166 | 0.4624 | 0.5537 | 0.4981 | yes |  | 0.0 |
| QA067 |  | 0.6513 | 0.5671 | 0.7239 | 0.5791 | yes |  | 0.0 |
| QA071 |  | 0.5774 | 0.5131 | 0.8519 | 0.7554 | yes |  | 0.0 |
| QA073 |  | 0.6796 | 0.5375 | 0.7574 | 0.6018 | yes |  | 0.0 |
| QA074 |  | 0.7401 | 0.6387 | 0.8041 | 0.6829 | yes |  | 0.0 |
| QA075 |  | 0.8301 | 0.7233 | 0.9026 | 0.7601 | yes | A | 0.0 |
| QA081 |  | 0.6810 | 0.5822 | 0.7253 | 0.5914 | yes |  | 0.0 |
| QA085 |  | 0.6410 | 0.5607 | 0.7464 | 0.6089 | yes |  | 0.0 |
| QA101 |  | 0.5550 | 0.4799 | 0.6571 | 0.5240 | yes |  | 0.0 |
| QA102 |  | 0.6279 | 0.5577 | 0.6758 | 0.5554 | yes |  | 0.0 |
| QA104 |  | 0.6990 | 0.5713 | 0.7268 | 0.5684 | yes |  | 0.0 |
| QA112 |  | 0.6263 | 0.5251 | 0.6781 | 0.5722 | yes |  | 0.0 |
| QA120 |  | 0.7397 | 0.6254 | 0.7843 | 0.6371 | yes |  | 0.0 |
| QA138 |  | 0.4946 | 0.4626 | 0.5598 | 0.5228 | yes |  | 0.0 |
| QA140 |  | 0.8030 | 0.6989 | 0.8939 | 0.7585 | yes |  | 0.0 |
| QA144 |  | 0.6608 | 0.5288 | 0.6901 | 0.5264 | yes |  | 0.0 |
| QA149 |  | 0.7841 | 0.7050 | 0.8643 | 0.7427 | yes |  | 0.0 |
| QA153 |  | 0.6645 | 0.5905 | 0.7395 | 0.6362 | yes |  | 0.0 |
| QA167 |  | 0.7806 | 0.6691 | 0.8245 | 0.6863 | yes |  | 0.0 |
| QA171 |  | 0.6509 | 0.5583 | 0.7292 | 0.5958 | yes |  | 0.0 |
| QA183 |  | 0.7462 | 0.6592 | 0.7027 | 0.6068 | yes |  | 0.0 |
| QA185 |  | 0.4901 | 0.4223 | 0.5515 | 0.4460 | yes |  | 0.0 |
| QA187 |  | 0.8066 | 0.6964 | 0.8909 | 0.7539 | yes |  | 0.0 |
| QA196 |  | 0.4736 | 0.4371 | 0.5071 | 0.4334 | yes |  | 0.0 |
| QA198 |  | 0.8201 | 0.7173 | 0.8938 | 0.7555 | yes | B | 0.0 |
| QA199 |  | 0.6586 | 0.5463 | 0.7115 | 0.5364 | yes |  | 0.0 |
| QA203 |  | 0.6482 | 0.5812 | 0.7692 | 0.6451 | yes |  | 0.0 |
| QA209 |  | 0.7612 | 0.6720 | 0.8145 | 0.6941 | yes |  | 0.0 |
| QA210 |  | 0.6644 | 0.5823 | 0.7844 | 0.6425 | yes |  | 0.0 |
| QA211 |  | 0.7207 | 0.6123 | 0.7563 | 0.5922 | yes |  | 0.0 |
| QA214 |  | 0.8236 | 0.7210 | 0.9022 | 0.7578 | yes | C | 0.0 |
| QA216 |  | 0.7967 | 0.7028 | 0.8940 | 0.7699 | yes |  | 0.0 |
| QA217 |  | 0.4465 | 0.4237 | 0.5753 | 0.5114 | yes |  | 0.0 |
| QA238 |  | 0.6267 | 0.5273 | 0.7295 | 0.5952 | yes |  | 0.0 |
| QA247 |  | 0.6342 | 0.5638 | 0.6866 | 0.5873 | yes |  | 0.0 |
| QA248 |  | 0.6392 | 0.4922 | 0.7109 | 0.5078 | yes |  | 0.0 |
| QA252 |  | 0.7187 | 0.6041 | 0.7916 | 0.6446 | yes |  | 0.0 |
| QA254 |  | 0.6125 | 0.5360 | 0.6113 | 0.5200 | yes |  | 0.0 |
| QA257 |  | 0.7106 | 0.6117 | 0.7568 | 0.6258 | yes |  | 0.0 |
| QA263 |  | 0.8531 | 0.7323 | 0.9372 | 0.7766 | yes | D | 0.0 |
| QA265 |  | 0.7469 | 0.6225 | 0.7866 | 0.6541 | yes |  | 0.0 |
| QA275 |  | 0.7997 | 0.6819 | 0.8947 | 0.7580 | yes |  | 0.0 |
| QA280 |  | 0.6596 | 0.5777 | 0.7224 | 0.6158 | yes |  | 0.0 |
| QA304 |  | 0.5756 | 0.4494 | 0.6279 | 0.4559 | yes |  | 0.0 |
| QA305 |  | -0.0009 | -0.0029 | 0.0490 | 0.0488 | no |  | 0.0 |
| QA309 |  | 0.6380 | 0.5333 | 0.7621 | 0.6157 | yes |  | 0.0 |
| QA313 |  | 0.6467 | 0.5803 | 0.6913 | 0.6066 | yes |  | 0.0 |
| QA317 |  | 0.4869 | 0.4087 | 0.5916 | 0.4965 | yes |  | 0.0 |
| QA319 |  | 0.7105 | 0.6003 | 0.7466 | 0.5918 | yes |  | 0.0 |
| QA325 |  | 0.6037 | 0.5132 | 0.6863 | 0.5531 | yes |  | 0.0 |
| QA339 |  | 0.6969 | 0.6076 | 0.7256 | 0.6019 | yes |  | 0.0 |
| QA346 |  | 0.6417 | 0.5814 | 0.7269 | 0.6209 | yes |  | 0.0 |
| QA351 |  | 0.6147 | 0.5591 | 0.7012 | 0.6060 | yes |  | 0.0 |
| QA364 |  | 0.5826 | 0.5227 | 0.8374 | 0.7399 | yes |  | 0.0 |
| QA379 |  | 0.7879 | 0.6923 | 0.8774 | 0.7482 | yes |  | 0.0 |
| QA391 |  | 0.6465 | 0.5566 | 0.7272 | 0.5688 | yes |  | 0.0 |
| QA403 |  | 0.7124 | 0.6474 | 0.7988 | 0.6971 | yes |  | 0.0 |
| QA406 |  | 0.6609 | 0.5902 | 0.7193 | 0.6203 | yes |  | 0.0 |
| QA409 |  | 0.7637 | 0.6698 | 0.8676 | 0.7310 | yes |  | 0.0 |
| QA429 |  | 0.6525 | 0.5382 | 0.7428 | 0.5803 | yes |  | 0.0 |
| QA433 |  | 0.8231 | 0.7233 | 0.8996 | 0.7694 | yes | E | 0.0 |
| QA446 |  | 0.8507 | 0.7306 | 0.8952 | 0.7582 | yes | F | 0.0 |
| QA460 |  | 0.8059 | 0.7026 | 0.9045 | 0.7599 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | QA198, QA214 | 0.1301 | WSCP | +0.0078 |
| CD | QA214, QA263 | 0.1284 | WSCP | -0.0077 |
| CF | QA214, QA446 | 0.1282 | WSCP | +0.0060 |
| AC | QA075, QA214 | 0.1251 | WSCP | +0.0077 |
| CE | QA214, QA433 | 0.1234 | WSCP | +0.0057 |
| BF | QA198, QA446 | 0.1124 | WSCDS | +0.0149 |
| DF | QA263, QA446 | 0.1023 | WSCP | -0.0104 |
| EF | QA433, QA446 | 0.0934 | WSCDS | +0.0028 |
| AF | QA075, QA446 | 0.0917 | WSCDS | +0.0047 |
| AD | QA075, QA263 | 0.0682 | WSCP | -0.0070 |
| BE | QA198, QA433 | 0.0653 | WSCP | +0.0070 |
| BD | QA198, QA263 | 0.0597 | WSCP | -0.0073 |
| AE | QA075, QA433 | 0.0595 | WSCDS | +0.0028 |
| AB | QA075, QA198 | 0.0580 | WSCP | -0.0016 |
| DE | QA263, QA433 | 0.0505 | WSCDS | -0.0101 |

## Notes

- GDT_TS of the whole target from the official result tables (the one domain's table for single-domain targets).
- A group's global score is taken from its QMODE 1 file, else from its QMODE 2 file.
- Five folds of the targets, choices: WSCP of QA263+QA446; WSCP of QA263+QA446; WSCP of QA263+QA446; WSCP of QA263+QA446; WSCDS of QA024+QA263+QA446.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

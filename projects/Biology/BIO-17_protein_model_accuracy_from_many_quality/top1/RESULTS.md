# BIO-17: Accuracy of CASP14 server models from 68 estimation groups (top1)

Run 2026-12-14 20:15 (0.02 min). 9,498 rows. Measure: mean target of the item scored highest in each group (higher is better). 68 ready-made scoring systems.

Paper to compare with: Kwon S., Won J., Kryshtafovych A., Seok C. (2021). Assessment of protein model structure accuracy estimation in CASP14: old and new challenges. Proteins 89(12), 1940-1948

## What was done, in order

1. **Split.** One random split (seed 0): 45 training and 12 test targets; none is divided.
2. **Score.** Global accuracy estimates of 68 CASP14 estimation (EMA) groups for each stage-2 server model; a missing estimate (0.6% of them) is the mean of the groups that scored the model. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the targets, then averaged.
3. **Choose (training part only).** Chance level of mean target of the item scored highest in each group: 0.4021; 63 of 68 models beat it. Cognitive diversity of the 1953 pairs, sorted: the knee is at pair 208 of 1953; 63 candidates; kept (the best performers of the candidates): A = QA032, B = QA075, C = QA167, D = QA198, E = QA275, F = QA446. The best single model (QA198) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (ten more random splits of the targets). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **QA198** (score form): training 0.5021, test **0.6898**.
- CFA's choice (chosen on training): **WSCDS of DF** (QA198, QA446): training 0.5076, test **0.6711**.
- No skill on the test part (random scores): 0.5574.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0749, +0.0176]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6962 (QA406), best combination 0.6964 (ARC of ABD).
- Over all 11 splits: CFA's choice ahead in **3**, tied in 0, behind in 8; mean difference **-0.0021** (sd 0.0106); corrected resampled t-test (Nadeau & Bengio 2003): t = -0.33, p = 0.746: **no gain shown**.

On the test part, 27 of 342 combinations score better than the best single model, and 50 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 5 of 57 | 6 of 57 |
| Diversity strength | 2 of 57 | 4 of 57 |
| Performance | 5 of 57 | 5 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6898 (QA198 (ASC)) | mean 0.5532, range 0.4838 to 0.6898 |
| CFA's choice, test | 0.6711 (WSCDS of QA198+QA446) | mean 0.5511, range 0.4909 to 0.6711 |
| CFA minus best single | -0.0188, 95% CI [-0.0749, +0.0176] | mean -0.0021, sd 0.0106, range -0.0188 to +0.0190 |
| Verdict | no gain shown | CFA ahead in 3, tied in 0, behind in 8 |
| What each split's own bootstrap would conclude | no gain shown | beat: 1, no gain shown: 10, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = -0.33, p = 0.746: no gain shown |

Between splits the best single model's test mean target of the item scored highest in each group moved over 0.2061 and the difference over 0.0378 (one split's 95% interval is 0.0424 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | QA198 (ASC): 0.6898 | yes | WSCDS of QA198+QA446 | 0.6711 | -0.0188 [-0.0749, +0.0176] | no gain shown | 208 of 1953 | 8% |
| 1 | QA198 (ASC): 0.5640 | yes | ARC of QA198+QA403 | 0.5830 | +0.0190 [+0.0028, +0.0401] | beat the best single model | 233 of 1953 | 91% |
| 2 | QA198 (ASC): 0.6113 | yes | ARC of QA198+QA403 | 0.6074 | -0.0039 [-0.0149, +0.0068] | no gain shown | 181 of 1953 | 27% |
| 3 | QA198 (ASC): 0.5081 | yes | ASC of QA198+QA446 | 0.5037 | -0.0044 [-0.0281, +0.0122] | no gain shown | 232 of 1953 | 0% |
| 4 | QA198 (ASC): 0.5212 | yes | ASC of QA032+QA275+QA460 | 0.5176 | -0.0036 [-0.0287, +0.0163] | no gain shown | 262 of 2080 | 18% |
| 5 | QA198 (ASC): 0.4838 | yes | WSCDS of QA198+QA403+QA446 | 0.4909 | +0.0072 [-0.0289, +0.0392] | no gain shown | 146 of 1953 | 88% |
| 6 | QA198 (ASC): 0.5308 | yes | ASC of QA198+QA275 | 0.5245 | -0.0063 [-0.0195, +0.0005] | no gain shown | 178 of 1891 | 81% |
| 7 | QA198 (ASC): 0.5157 | yes | WRCP of QA032+QA209+QA460 | 0.5250 | +0.0092 [-0.0040, +0.0264] | no gain shown | 245 of 1711 | 94% |
| 8 | QA198 (ASC): 0.5814 | yes | WSCDS of QA075+QA198+QA209+QA460 | 0.5685 | -0.0129 [-0.0319, +0.0041] | no gain shown | 174 of 2016 | 0% |
| 9 | QA198 (ASC): 0.4934 | yes | ASC of QA075+QA209+QA433 | 0.4924 | -0.0010 [-0.0137, +0.0142] | no gain shown | 248 of 1953 | 67% |
| 10 | QA198 (ASC): 0.5857 | yes | ARC of QA198+QA446 | 0.5778 | -0.0078 [-0.0300, +0.0178] | no gain shown | 209 of 1830 | 1% |

## Beside the paper's numbers

| | Value |
|---|---|
| Reproduced here: QA198 alone, mean over all 57 targets | 0.5416 |
| Reproduced here: QA275 alone, mean over all 57 targets | 0.5349 |
| Reproduced here: QA075 alone, mean over all 57 targets | 0.5343 |
| Reproduced here: QA032 alone, mean over all 57 targets | 0.532 |
| Reproduced here: QA187 alone, mean over all 57 targets | 0.5311 |
| Reproduced here: best single group, chosen on other targets (five folds), mean over all targets | 0.5416 |
| Reproduced here: CFA's choice, chosen on other targets (five folds), mean over all targets | 0.5272 |
| Reproduced here: the best model of each target (no estimate can do better), mean GDT_TS | 0.6174 |
| Reproduced here: loss of CFA's choice (best model minus the model it ranks first), chosen on other targets | 0.0903 |
| Reproduced here: loss of the best single group, chosen on other targets | 0.0758 |
| Ours: best single, chosen on training (test part) | 0.6898 |
| Ours: CFA's choice, chosen on training (test part) | 0.6711 |
| Ours over 11 splits: best single, mean | 0.5532 |
| Ours over 11 splits: CFA's choice, mean | 0.5511 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of QA198 | 0.5021 | 0.6898 | [0.5852, 0.7859] | - |
| cfa | WSCDS of QA198, QA446 | 0.5076 | 0.6711 | [0.5759, 0.7660] | [-0.0749, +0.0176] no gain shown |
| type:ASC | ASC of QA198, QA446 | 0.5074 | 0.6714 | [0.5759, 0.7667] | [-0.0747, +0.0179] no gain shown |
| type:ARC | ARC of QA198, QA446 | 0.5054 | 0.6722 | [0.5801, 0.7633] | [-0.0747, +0.0203] no gain shown |
| type:WSCDS | WSCDS of QA198, QA446 | 0.5076 | 0.6711 | [0.5759, 0.7660] | [-0.0749, +0.0176] no gain shown |
| type:WRCDS | WRCDS of QA198, QA446 | 0.5067 | 0.6702 | [0.5777, 0.7623] | [-0.0761, +0.0182] no gain shown |
| type:WSCP | WSCP of QA198, QA446 | 0.5074 | 0.6714 | [0.5759, 0.7667] | [-0.0747, +0.0179] no gain shown |
| type:WRCP | WRCP of QA198, QA446 | 0.5048 | 0.6722 | [0.5801, 0.7633] | [-0.0747, +0.0203] no gain shown |
| k2 | WSCDS of QA198, QA446 | 0.5076 | 0.6711 | [0.5759, 0.7660] | [-0.0749, +0.0176] no gain shown |
| k3 | ARC of QA167, QA198, QA446 | 0.5029 | 0.6751 | [0.5816, 0.7687] | [-0.0699, +0.0225] no gain shown |
| k4 | ARC of QA075, QA167, QA198, QA446 | 0.5023 | 0.6761 | [0.5815, 0.7682] | [-0.0688, +0.0228] no gain shown |
| k5 | WSCDS of QA032, QA167, QA198, QA275, QA446 | 0.4996 | 0.6663 | [0.5724, 0.7628] | [-0.0849, +0.0165] no gain shown |
| k6 | WRCP of QA032, QA075, QA167, QA198, QA275, QA446 | 0.4955 | 0.6732 | [0.5810, 0.7640] | [-0.0715, +0.0199] no gain shown |

## Every model

The mean target of the item scored highest in each group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| QA000 |  | 0.4493 | 0.4493 | 0.5726 | 0.5726 | yes |  | 0.0 |
| QA002 |  | 0.4601 | 0.4601 | 0.5805 | 0.5805 | yes |  | 0.0 |
| QA024 |  | 0.4857 | 0.4857 | 0.6411 | 0.6411 | yes |  | 0.0 |
| QA032 |  | 0.4970 | 0.4970 | 0.6632 | 0.6632 | yes | A | 0.0 |
| QA035 |  | 0.4852 | 0.4852 | 0.6419 | 0.6419 | yes |  | 0.0 |
| QA066 |  | 0.4551 | 0.4551 | 0.5606 | 0.5606 | yes |  | 0.0 |
| QA067 |  | 0.4852 | 0.4852 | 0.5647 | 0.5647 | yes |  | 0.0 |
| QA071 |  | 0.4283 | 0.4283 | 0.6269 | 0.6269 | yes |  | 0.0 |
| QA073 |  | 0.4333 | 0.4333 | 0.5731 | 0.5731 | yes |  | 0.0 |
| QA074 |  | 0.4707 | 0.4707 | 0.6534 | 0.6534 | yes |  | 0.0 |
| QA075 |  | 0.4950 | 0.4950 | 0.6817 | 0.6817 | yes | B | 0.0 |
| QA081 |  | 0.4621 | 0.4621 | 0.5963 | 0.5963 | yes |  | 0.0 |
| QA085 |  | 0.4660 | 0.4660 | 0.6558 | 0.6558 | yes |  | 0.0 |
| QA101 |  | 0.4133 | 0.4133 | 0.5839 | 0.5839 | yes |  | 0.0 |
| QA102 |  | 0.4407 | 0.4407 | 0.6058 | 0.6058 | yes |  | 0.0 |
| QA104 |  | 0.4365 | 0.4365 | 0.5524 | 0.5524 | yes |  | 0.0 |
| QA112 |  | 0.4354 | 0.4354 | 0.5757 | 0.5757 | yes |  | 0.0 |
| QA120 |  | 0.4801 | 0.4801 | 0.6386 | 0.6386 | yes |  | 0.0 |
| QA138 |  | 0.3736 | 0.3736 | 0.5485 | 0.5485 | no |  | 0.0 |
| QA140 |  | 0.4826 | 0.4826 | 0.6449 | 0.6449 | yes |  | 0.0 |
| QA144 |  | 0.4279 | 0.4279 | 0.5384 | 0.5384 | yes |  | 0.0 |
| QA149 |  | 0.4760 | 0.4760 | 0.6524 | 0.6524 | yes |  | 0.0 |
| QA153 |  | 0.4659 | 0.4659 | 0.6854 | 0.6854 | yes |  | 0.0 |
| QA167 |  | 0.4936 | 0.4936 | 0.6528 | 0.6528 | yes | C | 0.0 |
| QA171 |  | 0.4277 | 0.4277 | 0.5759 | 0.5759 | yes |  | 0.0 |
| QA183 |  | 0.4721 | 0.4721 | 0.6562 | 0.6562 | yes |  | 0.0 |
| QA185 |  | 0.3627 | 0.3627 | 0.4883 | 0.4883 | no |  | 0.0 |
| QA187 |  | 0.4890 | 0.4890 | 0.6890 | 0.6890 | yes |  | 0.0 |
| QA196 |  | 0.4030 | 0.4030 | 0.5934 | 0.5934 | yes |  | 0.0 |
| QA198 |  | 0.5021 | 0.5021 | 0.6898 | 0.6898 | yes | D | 0.0 |
| QA199 |  | 0.4348 | 0.4348 | 0.5852 | 0.5852 | yes |  | 0.0 |
| QA203 |  | 0.4615 | 0.4615 | 0.6598 | 0.6598 | yes |  | 0.0 |
| QA209 |  | 0.4891 | 0.4891 | 0.6810 | 0.6810 | yes |  | 0.0 |
| QA210 |  | 0.4668 | 0.4668 | 0.6363 | 0.6363 | yes |  | 0.0 |
| QA211 |  | 0.4668 | 0.4668 | 0.5715 | 0.5715 | yes |  | 0.0 |
| QA214 |  | 0.4916 | 0.4916 | 0.6667 | 0.6667 | yes |  | 0.0 |
| QA216 |  | 0.4755 | 0.4755 | 0.6680 | 0.6680 | yes |  | 0.0 |
| QA217 |  | 0.3849 | 0.3849 | 0.6513 | 0.6513 | no |  | 0.0 |
| QA238 |  | 0.4229 | 0.4229 | 0.5951 | 0.5951 | yes |  | 0.0 |
| QA247 |  | 0.4595 | 0.4595 | 0.5655 | 0.5655 | yes |  | 0.0 |
| QA248 |  | 0.3957 | 0.3957 | 0.5595 | 0.5595 | no |  | 0.0 |
| QA252 |  | 0.4622 | 0.4622 | 0.6829 | 0.6829 | yes |  | 0.0 |
| QA254 |  | 0.4621 | 0.4621 | 0.5749 | 0.5749 | yes |  | 0.0 |
| QA257 |  | 0.4718 | 0.4718 | 0.5912 | 0.5912 | yes |  | 0.0 |
| QA263 |  | 0.4926 | 0.4926 | 0.6519 | 0.6519 | yes |  | 0.0 |
| QA265 |  | 0.4468 | 0.4468 | 0.6004 | 0.6004 | yes |  | 0.0 |
| QA275 |  | 0.4939 | 0.4939 | 0.6887 | 0.6887 | yes | E | 0.0 |
| QA280 |  | 0.4352 | 0.4352 | 0.5928 | 0.5928 | yes |  | 0.0 |
| QA304 |  | 0.4100 | 0.4100 | 0.4766 | 0.4766 | yes |  | 0.0 |
| QA305 |  | 0.3666 | 0.3666 | 0.5252 | 0.5252 | no |  | 0.0 |
| QA309 |  | 0.4311 | 0.4311 | 0.5809 | 0.5809 | yes |  | 0.0 |
| QA313 |  | 0.4620 | 0.4620 | 0.6840 | 0.6840 | yes |  | 0.0 |
| QA317 |  | 0.4135 | 0.4135 | 0.6011 | 0.6011 | yes |  | 0.0 |
| QA319 |  | 0.4557 | 0.4557 | 0.6044 | 0.6044 | yes |  | 0.0 |
| QA325 |  | 0.4231 | 0.4231 | 0.5985 | 0.5985 | yes |  | 0.0 |
| QA339 |  | 0.4699 | 0.4699 | 0.6309 | 0.6309 | yes |  | 0.0 |
| QA346 |  | 0.4475 | 0.4475 | 0.6325 | 0.6325 | yes |  | 0.0 |
| QA351 |  | 0.4597 | 0.4597 | 0.6552 | 0.6552 | yes |  | 0.0 |
| QA364 |  | 0.4182 | 0.4182 | 0.6213 | 0.6213 | yes |  | 0.0 |
| QA379 |  | 0.4852 | 0.4852 | 0.6664 | 0.6664 | yes |  | 0.0 |
| QA391 |  | 0.4554 | 0.4554 | 0.6006 | 0.6006 | yes |  | 0.0 |
| QA403 |  | 0.4856 | 0.4856 | 0.6882 | 0.6882 | yes |  | 0.0 |
| QA406 |  | 0.4633 | 0.4633 | 0.6962 | 0.6962 | yes |  | 0.0 |
| QA409 |  | 0.4704 | 0.4704 | 0.6351 | 0.6351 | yes |  | 0.0 |
| QA429 |  | 0.4545 | 0.4545 | 0.6130 | 0.6130 | yes |  | 0.0 |
| QA433 |  | 0.4903 | 0.4903 | 0.6666 | 0.6666 | yes |  | 0.0 |
| QA446 |  | 0.5009 | 0.5009 | 0.6425 | 0.6425 | yes | F | 0.0 |
| QA460 |  | 0.4894 | 0.4894 | 0.6850 | 0.6850 | yes |  | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | QA032, QA167 | 0.1771 | WSCDS | -0.0017 |
| CF | QA167, QA446 | 0.1683 | WSCDS | +0.0137 |
| AD | QA032, QA198 | 0.1407 | ASC | -0.0005 |
| AF | QA032, QA446 | 0.1373 | ASC | +0.0054 |
| AE | QA032, QA275 | 0.1367 | WSCDS | +0.0001 |
| AB | QA032, QA075 | 0.1343 | WRCDS | -0.0136 |
| BC | QA075, QA167 | 0.1292 | ASC | -0.0201 |
| CE | QA167, QA275 | 0.1126 | ARC | -0.0160 |
| DF | QA198, QA446 | 0.1124 | WSCDS | -0.0188 |
| EF | QA275, QA446 | 0.1121 | WSCDS | -0.0192 |
| CD | QA167, QA198 | 0.0943 | WSCDS | -0.0389 |
| BF | QA075, QA446 | 0.0917 | WRCDS | -0.0098 |
| BD | QA075, QA198 | 0.0580 | WRCDS | -0.0141 |
| BE | QA075, QA275 | 0.0556 | ARC | -0.0048 |
| DE | QA198, QA275 | 0.0483 | WRCP | +0.0021 |

## Notes

- GDT_TS of the whole target from the official result tables (the one domain's table for single-domain targets).
- A group's global score is taken from its QMODE 1 file, else from its QMODE 2 file.
- Five folds of the targets, choices: ARC of QA032+QA198+QA460; WRCDS of QA198+QA446; ASC of QA075+QA209+QA433+QA446; WSCDS of QA075+QA167+QA198; WSCDS of QA024+QA275+QA403.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

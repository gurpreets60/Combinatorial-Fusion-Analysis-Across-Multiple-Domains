# BIO-19: Binding affinity (pK) of CASF-2016 complexes, 17 published scoring models

Run 2026-12-15 13:40 (0.01 min). 281 rows. Measure: Pearson correlation (higher is better). 17 ready-made scoring systems.

Paper to compare with: Su M., Yang Q., Du Y., Feng G., Liu Z., Li Y. and Wang R. (2019). Comparative Assessment of Scoring Functions: The CASF-2016 Update. Journal of Chemical Information and Modeling 59(2), 895-913; the predictions fused here are from the audit of Eaves J.N., Needs A. and Woldring D.R., Reproducibility of Protein-Ligand Binding Affinity Prediction Models on CASF-2016 (github.com/WoldringLabMSU/PLBAP_Reproducibility, CC0)

## What was done, in order

1. **Split.** One random split (seed 0): 224 training items and 57 test items.
2. **Score.** The predicted pK of 17 published protein-ligand scoring models, re-run on the same complexes by the reproducibility audit; higher = stronger predicted binding. Nothing is trained here. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of Pearson correlation: -0.0000; 17 of 17 models beat it. Cognitive diversity of the 136 pairs, sorted: the knee is at pair 53 of 136; 17 candidates; kept (the best performers of the candidates): A = DEAttentionDTA, B = EHIGN-PLA, C = GIGN, D = OnionNet-2, E = deltaLinF9XGB, F = saCNN. The best single model (saCNN) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **saCNN** (score form): training 0.8608, test **0.8826**.
- CFA's choice (chosen on training): **ASC of BCDEF** (EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN): training 0.8960, test **0.9008**.
- No skill on the test part (the training mean): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0146, +0.0577]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.8826 (saCNN), best combination 0.9166 (WSCDS of EF).
- Over all 11 splits: CFA's choice ahead in **11**, tied in 0, behind in 0; mean difference **+0.0290** (sd 0.0135); corrected resampled t-test (Nadeau & Bengio 2003): t = 3.66, p = 0.004: **beat the best single model**.

On the test part, 118 of 342 combinations score better than the best single model, and 172 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 26 of 57 | 14 of 57 |
| Diversity strength | 17 of 57 | 22 of 57 |
| Performance | 26 of 57 | 13 of 57 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.8826 (saCNN (ASC)) | mean 0.8611, range 0.8148 to 0.9064 |
| CFA's choice, test | 0.9008 (ASC of EHIGN-PLA+GIGN+OnionNet-2+deltaLinF9XGB+saCNN) | mean 0.8901, range 0.8646 to 0.9256 |
| CFA minus best single | +0.0181, 95% CI [-0.0146, +0.0577] | mean +0.0290, sd 0.0135, range +0.0116 to +0.0499 |
| Verdict | no gain shown | CFA ahead in 11, tied in 0, behind in 0 |
| What each split's own bootstrap would conclude | no gain shown | beat: 2, no gain shown: 9, worse: 0 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 3.66, p = 0.004: beat the best single model |

Between splits the best single model's test Pearson correlation moved over 0.0916 and the difference over 0.0382 (one split's 95% interval is 0.0912 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | saCNN (ASC): 0.8826 | yes | ASC of EHIGN-PLA+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.9008 | +0.0181 [-0.0146, +0.0577] | no gain shown | 53 of 136 | 35% |
| 1 | saCNN (ASC): 0.8380 | yes | WSCP of Dynaformer+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8789 | +0.0409 [-0.0014, +0.0964] | no gain shown | 55 of 136 | 91% |
| 2 | saCNN (ASC): 0.8288 | yes | WSCDS of Dynaformer+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8741 | +0.0453 [-0.0029, +0.0997] | no gain shown | 52 of 136 | 100% |
| 3 | saCNN (ASC): 0.8756 | yes | ASC of EHIGN-PLA+GIGN+deltaLinF9XGB+saCNN | 0.8922 | +0.0165 [-0.0288, +0.0683] | no gain shown | 53 of 136 | 45% |
| 4 | saCNN (ASC): 0.8936 | yes | WSCP of GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.9085 | +0.0148 [-0.0315, +0.0705] | no gain shown | 53 of 136 | 46% |
| 5 | saCNN (ASC): 0.8148 | yes | WSCP of Dynaformer+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8646 | +0.0499 [+0.0081, +0.1039] | beat the best single model | 48 of 136 | 83% |
| 6 | saCNN (ASC): 0.9064 | yes | WSCP of Dynaformer+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.9256 | +0.0192 [-0.0032, +0.0445] | no gain shown | 55 of 136 | 52% |
| 7 | saCNN (ASC): 0.8773 | yes | WSCP of EGNA+GIGN+deltaLinF9XGB+saCNN | 0.8889 | +0.0116 [-0.0258, +0.0602] | no gain shown | 50 of 136 | 68% |
| 8 | saCNN (ASC): 0.8581 | yes | WSCP of GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8951 | +0.0370 [-0.0073, +0.0967] | no gain shown | 55 of 136 | 90% |
| 9 | saCNN (ASC): 0.8526 | yes | WSCP of GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8876 | +0.0350 [+0.0027, +0.0732] | beat the best single model | 52 of 136 | 97% |
| 10 | saCNN (ASC): 0.8446 | yes | WSCDS of Dynaformer+GIGN+OnionNet-2+deltaLinF9XGB+saCNN | 0.8754 | +0.0308 [-0.0235, +0.1038] | no gain shown | 58 of 136 | 87% |

## Beside the paper's numbers

| | Value |
|---|---|
| AEScore (published) | 0.83 |
| ConBAP (published) | 0.864 |
| DEAttentionDTA (published) | 0.845 |
| Dynaformer (published) | 0.827 |
| EGNA (published) | 0.842 |
| EHIGN-PLA (published) | 0.854 |
| ET-Score (published) | 0.827 |
| GIGN (published) | 0.84 |
| HAC-Net (published) | 0.846 |
| IGModel (published) | 0.831 |
| OnionNet-2 (published) | 0.864 |
| PIGNet2 (published) | 0.747 |
| SFCNN (published) | 0.793 |
| TopoFormer (published) | 0.881 |
| deltaLinF9XGB (published) | 0.845 |
| egGNN (published) | 0.86 |
| saCNN (published) | 0.865 |
| Reproduced here: AEScore (the audit's rerun, all 285) | 0.6937 |
| Reproduced here: ConBAP (the audit's rerun, all 285) | 0.4239 |
| Reproduced here: DEAttentionDTA (the audit's rerun, all 285) | 0.8193 |
| Reproduced here: Dynaformer (the audit's rerun, all 285) | 0.8243 |
| Reproduced here: EGNA (the audit's rerun, all 285) | 0.8255 |
| Reproduced here: EHIGN-PLA (the audit's rerun, all 285) | 0.8511 |
| Reproduced here: ET-Score (the audit's rerun, all 285) | 0.395 |
| Reproduced here: GIGN (the audit's rerun, all 285) | 0.8448 |
| Reproduced here: HAC-Net (the audit's rerun, all 285) | 0.7773 |
| Reproduced here: IGModel (the audit's rerun, all 285) | 0.4503 |
| Reproduced here: OnionNet-2 (the audit's rerun, all 285) | 0.8508 |
| Reproduced here: PIGNet2 (the audit's rerun, all 285) | 0.5054 |
| Reproduced here: SFCNN (the audit's rerun, all 285) | 0.7887 |
| Reproduced here: TopoFormer (the audit's rerun, all 285) | 0.7165 |
| Reproduced here: deltaLinF9XGB (the audit's rerun, all 285) | 0.8401 |
| Reproduced here: egGNN (the audit's rerun, all 285) | 0.6687 |
| Reproduced here: saCNN (the audit's rerun, all 285) | 0.862 |
| Ours: best single, chosen on training (test part) | 0.8826 |
| Ours: CFA's choice, chosen on training (test part) | 0.9008 |
| Ours over 11 splits: best single, mean | 0.8611 |
| Ours over 11 splits: CFA's choice, mean | 0.8901 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of saCNN | 0.8608 | 0.8826 | [0.8166, 0.9325] | - |
| cfa | ASC of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8960 | 0.9008 | [0.8527, 0.9371] | [-0.0146, +0.0577] no gain shown |
| type:ASC | ASC of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8960 | 0.9008 | [0.8527, 0.9371] | [-0.0146, +0.0577] no gain shown |
| type:ARC | ARC of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8863 | 0.8895 | [0.8376, 0.9272] | [-0.0304, +0.0492] no gain shown |
| type:WSCDS | WSCDS of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8950 | 0.8955 | [0.8434, 0.9340] | [-0.0195, +0.0509] no gain shown |
| type:WRCDS | WRCDS of DEAttentionDTA, EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8868 | 0.8867 | [0.8349, 0.9259] | [-0.0345, +0.0473] no gain shown |
| type:WSCP | WSCP of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8960 | 0.9007 | [0.8526, 0.9372] | [-0.0145, +0.0573] no gain shown |
| type:WRCP | WRCP of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8863 | 0.8896 | [0.8378, 0.9273] | [-0.0305, +0.0494] no gain shown |
| k2 | WSCP of GIGN, deltaLinF9XGB | 0.8841 | 0.8966 | [0.8428, 0.9334] | [-0.0359, +0.0682] no gain shown |
| k3 | WSCP of GIGN, deltaLinF9XGB, saCNN | 0.8945 | 0.9104 | [0.8668, 0.9416] | [-0.0055, +0.0696] no gain shown |
| k4 | ASC of GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8956 | 0.9052 | [0.8583, 0.9398] | [-0.0109, +0.0641] no gain shown |
| k5 | ASC of EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8960 | 0.9008 | [0.8527, 0.9371] | [-0.0146, +0.0577] no gain shown |
| k6 | WSCP of DEAttentionDTA, EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | 0.8957 | 0.8884 | [0.8325, 0.9287] | [-0.0322, +0.0463] no gain shown |

## Every model

The Pearson correlation of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| AEScore |  | 0.7049 | 0.7099 | 0.6486 | 0.6311 | yes |  | 0.0 |
| ConBAP |  | 0.4156 | 0.4027 | 0.4736 | 0.4611 | yes |  | 0.0 |
| DEAttentionDTA |  | 0.8289 | 0.8161 | 0.7783 | 0.7536 | yes | A | 0.0 |
| Dynaformer |  | 0.8255 | 0.8120 | 0.8129 | 0.7923 | yes |  | 0.0 |
| EGNA |  | 0.8247 | 0.8162 | 0.8155 | 0.8033 | yes |  | 0.0 |
| EHIGN-PLA |  | 0.8519 | 0.8395 | 0.8411 | 0.8312 | yes | B | 0.0 |
| ET-Score |  | 0.3877 | 0.3952 | 0.4190 | 0.4519 | yes |  | 0.0 |
| GIGN |  | 0.8522 | 0.8363 | 0.8131 | 0.8008 | yes | C | 0.0 |
| HAC-Net |  | 0.7796 | 0.7765 | 0.7956 | 0.7812 | yes |  | 0.0 |
| IGModel |  | 0.4844 | 0.4746 | 0.3211 | 0.2905 | yes |  | 0.0 |
| OnionNet-2 |  | 0.8516 | 0.8432 | 0.8434 | 0.8325 | yes | D | 0.0 |
| PIGNet2 |  | 0.5109 | 0.5043 | 0.4755 | 0.5055 | yes |  | 0.0 |
| SFCNN |  | 0.8010 | 0.7928 | 0.7707 | 0.7639 | yes |  | 0.0 |
| TopoFormer |  | 0.7017 | 0.6873 | 0.7728 | 0.7652 | yes |  | 0.0 |
| deltaLinF9XGB |  | 0.8402 | 0.8326 | 0.8750 | 0.8741 | yes | E | 0.0 |
| egGNN |  | 0.6707 | 0.6494 | 0.6346 | 0.6275 | yes |  | 0.0 |
| saCNN |  | 0.8608 | 0.8421 | 0.8826 | 0.8682 | yes | F | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | DEAttentionDTA, EHIGN-PLA, GIGN, OnionNet-2, deltaLinF9XGB, saCNN | saCNN (ASC): 1.0234 | ASC of EHIGN-PLA+GIGN+OnionNet-2+deltaLinF9XGB+saCNN: 0.9429 | [-0.0547, +0.2190] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| AC | DEAttentionDTA, GIGN | 0.1352 | WSCP | +0.0017 |
| AB | DEAttentionDTA, EHIGN-PLA | 0.1232 | WSCP | -0.0143 |
| CD | GIGN, OnionNet-2 | 0.0998 | ASC | +0.0073 |
| AE | DEAttentionDTA, deltaLinF9XGB | 0.0879 | WSCP | +0.0006 |
| AD | DEAttentionDTA, OnionNet-2 | 0.0826 | WSCP | -0.0144 |
| BD | EHIGN-PLA, OnionNet-2 | 0.0758 | WSCDS | +0.0198 |
| CF | GIGN, saCNN | 0.0734 | WSCP | -0.0074 |
| AF | DEAttentionDTA, saCNN | 0.0695 | WSCP | -0.0287 |
| DE | OnionNet-2, deltaLinF9XGB | 0.0603 | WSCDS | +0.0142 |
| BF | EHIGN-PLA, saCNN | 0.0569 | WSCP | +0.0009 |
| CE | GIGN, deltaLinF9XGB | 0.0516 | WSCP | +0.0216 |
| DF | OnionNet-2, saCNN | 0.0451 | ASC | +0.0056 |
| BE | EHIGN-PLA, deltaLinF9XGB | 0.0383 | WSCDS | +0.0205 |
| BC | EHIGN-PLA, GIGN | 0.0311 | ASC | +0.0016 |
| EF | deltaLinF9XGB, saCNN | 0.0297 | WSCDS | +0.0340 |

## Notes

- CASF calls the correlation of predicted and measured affinity the scoring power; it is the number every one of these papers reports, so the published values are listed above beside the audit's rerun of the same pipelines.
- The audit found that only 9 of the 17 reruns reproduced the published correlation; several models score far lower here than in their papers. The fusion is over the reruns, which are the scores that exist per complex.
- CASF-2016's 285 complexes come in 57 clusters of five by protein target, which the published cluster file (the PDBbind site answers scripts with HTTP 403) would be needed to rebuild; the bootstrap here draws complexes, not clusters, so a cluster's five complexes can fall on both sides of a split.
- Predictions are already in the target's units (pK), so the second comparison below fuses them in their own units: score combinations are weighted means of the predicted pK.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 57 test items: +0.0124 [-0.0245, +0.0569]: no gain shown. Best single system, chosen on training: saCNN (ARC), 0.8776; CFA's choice: ARC of EHIGN-PLA+GIGN+OnionNet-2+deltaLinF9XGB+saCNN, 0.8900.


## Every complex, scored by choices made on the other complexes

The published correlations are over the whole core set, so here every one of the 281 complexes is scored by a choice made on the other four fifths (five folds), as in BIO-13 and CYB-15.

| Over all complexes | Pearson correlation |
|---|---|
| Best single model, chosen on the other folds | 0.8641 |
| CFA's choice, chosen on the other folds | 0.8915 |
| Best of the audit's reruns (saCNN) | 0.8620 |
| Best published value (TopoFormer, from its own paper) | 0.8810 |

CFA's choice per fold: WSCP of GIGN+deltaLinF9XGB+saCNN, WSCP of GIGN+deltaLinF9XGB+saCNN, WSCP of GIGN+OnionNet-2+deltaLinF9XGB+saCNN, WSCP of EGNA+GIGN+OnionNet-2+deltaLinF9XGB+saCNN, WSCP of Dynaformer+GIGN+deltaLinF9XGB+saCNN.

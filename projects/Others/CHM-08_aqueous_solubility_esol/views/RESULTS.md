# CHM-08: Aqueous solubility (ESOL), one model per view (5 views)

Run 2026-12-16 18:26 (4.49 min). 1,128 rows. Measure: RMSE (lower is better). Phase 1: ten models, Xu et al.'s selection keeps six.

Paper to compare with: Delaney J.S. (2004). ESOL: estimating aqueous solubility directly from molecular structure. Journal of Chemical Information and Computer Sciences 44, 1000-1005; benchmarked by Wu Z. et al. (2018). MoleculeNet: a benchmark for molecular machine learning. Chemical Science 9, 513-530 (arXiv:1703.00564)

## What was done, in order

1. **Split.** One random split (seed 0): 902 training items and 226 test items (3255 inputs).
2. **Score.** 5 models scored every training item out of fold (5 folds: each item by models that did not learn it) and the test part once (models refitted on the whole training part).
3. **Choose (training part only).** Chance level of RMSE: 2.0705; 5 of 5 models beat it. Cognitive diversity of the 10 pairs, sorted: the knee is at pair 6 of 10; 5 candidates; kept (the candidates and the best of the rest): A = descriptors, B = ecfp, C = maccs, D = atompair, E = torsion. The best single model (descriptors) is among them.
   Every group of two or more of them x 6 types = 156 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).
6. **Extra splits** (small data set: at most 5,000 rows, or at most 500 items in the rarest class). Steps 1-5 repeated on 10 more random splits (seeds 1-10). The one-split result and the 11-split results are both recorded below ("One split or eleven"), to show what a single split would have concluded.

## Answer (main split)

- Best single model (chosen on training): **descriptors** (score form): training 0.6291, test **0.6940**.
- CFA's choice (chosen on training): **WSCP of ACD** (descriptors, maccs, atompair): training 0.6649, test **0.7013**.
- No skill on the test part (the training mean): 2.1925.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [-0.0641, +0.0466]: **no gain shown**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6940 (descriptors), best combination 0.6962 (WSCP of AC).
- Over all 11 splits: CFA's choice ahead in **6**, tied in 0, behind in 5; mean difference **+0.0064** (sd 0.0442); corrected resampled t-test (Nadeau & Bengio 2003): t = 0.25, p = 0.809: **no gain shown**.

On the test part, 0 of 156 combinations score better than the best single model, and 40 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 0 of 26 | 0 of 26 |
| Diversity strength | 0 of 26 | 0 of 26 |
| Performance | 0 of 26 | 0 of 26 |

## One split or 11

The same procedure, run on other random splits of the same rows.

| | One split (seed 0, the main result) | All 11 splits |
|---|---|---|
| Best single model, test | 0.6940 (descriptors (ASC)) | mean 0.6502, range 0.5618 to 0.7124 |
| CFA's choice, test | 0.7013 (WSCP of descriptors+maccs+atompair) | mean 0.6438, range 0.5964 to 0.7013 |
| CFA minus best single | -0.0074, 95% CI [-0.0641, +0.0466] | mean +0.0064, sd 0.0442, range -0.0678 to +0.0808 |
| Verdict | no gain shown | CFA ahead in 6, tied in 0, behind in 5 |
| What each split's own bootstrap would conclude | no gain shown | beat: 0, no gain shown: 9, worse: 2 |
| Across the splits (corrected resampled t-test, Nadeau & Bengio 2003) | - | t = 0.25, p = 0.809: no gain shown |

Between splits the best single model's test RMSE moved over 0.1506 and the difference over 0.1486 (one split's 95% interval is 0.1237 wide on average). The best single model was among the selected models in 11 of 11 splits.

| Seed | Best single (test) | Selected? | CFA's choice | CFA (test) | Difference (95% CI) | That split's verdict | Knee at pair | Combinations better than best single |
|---|---|---|---|---|---|---|---|---|
| 0 | descriptors (ASC): 0.6940 | yes | WSCP of descriptors+maccs+atompair | 0.7013 | -0.0074 [-0.0641, +0.0466] | no gain shown | 6 of 10 | 0% |
| 1 | descriptors (ASC): 0.6635 | yes | WSCP of descriptors+maccs+atompair | 0.6379 | +0.0257 [-0.0530, +0.1136] | no gain shown | 3 of 10 | 2% |
| 2 | descriptors (ASC): 0.6641 | yes | WSCP of descriptors+maccs+atompair | 0.6353 | +0.0288 [-0.0287, +0.0802] | no gain shown | 6 of 10 | 8% |
| 3 | descriptors (ASC): 0.6944 | yes | WSCP of descriptors+maccs+atompair | 0.6137 | +0.0808 [-0.0069, +0.1630] | no gain shown | 5 of 10 | 19% |
| 4 | descriptors (ASC): 0.6087 | yes | WSCP of descriptors+maccs+atompair | 0.6765 | -0.0678 [-0.1268, -0.0103] | worse than the best single model | 5 of 10 | 0% |
| 5 | descriptors (ASC): 0.6602 | yes | WSCP of descriptors+maccs+atompair | 0.6514 | +0.0088 [-0.0519, +0.0738] | no gain shown | 2 of 10 | 6% |
| 6 | descriptors (ASC): 0.7124 | yes | WSCP of descriptors+maccs+atompair | 0.6673 | +0.0451 [-0.0028, +0.0898] | no gain shown | 6 of 10 | 10% |
| 7 | descriptors (ASC): 0.5758 | yes | WSCP of descriptors+maccs+atompair | 0.6200 | -0.0442 [-0.0914, -0.0009] | worse than the best single model | 6 of 10 | 0% |
| 8 | descriptors (ASC): 0.6616 | yes | WSCP of descriptors+maccs+atompair | 0.6708 | -0.0092 [-0.0727, +0.0531] | no gain shown | 2 of 10 | 1% |
| 9 | descriptors (ASC): 0.5618 | yes | WSCP of descriptors+maccs+atompair | 0.5964 | -0.0346 [-0.0962, +0.0234] | no gain shown | 2 of 10 | 0% |
| 10 | descriptors (ASC): 0.6558 | yes | WSCP of descriptors+maccs+atompair | 0.6113 | +0.0445 [-0.0240, +0.1096] | no gain shown | 3 of 10 | 8% |

## Beside the paper's numbers

| | Value |
|---|---|
| MoleculeNet 2018, XGBoost on ECFP (best conventional model), test RMSE | 0.99 |
| MoleculeNet 2018, random forest on ECFP, test RMSE | 1.07 |
| MoleculeNet 2018, multitask network on ECFP | 1.12 |
| MoleculeNet 2018, kernel ridge regression on ECFP | 1.53 |
| MoleculeNet 2018, graph convolution (GC) | 0.97 |
| MoleculeNet 2018, directed acyclic graph network (DAG) | 0.82 |
| MoleculeNet 2018, Weave | 0.61 |
| MoleculeNet 2018, message-passing network (MPNN, best of the eight) | 0.58 |
| Delaney 2004, his own equation, 10-fold cross-validation on his training set (as MoleculeNet quotes it) | 0.52 |
| Reproduced here: Delaney's own ESOL prediction, the column in the data file, over all 1,128 molecules: RMSE, MAE | 0.9101, 0.6979 |
| Ours: best single, chosen on training (test part) | 0.6940 |
| Ours: CFA's choice, chosen on training (test part) | 0.7013 |
| Ours over 11 splits: best single, mean | 0.6502 |
| Ours over 11 splits: CFA's choice, mean | 0.6438 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of descriptors | 0.6291 | 0.6940 | [0.5814, 0.8219] | - |
| cfa | WSCP of descriptors, maccs, atompair | 0.6649 | 0.7013 | [0.5963, 0.8114] | [-0.0641, +0.0466] no gain shown |
| type:ASC | ASC of descriptors, maccs, atompair | 0.6983 | 0.7310 | [0.6294, 0.8391] | [-0.1045, +0.0298] no gain shown |
| type:ARC | ARC of descriptors, maccs, atompair | 0.8153 | 0.8738 | [0.7666, 0.9842] | [-0.2790, -0.0823] worse than the best single model |
| type:WSCDS | WSCDS of descriptors, atompair | 0.7199 | 0.8121 | [0.6960, 0.9323] | [-0.1827, -0.0556] worse than the best single model |
| type:WRCDS | WRCDS of descriptors, maccs | 0.7828 | 0.8436 | [0.7387, 0.9506] | [-0.2548, -0.0505] worse than the best single model |
| type:WSCP | WSCP of descriptors, maccs, atompair | 0.6649 | 0.7013 | [0.5963, 0.8114] | [-0.0641, +0.0466] no gain shown |
| type:WRCP | WRCP of descriptors, maccs, atompair | 0.8408 | 0.8988 | [0.7906, 1.0041] | [-0.3102, -0.1014] worse than the best single model |
| k2 | WSCP of descriptors, atompair | 0.6652 | 0.7483 | [0.6344, 0.8701] | [-0.0995, -0.0091] worse than the best single model |
| k3 | WSCP of descriptors, maccs, atompair | 0.6649 | 0.7013 | [0.5963, 0.8114] | [-0.0641, +0.0466] no gain shown |
| k4 | WSCP of descriptors, ecfp, maccs, atompair | 0.6906 | 0.7275 | [0.6265, 0.8316] | [-0.0994, +0.0335] no gain shown |
| k5 | WSCP of descriptors, ecfp, maccs, atompair, torsion | 0.7081 | 0.7501 | [0.6546, 0.8447] | [-0.1216, +0.0082] no gain shown |

## Every model

Training = out-of-fold RMSE; test = the refitted model on the test part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| descriptors |  | 0.6291 | 0.7825 | 0.6940 | 0.8546 | yes | A | 4.9 |
| ecfp |  | 1.1781 | 1.2525 | 1.2361 | 1.3048 | yes | B | 5.2 |
| maccs |  | 1.0068 | 1.0766 | 1.0577 | 1.1353 | yes | C | 3.6 |
| atompair |  | 0.9478 | 1.0558 | 1.0750 | 1.1861 | yes | D | 5.9 |
| torsion |  | 1.1917 | 1.3002 | 1.2616 | 1.4136 | yes | E | 4.6 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| MAE | descriptors, ecfp, maccs, atompair, torsion | descriptors (ASC): 0.4870 | WSCP of descriptors+maccs+atompair: 0.5085 | [-0.0664, +0.0211] no gain shown |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| CD | maccs, atompair | 0.1112 | WSCP | +0.1912 |
| CE | maccs, torsion | 0.0955 | WSCP | +0.1296 |
| BC | ecfp, maccs | 0.0859 | WSCDS | +0.0509 |
| AC | descriptors, maccs | 0.0633 | WSCP | -0.0022 |
| AD | descriptors, atompair | 0.0531 | WSCP | -0.0543 |
| AE | descriptors, torsion | 0.0361 | WSCP | -0.0475 |
| BD | ecfp, atompair | 0.0335 | WSCDS | +0.0940 |
| AB | descriptors, ecfp | 0.0256 | WSCP | -0.0348 |
| DE | atompair, torsion | 0.0226 | WSCDS | -0.0014 |
| BE | ecfp, torsion | 0.0176 | WSCP | +0.1236 |

## Notes

- MoleculeNet's ESOL numbers come from an 80/10/10 random split averaged over three runs, with a Gaussian-process hyperparameter search for each model; ours come from one 80/20 split with fixed settings and ten more splits, and nothing is tuned. The 20% test part here plays the part of their 10% test part.
- Delaney's own equation is not refitted: the data file carries his prediction for every molecule, so its error is computed directly and is the same whatever the split. It uses clogP, molecular weight, the proportion of rotatable bonds and the aromatic proportion; the first two are among our descriptors, the last two are not.
- The ESOL prediction column is never an input: it is a published model's answer, kept only as the benchmark.
- MoleculeNet's conventional models all read ECFP, which is one of the five views here; the fused design is the question of whether reading the molecule five ways beats reading it the one best way.
- The views: descriptors (16 inputs: 16 physicochemical descriptors, Delaney's own family of inputs), ecfp (1024 inputs: extended-connectivity fingerprint, radius 2, 1,024 bits (MoleculeNet's default for non-graph models)), maccs (167 inputs: 167 MACCS structural keys), atompair (1024 inputs: hashed atom pairs, 1,024 bits), torsion (1024 inputs: hashed topological torsions, 1,024 bits). On each view the best of the five models on the training part is kept.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png, figures/splits.png (one split or eleven).

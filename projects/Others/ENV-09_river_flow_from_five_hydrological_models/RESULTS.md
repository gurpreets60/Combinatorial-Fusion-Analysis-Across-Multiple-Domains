# ENV-09: Daily river flow of 448 CAMELS basins from ten hydrological model runs

Run 2026-12-14 20:45 (0.5 min). 1,636,096 rows. Measure: mean Nash-Sutcliffe efficiency per group (higher is better). 10 ready-made scoring systems.

Paper to compare with: Kratzert F. et al. (2019). Towards learning universal, regional, and local hydrological behaviors via machine learning applied to large-sample datasets. Hydrology and Earth System Sciences 23, 5089-5110

## What was done, in order

1. **Split.** Time order: each basin's 1989-1994 half chooses, its 1994-1999 half tests (whole basins drawn in the bootstrap): 448 training and 448 test basin-halves; none is divided.
2. **Score.** Simulated daily flows of ten benchmark model runs (five models; VIC and mHM also calibrated CONUS-wide; HBV as the mean of 1,000 uncalibrated and of 100 calibrated runs; FUSE in three structures), all calibrated on 1999-2008 by their own groups. Nothing is trained: the training part only serves to choose. Scales, ranks and the measure are computed inside each of the basin-halves, then averaged.
3. **Choose (training part only).** Chance level of mean Nash-Sutcliffe efficiency per group: 0.0000; 9 of 10 models beat it. Cognitive diversity of the 36 pairs, sorted: the knee is at pair 3 of 36; 4 candidates; kept (the candidates and the best of the rest): A = SAC-SMA, B = mHM (basin), C = HBV (lower), D = HBV (upper), E = FUSE (902), F = FUSE (904). The best single model (mHM (basin)) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **mHM (basin)** (rank form): training 0.5899, test **0.6241**.
- CFA's choice (chosen on training): **WSCP of ABCDEF** (SAC-SMA, mHM (basin), HBV (lower), HBV (upper), FUSE (902), FUSE (904)): training 0.6366, test **0.6514**.
- No skill on the test part (random scores): 0.0000.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0175, +0.0381]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.6299 (HBV (upper)), best combination 0.6628 (WSCP of BCDE).

On the test part, 147 of 342 combinations score better than the best single model, and 151 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 34 of 57 | 14 of 57 |
| Diversity strength | 25 of 57 | 14 of 57 |
| Performance | 46 of 57 | 14 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| SAC-SMA (Table 3, 447 basins), NSE mean / median | 0.564 / 0.603 |
| VIC (basin) (Table 3, 447 basins), NSE mean / median | 0.518 / 0.551 |
| VIC (CONUS) (Table 3, 447 basins), NSE mean / median | 0.167 / 0.307 |
| mHM (basin) (Table 3, 447 basins), NSE mean / median | 0.627 / 0.666 |
| mHM (CONUS) (Table 3, 447 basins), NSE mean / median | 0.442 / 0.527 |
| HBV (lower) (Table 3, 447 basins), NSE mean / median | 0.237 / 0.416 |
| HBV (upper) (Table 3, 447 basins), NSE mean / median | 0.631 / 0.676 |
| FUSE (900) (Table 3, 447 basins), NSE mean / median | 0.587 / 0.639 |
| FUSE (902) (Table 3, 447 basins), NSE mean / median | 0.611 / 0.650 |
| FUSE (904) (Table 3, 447 basins), NSE mean / median | 0.582 / 0.622 |
| EA-LSTM ensemble (Table 3, 447 basins), NSE mean / median | 0.705 / 0.742 |
| LSTM ensemble (Table 3, 447 basins), NSE mean / median | 0.718 / 0.758 |
| Reproduced here: SAC-SMA, NSE over 1989-1999, mean / median over the 448 basins | 0.562 / 0.603 |
| Reproduced here: VIC (basin), NSE over 1989-1999, mean / median over the 448 basins | 0.518 / 0.550 |
| Reproduced here: VIC (CONUS), NSE over 1989-1999, mean / median over the 448 basins | 0.168 / 0.306 |
| Reproduced here: mHM (basin), NSE over 1989-1999, mean / median over the 448 basins | 0.627 / 0.666 |
| Reproduced here: mHM (CONUS), NSE over 1989-1999, mean / median over the 448 basins | 0.441 / 0.527 |
| Reproduced here: HBV (lower), NSE over 1989-1999, mean / median over the 448 basins | 0.238 / 0.416 |
| Reproduced here: HBV (upper), NSE over 1989-1999, mean / median over the 448 basins | 0.631 / 0.675 |
| Reproduced here: FUSE (900), NSE over 1989-1999, mean / median over the 448 basins | 0.587 / 0.639 |
| Reproduced here: FUSE (902), NSE over 1989-1999, mean / median over the 448 basins | 0.611 / 0.650 |
| Reproduced here: FUSE (904), NSE over 1989-1999, mean / median over the 448 basins | 0.582 / 0.622 |
| Ours: best single, chosen on training (test part) | 0.6241 |
| Ours: CFA's choice, chosen on training (test part) | 0.6514 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ARC of mHM (basin) | 0.5899 | 0.6241 | [0.6035, 0.6419] | - |
| cfa | WSCP of SAC-SMA, mHM (basin), HBV (lower), HBV (upper), FUSE (902), FUSE (904) | 0.6366 | 0.6514 | [0.6355, 0.6667] | [+0.0175, +0.0381] beat the best single model |
| type:ASC | ASC of SAC-SMA, mHM (basin), HBV (upper), FUSE (902), FUSE (904) | 0.6357 | 0.6506 | [0.6344, 0.6660] | [+0.0166, +0.0373] beat the best single model |
| type:ARC | ARC of mHM (basin), HBV (upper), FUSE (904) | 0.6195 | 0.6413 | [0.6218, 0.6591] | [+0.0077, +0.0280] beat the best single model |
| type:WSCDS | WSCDS of SAC-SMA, mHM (basin), HBV (upper), FUSE (902), FUSE (904) | 0.6361 | 0.6505 | [0.6344, 0.6659] | [+0.0167, +0.0370] beat the best single model |
| type:WRCDS | WRCDS of mHM (basin), HBV (upper), FUSE (904) | 0.6196 | 0.6415 | [0.6221, 0.6595] | [+0.0078, +0.0283] beat the best single model |
| type:WSCP | WSCP of SAC-SMA, mHM (basin), HBV (lower), HBV (upper), FUSE (902), FUSE (904) | 0.6366 | 0.6514 | [0.6355, 0.6667] | [+0.0175, +0.0381] beat the best single model |
| type:WRCP | WRCP of mHM (basin), HBV (upper), FUSE (904) | 0.6195 | 0.6412 | [0.6218, 0.6591] | [+0.0076, +0.0280] beat the best single model |
| k2 | WSCDS of mHM (basin), FUSE (902) | 0.6249 | 0.6508 | [0.6340, 0.6663] | [+0.0206, +0.0333] beat the best single model |
| k3 | WSCDS of mHM (basin), HBV (upper), FUSE (904) | 0.6327 | 0.6516 | [0.6353, 0.6668] | [+0.0190, +0.0369] beat the best single model |
| k4 | WSCDS of mHM (basin), HBV (upper), FUSE (902), FUSE (904) | 0.6358 | 0.6544 | [0.6383, 0.6698] | [+0.0214, +0.0398] beat the best single model |
| k5 | WSCP of mHM (basin), HBV (lower), HBV (upper), FUSE (902), FUSE (904) | 0.6362 | 0.6550 | [0.6390, 0.6700] | [+0.0215, +0.0407] beat the best single model |
| k6 | WSCP of SAC-SMA, mHM (basin), HBV (lower), HBV (upper), FUSE (902), FUSE (904) | 0.6366 | 0.6514 | [0.6355, 0.6667] | [+0.0175, +0.0381] beat the best single model |

## Every model

The mean Nash-Sutcliffe efficiency per group of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| SAC-SMA |  | 0.5539 | 0.5539 | 0.5427 | 0.5428 | yes | A | 0.0 |
| VIC (basin) |  | 0.5192 | 0.5192 | 0.5008 | 0.5008 | yes |  | 0.0 |
| VIC (CONUS) |  | -0.0523 | -0.0525 | 0.1742 | 0.1742 | no |  | 0.0 |
| mHM (basin) |  | 0.5899 | 0.5899 | 0.6241 | 0.6241 | yes | B | 0.0 |
| mHM (CONUS) |  | 0.4045 | 0.4045 | 0.4178 | 0.4178 | yes |  | 0.0 |
| HBV (lower) |  | 0.0430 | 0.0428 | 0.2331 | 0.2330 | yes | C | 0.0 |
| HBV (upper) |  | 0.5737 | 0.5737 | 0.6299 | 0.6299 | yes | D | 0.0 |
| FUSE (900) |  | 0.4981 | 0.4981 | 0.5845 | 0.5846 | yes |  | 0.0 |
| FUSE (902) |  | 0.5609 | 0.5609 | 0.6051 | 0.6051 | yes | E | 0.0 |
| FUSE (904) |  | 0.5703 | 0.5703 | 0.5674 | 0.5675 | yes | F | 0.0 |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| BC | mHM (basin), HBV (lower) | 0.0685 | WSCP | +0.0069 |
| AC | SAC-SMA, HBV (lower) | 0.0654 | WSCP | +0.0114 |
| CE | HBV (lower), FUSE (902) | 0.0593 | WSCP | +0.0093 |
| CD | HBV (lower), HBV (upper) | 0.0572 | WSCP | +0.0015 |
| CF | HBV (lower), FUSE (904) | 0.0569 | WSCP | +0.0098 |
| BF | mHM (basin), FUSE (904) | 0.0474 | WSCDS | +0.0117 |
| AF | SAC-SMA, FUSE (904) | 0.0416 | WSCP | +0.0265 |
| BE | mHM (basin), FUSE (902) | 0.0386 | WSCDS | +0.0267 |
| AB | SAC-SMA, mHM (basin) | 0.0376 | WSCP | +0.0044 |
| DF | HBV (upper), FUSE (904) | 0.0372 | WSCP | +0.0001 |
| BD | mHM (basin), HBV (upper) | 0.0365 | WSCDS | +0.0265 |
| AD | SAC-SMA, HBV (upper) | 0.0360 | WSCP | -0.0024 |
| AE | SAC-SMA, FUSE (902) | 0.0348 | WSCP | +0.0104 |
| EF | FUSE (902), FUSE (904) | 0.0305 | WSCDS | +0.0045 |
| DE | HBV (upper), FUSE (902) | 0.0291 | WSCP | +0.0178 |

## Notes

- The measure is each basin's NSE on the test half, averaged over basins; scales, ranks and the cognitive diversity are taken inside each basin-half, and the fused flow stays in the models' units (`cfa/units.py`).
- The no-skill level is NSE 0 (the basin's own mean flow).

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## Whole validation period, every day scored by a choice made on the other half

| NSE over 1 Oct 1989 - 30 Sep 1999 (448 basins) | Mean | Median | Basins with NSE <= 0 |
|---|---|---|---|
| SAC-SMA (paper's Table 3, 447 basins) | 0.564 | 0.603 | - |
| VIC (basin) (paper's Table 3, 447 basins) | 0.518 | 0.551 | - |
| VIC (CONUS) (paper's Table 3, 447 basins) | 0.167 | 0.307 | - |
| mHM (basin) (paper's Table 3, 447 basins) | 0.627 | 0.666 | - |
| mHM (CONUS) (paper's Table 3, 447 basins) | 0.442 | 0.527 | - |
| HBV (lower) (paper's Table 3, 447 basins) | 0.237 | 0.416 | - |
| HBV (upper) (paper's Table 3, 447 basins) | 0.631 | 0.676 | - |
| FUSE (900) (paper's Table 3, 447 basins) | 0.587 | 0.639 | - |
| FUSE (902) (paper's Table 3, 447 basins) | 0.611 | 0.650 | - |
| FUSE (904) (paper's Table 3, 447 basins) | 0.582 | 0.622 | - |
| EA-LSTM ensemble (paper's Table 3, 447 basins) | 0.705 | 0.742 | - |
| LSTM ensemble (paper's Table 3, 447 basins) | 0.718 | 0.758 | - |
| SAC-SMA (here) | 0.562 | 0.603 | 14 |
| VIC (basin) (here) | 0.518 | 0.550 | 10 |
| VIC (CONUS) (here) | 0.168 | 0.306 | 41 |
| mHM (basin) (here) | 0.627 | 0.666 | 7 |
| mHM (CONUS) (here) | 0.441 | 0.527 | 29 |
| HBV (lower) (here) | 0.238 | 0.416 | 35 |
| HBV (upper) (here) | 0.631 | 0.675 | 9 |
| FUSE (900) (here) | 0.587 | 0.639 | 12 |
| FUSE (902) (here) | 0.611 | 0.650 | 10 |
| FUSE (904) (here) | 0.582 | 0.622 | 9 |
| Best single run, chosen on the other half: ARC of mHM (basin) (chosen on 1989-1994); ASC of HBV (upper) (chosen on 1994-1999) | 0.628 | 0.669 | 9 |
| CFA's choice, chosen on the other half: WSCP of SAC-SMA+mHM (basin)+HBV (lower)+HBV (upper)+FUSE (902)+FUSE (904) (chosen on 1989-1994); WSCDS of mHM (basin)+HBV (upper)+FUSE (902) (chosen on 1994-1999) | 0.659 | 0.689 | 4 |

CFA's choice minus the best single run, mean NSE over the basins: +0.0308 (95% CI over basins [+0.0236, +0.0390]); CFA ahead in 326 of 448 basins.

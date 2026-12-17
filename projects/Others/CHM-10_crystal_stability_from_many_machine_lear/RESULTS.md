# CHM-10: Formation energy of a candidate crystal, 82 machine-learned energy models

Run 2026-12-16 00:43 (0.33 min). 248,440 rows. Measure: MAE (lower is better). 82 ready-made scoring systems.

Paper to compare with: Riebesell J., Goodall R.E.A., Benner P., Chiang Y., Deng B., Ceder G., Asta M., Lee A.A., Jain A. and Persson K.A. (2025). A framework to evaluate machine learning crystal stability predictions. Nature Machine Intelligence 7, 836-847 (doi 10.1038/s42256-025-01055-1). The predictions fused here are the authors' own submissions, released on figshare.

## What was done, in order

1. **Split.** One random split (seed 0): 198,752 training items and 49,688 test items.
2. **Score.** The predicted formation energy (eV/atom) of 82 models submitted to Matbench Discovery, one per material of the WBM test set; each model was trained by its own authors on the Materials Project. Nothing is trained: the training part only serves to choose.
3. **Choose (training part only).** Chance level of MAE: 0.5883; 82 of 82 models beat it. Cognitive diversity of the 3321 pairs, sorted: the knee is at pair 462 of 3321; 82 candidates; kept (the best performers of the candidates): A = dpa-4-1-max-oam-pft, B = dpa-4-1-max-oam, C = equflashv2-45m-oam, D = hyff-mat-pro-v1-5, E = tace-oam-rra-preview, F = tece-oam-rra-1-0. The best single model (hyff-mat-pro-v1-5) is among them.
   Every group of two or more of them x 6 types = 342 combinations. The best single model and CFA's choice are the best on the training part's out-of-fold scores.
4. **Test.** Every candidate scored once on the test part.
5. **Compare.** Paired bootstrap of the test part (1,000 resamples).

## Answer

- Best single model (chosen on training): **hyff-mat-pro-v1-5** (score form): training 0.0176, test **0.0177**.
- CFA's choice (chosen on training): **WSCDS of ACD** (dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5): training 0.0175, test **0.0175**.
- No skill on the test part (the training median): 0.5934.
- Test difference, CFA minus best single (+ = CFA better): 95% interval [+0.0001, +0.0003]: **beat the best single model**.
- Upper bounds, chosen on the test part itself (how some papers report; not a result): best single 0.0177 (hyff-mat-pro-v1-5), best combination 0.0175 (WSCP of ACDF).

On the test part, 96 of 342 combinations score better than the best single model, and 162 beat every one of their own members (positive cases).

| Weighting | score combinations better than the best single | rank combinations better than the best single |
|---|---|---|
| Average | 32 of 57 | 0 of 57 |
| Diversity strength | 32 of 57 | 0 of 57 |
| Performance | 32 of 57 | 0 of 57 |

## Beside the paper's numbers

| | Value |
|---|---|
| F1 of the stability decision, the paper's universal interatomic potentials | 0.57 to 0.82 |
| discovery acceleration factor, the paper's best | up to 6x |
| Reproduced here: hyff-mat-pro-v1-5 (its own MAE on these materials, eV/atom) | 0.0158 |
| Reproduced here: dpa-4-1-max-oam (its own MAE on these materials, eV/atom) | 0.0158 |
| Reproduced here: dpa-4-1-max-oam-pft (its own MAE on these materials, eV/atom) | 0.0158 |
| Reproduced here: tece-oam-rra-1-0 (its own MAE on these materials, eV/atom) | 0.0164 |
| Reproduced here: equiformer-v3-oam (its own MAE on these materials, eV/atom) | 0.0165 |
| Ours: best single, chosen on training (test part) | 0.0177 |
| Ours: CFA's choice, chosen on training (test part) | 0.0175 |

## Best of each kind (chosen on training, scored on test)

| Pick | Combination | Training | Test | Test 95% CI | vs best single (95% CI) |
|---|---|---|---|---|---|
| best_single | ASC of hyff-mat-pro-v1-5 | 0.0176 | 0.0177 | [0.0172, 0.0183] | - |
| cfa | WSCDS of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| type:ASC | ASC of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| type:ARC | ARC of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5, tace-oam-rra-preview | 0.3186 | 0.3204 | [0.3179, 0.3228] | [-0.3051, -0.3001] worse than the best single model |
| type:WSCDS | WSCDS of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| type:WRCDS | WRCDS of dpa-4-1-max-oam-pft, dpa-4-1-max-oam, equflashv2-45m-oam, hyff-mat-pro-v1-5, tace-oam-rra-preview, tece-oam-rra-1-0 | 0.3186 | 0.3203 | [0.3179, 0.3228] | [-0.3051, -0.3001] worse than the best single model |
| type:WSCP | WSCP of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| type:WRCP | WRCP of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5, tace-oam-rra-preview | 0.3186 | 0.3204 | [0.3179, 0.3228] | [-0.3051, -0.3001] worse than the best single model |
| k2 | WSCDS of dpa-4-1-max-oam-pft, hyff-mat-pro-v1-5 | 0.0175 | 0.0176 | [0.0170, 0.0181] | [+0.0001, +0.0002] beat the best single model |
| k3 | WSCDS of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| k4 | WSCP of dpa-4-1-max-oam-pft, equflashv2-45m-oam, hyff-mat-pro-v1-5, tece-oam-rra-1-0 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| k5 | WSCP of dpa-4-1-max-oam-pft, dpa-4-1-max-oam, equflashv2-45m-oam, hyff-mat-pro-v1-5, tece-oam-rra-1-0 | 0.0175 | 0.0175 | [0.0170, 0.0180] | [+0.0001, +0.0003] beat the best single model |
| k6 | WSCP of dpa-4-1-max-oam-pft, dpa-4-1-max-oam, equflashv2-45m-oam, hyff-mat-pro-v1-5, tace-oam-rra-preview, tece-oam-rra-1-0 | 0.0175 | 0.0176 | [0.0170, 0.0181] | [+0.0000, +0.0002] beat the best single model |

## Every model

The MAE of each system's own scores, on each part.

| Model | Kind | Training (score) | Training (rank) | Test (score) | Test (rank) | Beats chance | Selected | Seconds |
|---|---|---|---|---|---|---|---|---|
| alchembert |  | 0.1037 | 0.3340 | 0.1042 | 0.3360 | yes |  | 0.0 |
| alignn-ff-mptrj |  | 0.0491 | 0.3214 | 0.0492 | 0.3229 | yes |  | 0.0 |
| alignn |  | 0.0918 | 0.3336 | 0.0919 | 0.3353 | yes |  | 0.0 |
| allegro-mp-l-0-1 |  | 0.0418 | 0.3200 | 0.0420 | 0.3215 | yes |  | 0.0 |
| allegro-oam-l-0-1 |  | 0.0211 | 0.3188 | 0.0211 | 0.3205 | yes |  | 0.0 |
| alphanet-v1-mptrj |  | 0.0411 | 0.3218 | 0.0411 | 0.3243 | yes |  | 0.0 |
| alphanet-v1-oam |  | 0.0255 | 0.3194 | 0.0255 | 0.3209 | yes |  | 0.0 |
| bam-mp-core |  | 0.0567 | 0.3223 | 0.0569 | 0.3239 | yes |  | 0.0 |
| bam-mp-dens |  | 0.0408 | 0.3208 | 0.0410 | 0.3226 | yes |  | 0.0 |
| bowsr |  | 0.1012 | 0.3361 | 0.1006 | 0.3372 | yes |  | 0.0 |
| cgcnn-p |  | 0.1087 | 0.3372 | 0.1084 | 0.3386 | yes |  | 0.0 |
| cgcnn |  | 0.1442 | 0.3485 | 0.1443 | 0.3497 | yes |  | 0.0 |
| chgnet-0-3-0 |  | 0.0570 | 0.3232 | 0.0569 | 0.3254 | yes |  | 0.0 |
| dpa-3-1-3m-ft |  | 0.0222 | 0.3189 | 0.0224 | 0.3207 | yes |  | 0.0 |
| dpa-3-1-mptrj |  | 0.0349 | 0.3200 | 0.0350 | 0.3214 | yes |  | 0.0 |
| dpa-4-0-1-pro-mptrj |  | 0.0279 | 0.3194 | 0.0279 | 0.3210 | yes |  | 0.0 |
| dpa-4-0-pro-mptrj |  | 0.0291 | 0.3194 | 0.0291 | 0.3210 | yes |  | 0.0 |
| dpa-4-1-air-oam |  | 0.0195 | 0.3188 | 0.0196 | 0.3205 | yes |  | 0.0 |
| dpa-4-1-max-oam-pft |  | 0.0180 | 0.3187 | 0.0180 | 0.3205 | yes | A | 0.0 |
| dpa-4-1-max-oam |  | 0.0180 | 0.3187 | 0.0180 | 0.3204 | yes | B | 0.0 |
| dpa-4-1c-air-oam |  | 0.0341 | 0.3195 | 0.0342 | 0.3210 | yes |  | 0.0 |
| dpa3-v1-mptrj |  | 0.0393 | 0.3203 | 0.0392 | 0.3223 | yes |  | 0.0 |
| dpa3-v1-openlam |  | 0.0224 | 0.3189 | 0.0225 | 0.3208 | yes |  | 0.0 |
| dpa3-v2-mptrj |  | 0.0366 | 0.3200 | 0.0368 | 0.3216 | yes |  | 0.0 |
| dpa3-v2-openlam |  | 0.0218 | 0.3189 | 0.0219 | 0.3206 | yes |  | 0.0 |
| ema-gnn |  | 0.0774 | 0.3289 | 0.0776 | 0.3311 | yes |  | 0.0 |
| eqnorm-mptrj |  | 0.0374 | 0.3204 | 0.0374 | 0.3221 | yes |  | 0.0 |
| equflash-29m-oam |  | 0.0195 | 0.3188 | 0.0196 | 0.3205 | yes |  | 0.0 |
| equflashv2-45m-oam |  | 0.0182 | 0.3187 | 0.0182 | 0.3204 | yes | C | 0.0 |
| equiformer-v3-mp |  | 0.0274 | 0.3192 | 0.0273 | 0.3207 | yes |  | 0.0 |
| equiformer-v3-oam |  | 0.0187 | 0.3188 | 0.0189 | 0.3206 | yes |  | 0.0 |
| eqv2-m-omat-salex-mp |  | 0.0189 | 0.3190 | 0.0190 | 0.3208 | yes |  | 0.0 |
| eqv2-s-dens-mp |  | 0.0344 | 0.3196 | 0.0347 | 0.3214 | yes |  | 0.0 |
| esen-30m-mp |  | 0.0318 | 0.3195 | 0.0321 | 0.3213 | yes |  | 0.0 |
| esen-30m-oam |  | 0.0194 | 0.3188 | 0.0195 | 0.3206 | yes |  | 0.0 |
| esnet |  | 0.1137 | 0.3365 | 0.1142 | 0.3388 | yes |  | 0.0 |
| gnome |  | 0.0368 | 0.3212 | 0.0372 | 0.3235 | yes |  | 0.0 |
| grace-1l-oam |  | 0.0304 | 0.3191 | 0.0307 | 0.3210 | yes |  | 0.0 |
| grace-2l-mptrj |  | 0.0502 | 0.3217 | 0.0502 | 0.3235 | yes |  | 0.0 |
| grace-2l-oam-l |  | 0.0221 | 0.3189 | 0.0222 | 0.3206 | yes |  | 0.0 |
| grace-2l-oam |  | 0.0229 | 0.3189 | 0.0230 | 0.3208 | yes |  | 0.0 |
| grace-3l-oam-l |  | 0.0191 | 0.3188 | 0.0192 | 0.3207 | yes |  | 0.0 |
| gxtnet-s-oam |  | 0.0308 | 0.3206 | 0.0307 | 0.3223 | yes |  | 0.0 |
| hienet |  | 0.0389 | 0.3204 | 0.0389 | 0.3220 | yes |  | 0.0 |
| hyff-mat-flash-v1-5 |  | 0.0278 | 0.3192 | 0.0277 | 0.3206 | yes |  | 0.0 |
| hyff-mat-pro-v1-5 |  | 0.0176 | 0.3187 | 0.0177 | 0.3206 | yes | D | 0.0 |
| ilmlip-s-oam-mpa |  | 0.0332 | 0.3197 | 0.0333 | 0.3214 | yes |  | 0.0 |
| ilmlip-xl-oam-mpa |  | 0.0214 | 0.3188 | 0.0215 | 0.3205 | yes |  | 0.0 |
| ilmlip-xxl-oam-mpa |  | 0.0203 | 0.3188 | 0.0203 | 0.3205 | yes |  | 0.0 |
| m3gnet |  | 0.0665 | 0.3259 | 0.0667 | 0.3284 | yes |  | 0.0 |
| mace-mp-0 |  | 0.0535 | 0.3226 | 0.0538 | 0.3245 | yes |  | 0.0 |
| mace-mpa-0 |  | 0.0276 | 0.3193 | 0.0277 | 0.3210 | yes |  | 0.0 |
| mace-soyo-mptrj |  | 0.0391 | 0.3205 | 0.0393 | 0.3221 | yes |  | 0.0 |
| mace-soyo-oam |  | 0.0206 | 0.3188 | 0.0207 | 0.3206 | yes |  | 0.0 |
| matris-10m-mp |  | 0.0296 | 0.3194 | 0.0299 | 0.3215 | yes |  | 0.0 |
| matris-10m-oam |  | 0.0192 | 0.3188 | 0.0193 | 0.3208 | yes |  | 0.0 |
| matris-v050-mptrj |  | 0.0354 | 0.3199 | 0.0355 | 0.3217 | yes |  | 0.0 |
| mattersim-v1-5m |  | 0.0235 | 0.3191 | 0.0239 | 0.3211 | yes |  | 0.0 |
| megnet |  | 0.1256 | 0.3387 | 0.1257 | 0.3400 | yes |  | 0.0 |
| mena-lam-6 |  | 0.0206 | 0.3188 | 0.0207 | 0.3204 | yes |  | 0.0 |
| mobius-oam |  | 0.0222 | 0.3189 | 0.0224 | 0.3208 | yes |  | 0.0 |
| nequip-mp-l-0-1 |  | 0.0405 | 0.3207 | 0.0407 | 0.3226 | yes |  | 0.0 |
| nequip-oam-l-0-1 |  | 0.0214 | 0.3189 | 0.0214 | 0.3206 | yes |  | 0.0 |
| nequip-oam-xl-0-1 |  | 0.0202 | 0.3188 | 0.0203 | 0.3204 | yes |  | 0.0 |
| nequix-mp-1-pft |  | 0.0413 | 0.3209 | 0.0416 | 0.3224 | yes |  | 0.0 |
| nequix-mp-1 |  | 0.0414 | 0.3209 | 0.0416 | 0.3223 | yes |  | 0.0 |
| orb-v2-mptrj |  | 0.0428 | 0.3210 | 0.0430 | 0.3231 | yes |  | 0.0 |
| orb-v2 |  | 0.0276 | 0.3199 | 0.0276 | 0.3218 | yes |  | 0.0 |
| orb-v3 |  | 0.0259 | 0.3196 | 0.0257 | 0.3210 | yes |  | 0.0 |
| pet-oam-xl-1-0-0 |  | 0.0197 | 0.3187 | 0.0198 | 0.3205 | yes |  | 0.0 |
| prophet-oame-mbd |  | 0.0190 | 0.3188 | 0.0190 | 0.3204 | yes |  | 0.0 |
| race-v2-1-9m-oam-replay |  | 0.0200 | 0.3188 | 0.0201 | 0.3205 | yes |  | 0.0 |
| sevennet-0 |  | 0.0455 | 0.3218 | 0.0456 | 0.3234 | yes |  | 0.0 |
| sevennet-l3i5 |  | 0.0415 | 0.3210 | 0.0418 | 0.3222 | yes |  | 0.0 |
| sevennet-mf-ompa |  | 0.0215 | 0.3189 | 0.0216 | 0.3207 | yes |  | 0.0 |
| sevennet-omni-i12 |  | 0.0206 | 0.3188 | 0.0208 | 0.3205 | yes |  | 0.0 |
| tace-oam-l |  | 0.0201 | 0.3188 | 0.0201 | 0.3206 | yes |  | 0.0 |
| tace-oam-rra-preview |  | 0.0186 | 0.3187 | 0.0187 | 0.3206 | yes | E | 0.0 |
| tace-v1-oam-m |  | 0.0220 | 0.3189 | 0.0219 | 0.3206 | yes |  | 0.0 |
| tece-oam-rra-1-0 |  | 0.0182 | 0.3187 | 0.0182 | 0.3205 | yes | F | 0.0 |
| voronoi-rf |  | 0.1366 | 0.3529 | 0.1368 | 0.3541 | yes |  | 0.0 |
| wrenformer |  | 0.0989 | 0.3329 | 0.0997 | 0.3345 | yes |  | 0.0 |

## Other measures

Each is a separate run of steps 3-5 with that measure (cuts for class labels chosen on training).

| Measure | Selected | Best single (test) | CFA's choice (test) | Difference (95% CI) |
|---|---|---|---|---|
| RMSE | dpa-4-1-max-oam-pft, dpa-4-1-max-oam, equflashv2-45m-oam, hyff-mat-pro-v1-5, mena-lam-6, nequip-oam-xl-0-1 | hyff-mat-pro-v1-5 (ASC): 0.0641 | WSCDS of dpa-4-1-max-oam+equflashv2-45m-oam+hyff-mat-pro-v1-5+mena-lam-6+nequip-oam-xl-0-1: 0.0627 | [+0.0008, +0.0020] beat the best single model |

## Pairs of the selected models

| Pair | Models | CD | Best type (training) | Gain over the better member (test) |
|---|---|---|---|---|
| DF | hyff-mat-pro-v1-5, tece-oam-rra-1-0 | 0.0021 | WSCP | +0.0001 |
| EF | tace-oam-rra-preview, tece-oam-rra-1-0 | 0.0021 | WSCDS | +0.0001 |
| BD | dpa-4-1-max-oam, hyff-mat-pro-v1-5 | 0.0020 | WSCP | +0.0001 |
| BE | dpa-4-1-max-oam, tace-oam-rra-preview | 0.0020 | WSCDS | +0.0001 |
| CF | equflashv2-45m-oam, tece-oam-rra-1-0 | 0.0019 | ASC | +0.0004 |
| BC | dpa-4-1-max-oam, equflashv2-45m-oam | 0.0018 | WSCDS | +0.0003 |
| AF | dpa-4-1-max-oam-pft, tece-oam-rra-1-0 | 0.0016 | WSCP | +0.0003 |
| AB | dpa-4-1-max-oam-pft, dpa-4-1-max-oam | 0.0015 | WSCP | +0.0001 |
| AD | dpa-4-1-max-oam-pft, hyff-mat-pro-v1-5 | 0.0006 | WSCDS | +0.0002 |
| AE | dpa-4-1-max-oam-pft, tace-oam-rra-preview | 0.0005 | WSCP | +0.0001 |
| AC | dpa-4-1-max-oam-pft, equflashv2-45m-oam | 0.0005 | WSCP | +0.0003 |
| CE | equflashv2-45m-oam, tace-oam-rra-preview | 0.0003 | WSCP | +0.0001 |
| DE | hyff-mat-pro-v1-5, tace-oam-rra-preview | 0.0002 | WSCP | -0.0001 |
| CD | equflashv2-45m-oam, hyff-mat-pro-v1-5 | 0.0002 | WSCDS | +0.0001 |
| BF | dpa-4-1-max-oam, tece-oam-rra-1-0 | 0.0002 | WSCP | +0.0003 |

## Notes

- Matbench Discovery asks a classification question (is the material on the convex hull?) from a regression prediction (its formation energy). This run fuses the energies, which is what the models produce, and the stability decision is scored further down exactly as the benchmark computes it.
- Five models have a diverged relaxation among their predictions: the 26 materials where any model fell outside the DFT range by more than 5 eV/atom are left out, rather than any model's numbers being clipped. The count hardly depends on the margin (31 materials at 2 eV/atom, 20 at 50), so this is not a tuned threshold. Two models (sevennet-0 and grace-2l-mptrj) still carry errors of 10^16 eV/atom and more from relaxations that ran away on materials that are kept; nothing is done about them, and the selection's own test against the training mean is what drops them.
- The 82 columns are model variants, not 82 independent ideas: several families submitted two or more (DPA-3 and DPA-4 in eight variants, GRACE in five, Allegro, eSEN, MatRIS and SevenNet in two or three), usually the same architecture trained on a different data set. Variants of one family should be alike, which is what cognitive diversity is for.
- WBM is one test set, not a train/test split: every model was trained on the Materials Project and none of them saw these materials. The 80/20 split here only separates the materials that choose the combination from the materials it is judged on.

Figures: figures/combos.png (every combination on the test part), figures/rsc.png, figures/knee.png, figures/cd.png.

## In the forecasts' own units (no fitted line)

The usual last step fits a line from the fused, scaled score to the target on the training part; when the target's level shifts between the training and the test period, that line moves every forecast the wrong way. Here the score combinations are weighted means of the forecasts themselves (rank combinations: the fused rank read off the training part's distribution of the target), and everything is again chosen on the training part (`cfa/units.py`).

CFA's choice minus the best single system, in the forecasts' own units, on all 49,688 test items: +0.0005 [+0.0004, +0.0006]: beat the best single model. Best single system, chosen on training: hyff-mat-pro-v1-5 (ASC), 0.0158; CFA's choice: WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0, 0.0153.


## The benchmark's own question: is the material on the convex hull?

Matbench Discovery scores a model by how well the energy it predicts separates the materials that lie on the convex hull from those that do not. A model's predicted energy above the hull is the DFT value plus the model's energy error, as the benchmark computes it. On the 49,688 test materials, 16.5% of which are on the hull (so a model without skill that calls everything stable has precision 0.165 and a discovery acceleration factor of 1):

| Energy | MAE (eV/atom) | F1 | Precision | Recall | Discovery acceleration |
|---|---|---|---|---|---|
| hyff-mat-pro-v1-5 | 0.0158 | 0.9238 | 0.9159 | 0.9319 | 5.54 |
| dpa-4-1-max-oam | 0.0158 | 0.9270 | 0.9362 | 0.9180 | 5.66 |
| dpa-4-1-max-oam-pft | 0.0159 | 0.9246 | 0.9134 | 0.9362 | 5.53 |
| tece-oam-rra-1-0 | 0.0165 | 0.9181 | 0.9122 | 0.9240 | 5.52 |
| equiformer-v3-oam | 0.0167 | 0.9201 | 0.9142 | 0.9261 | 5.53 |
| best single, chosen on the choosing part (hyff-mat-pro-v1-5) | 0.0158 | 0.9238 | 0.9159 | 0.9319 | 5.54 |
| CFA in the models' own units (WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0) | 0.0153 | 0.9303 | 0.9292 | 0.9314 | 5.62 |

The paper reports F1 between 0.57 and 0.82 for its universal interatomic potentials and a discovery acceleration factor of up to 6, on all of WBM rather than this test part.

## Every material, by choices made on the others

The leaderboard ranks a model over all of WBM, not over a test part, so the same is done here: five folds of the 248,440 materials, and each fold's energy fused by a combination chosen on the other four. Both are in the models' own units (weighted means of the predicted energies).

| Over all materials | MAE (eV/atom) |
|---|---|
| best single model, chosen on the other folds | 0.0158 |
| CFA's choice, chosen on the other folds | 0.0153 |
| the best of the 82 models by its own MAE (hyff-mat-pro-v1-5) | 0.0158 |

Choices, one per fold: WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+equflashv2-45m-oam+hyff-mat-pro-v1-5; WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0; WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0; WSCP of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0; WSCDS of dpa-4-1-max-oam-pft+dpa-4-1-max-oam+hyff-mat-pro-v1-5+tece-oam-rra-1-0.

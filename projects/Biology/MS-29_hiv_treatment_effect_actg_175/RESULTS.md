# MS-29: HIV treatment effect (ACTG 175): two outcome models, then a treatment rule

Run 2026-12-13 08:26 (1.0 min). Phase 2 (five very different models, knee only) in each arm.

Paper to compare with: Hammer S.M., Katzenstein D.A., Hughes M.D., Gundacker H., Schooley R.T., Haubrich R.H., Henry W.K., Lederman M.M., Phair J.P., Niu M., Hirsch M.S., Merigan T.C. (1996). A trial comparing nucleoside monotherapy with combination therapy in HIV-infected adults with CD4 cell counts from 200 to 500 per cubic millimeter. New England Journal of Medicine 335(15), 1081-1090

## What was done, in order

1. **Split.** One random split (seed 0), stratified by arm: 80% training, 20% test; repeated on 10 more splits (seeds 1-10).
2. **Outcome model per arm (a T-learner).** In each arm, five models scored the arm's training patients out of fold and every test patient once; CFA's choice and the best single model were chosen on the training part (RMSE).
3. **Effect and rule.** For every test patient, effect = predicted CD4 count under the other regimens minus under ZDV alone; the rule gives the other regimens when the effect is positive. One rule from each arm's CFA choice, one from each arm's best single model.
4. **Value.** The mean CD4 count at 20 weeks if the test patients had been treated as a rule says, estimated by inverse-probability weighting from the patients whose actual arm agrees with the rule (randomised: 75% to the other regimens).
5. **Compare.** Paired bootstrap of the test patients (1,000 resamples): the CFA rule's value minus the single-model rule's value; over 11 splits, the corrected resampled t-test.

## Step 1: the outcome model of each arm (RMSE of the CD4 count at 20 weeks)

| Arm | Patients (training / test) | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|
| [zidovudine alone](arm_0_zdv/RESULTS.md) | 426 / 106 | ridge regression 93.3 | WSCP of ridge+svr 91.2 | [-1.4, +5.7] no gain shown | 8 of 11 (p = 0.439) |
| [the other three regimens](arm_1_other/RESULTS.md) | 1,285 / 322 | ridge regression 120.4 | WRCP of ridge+mlp 120.8 | [-1.3, +0.8] no gain shown | 4 of 11 (p = 0.791) |

## Steps 2-3: the treatment rules (main split)

| Rule | Share of test patients given the other regimens | Value: mean CD4 count at 20 weeks |
|---|---|---|
| from CFA's choice in each arm | 94% | 376.5 |
| from the best single model in each arm | 99% | 381.3 |
| everyone the other regimens | 100% | 380.7 |
| everyone ZDV alone | 0% | 336.6 |

CFA rule minus single-model rule, 95% bootstrap interval [-12.8, +1.8] cells per cubic millimetre: **no gain shown**.

Over 11 splits: the CFA rule's value higher in 3, equal in 0, lower in 8; mean difference -2.1; corrected resampled t-test p = 0.277: **no gain shown**.

## Beside the paper

Hammer et al. (1996) found the three other regimens better than ZDV alone. In this file the mean CD4 count at 20 weeks is 336 with ZDV alone and 383 with the other regimens (baseline 353 and 350); the paper's own endpoints (a 50% fall in CD4 count, AIDS or death) are not used here.

## Notes

- The arm variable is the file's 'treat' (ZDV alone against the other three regimens together), so there are two outcome models; the trial itself compared four arms.
- Left out of the inputs: the arm, follow-up time and the failure indicator, being off treatment before 96 weeks, and the CD8 count at 20 weeks (all known only later); earlier ZDV use (the same for everyone).
- A rule that gives everyone the other regimens has the value of 'everyone the other regimens'; when both rules do that, their difference is exactly zero.

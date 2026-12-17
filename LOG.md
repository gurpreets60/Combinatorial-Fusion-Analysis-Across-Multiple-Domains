# Project log

Newest first. One entry per working session: what changed, why, and the headline numbers. Times are EST.

## 2026-12-16 00:20 to 01:10: 82 crystal-energy models, CASP16's accuracy estimators, TREC-COVID's own runs

- **Asked.** Stop waiting on the three blocked problems and look for other data sets instead; keep adding them to the
  catalogue and run CFA on each one that is ready.
- **Where the search went.** Benchmarks that publish **per-item predictions of many published systems**, since that is the
  design with 22 beats and nothing worse in 42 runs. Six new problems are in `catalog/projects/42_more_systems.toml`
  (the catalogue now holds 284, with 6 new papers checked on Crossref), three of them run today.
- **CHM-10, 82 machine-learned energy models (Matbench Discovery).** The largest set of ready-made systems in the
  catalogue after ProteinGym: every model submitted to the live leaderboard predicted the formation energy of the same
  WBM materials, and figshare holds one gzipped CSV per model (129 MB in all). 248,440 materials kept (the 26 where any
  model's relaxation diverged are left out, a count that hardly moves with the margin), 16.4% of them on the convex hull.
  - **In the models' own units** (weighted means of the predicted energies), CFA WSCDS of four models **0.0153 eV/atom
    against 0.0158** for the best of the 82 (hyff-mat-pro-v1.5), **beat** [+0.0004, +0.0006]: 3.2% of the error of the best
    published model removed. The scaled design with its fitted line also beats, but at a much worse level (0.0175 against
    0.0177), which is the clearest case yet for `cfa/units.py`: a least-squares line from a min-max scaled score cannot
    reproduce an energy to 16 meV/atom.
  - **On the benchmark's own question** (is the material on the hull? predicted hull distance = the DFT value plus the
    model's energy error, as Matbench Discovery computes it): CFA **F1 0.9303** against 0.9238 for the best single model
    and 0.9270 for the best of the five, with the discovery acceleration factor 5.62 against 5.54. CFA beats every one of
    the five best models on F1.
  - **Over all 248,440 materials**, which is how the leaderboard ranks a model, each fold fused by a combination chosen on
    the other four: CFA **0.0153 against 0.0158**. Four of the five folds chose the same four models, so the choice is not
    an artefact of one split.
  - Two models (sevennet-0, grace-2l-mptrj) carry errors of 10^16 eV/atom and more from runaway relaxations on materials
    that are kept. Nothing was done about them by hand: the selection's own test against the training mean drops them.
- **BIO-21, CASP16's accuracy estimators.** A second round for BIO-17's design. CASP15 narrowed the category to quaternary
  structure and CASP16 kept it there, so the targets are complexes; the observed accuracy is lDDT, the unit the estimates
  are given in. 12,021 predicted structures of 35 targets, 23 of 31 estimation groups kept.
  - **Correlation per target:** CFA WSCDS of five groups 0.7637 against 0.7260 for the best single group (QA314); the main
    split's seven test targets give no verdict, but CFA is **ahead in 11 of 11 splits, mean +0.0737, t = 4.70, p < 0.001:
    beat**. Over all 35 targets by choices made on the other folds, 0.8318 against 0.7334.
  - **Picking the best structure:** CFA 0.7887 against 0.7861, beat on the main split by a hair, but ahead in only 2 of 11
    splits (p = 0.554, no gain shown). Choosing which structure is best is the harder half, and the groups are close: the
    loss against the best structure available is 0.0379 for CFA and 0.0377 for the best single group.
  - The join cost an hour: the official table keeps the oligomer suffix (`T1201TS014_1o`) that the QA files also carry, and
    stripping it on one side only silently dropped 13 of the 35 targets. Both sides are stripped now.
- **TXT-17, the TREC-COVID participants' own runs.** Combinatorial fusion's first published use was on retrieval systems
  (Hsu & Taksa 2005); this is that setting with a competition's own 126 entries as the systems and nothing run by us.
  50 topics, 84,564 topic-article items, NDCG@10 inside each topic.
  - CFA 0.8521 against **0.8630** for the best single run: **no gain shown**, and ahead in only 1 of 11 splits.
  - But the best "single system" is not a retrieval system: the **UPrrf runs are reciprocal rank fusions of about a
    hundred runs each**, built by one team on the whole pool. Against the two fusion methods this literature compares
    against, applied to the same 126 runs, CFA is well ahead: **CombSUM 0.8093, reciprocal rank fusion 0.7968**, CFA
    0.8521. So selective fusion of two runs beats averaging all 126 by a wide margin, and still loses to a team's own
    hand-built fusion of the same pool. The strictest benchmark in the catalogue so far.
- **Catalogued, not yet run.** FCS-04 (the ECB's individual professional forecasters, 111 quarterly rounds, open and
  downloaded; what is missing is the realised euro-area series and a decision on which vintage counts - and the paper,
  Genre et al. 2013, asked exactly whether anything beats these forecasters' simple average and found almost nothing
  does); MLB-02 (the AutoML Benchmark's per-fold predictions: the documentation describes the files, the published
  results expose only the scores); BIO-22 (CAFA's participant predictions: assessment papers open, no bulk download
  found, and the predictions are sparse); BIO-23 (Open Problems in single-cell: the leaderboard is published, the methods'
  per-cell outputs are not stated to be).
- **Looked at and set aside.** GEFCom2014 (the data is on the organiser's blog, the 581 teams' own forecasts are not
  published); the IRI ENSO plume (the monthly figure shows every model, no archive of the model-by-model forecasts was
  found); a PyPI package of per-image ImageNet logits (one model at a time, no paper, a personal repository);
  ASlib (47 algorithm-selection scenarios, open and 39 MB, with every solver's runtime per instance - but the task is to
  pick a solver from instance features, not to fuse scores of the same quantity, so a fusion design would have to be
  invented; MS-08 already holds it as a multi-step project); CASP15's accuracy estimates (the category was narrowed to
  complexes that year and the round's own result tables are per-target text, so CASP16 was the better round to take).
- **TXT-12 resolved as blocked, with the reason.** The 2 GB archive the mt-metrics-eval README names answers every request,
  HEAD or ranged GET, with 403 AccessDenied, and the bucket refuses listing (401). No mirror of the per-segment metric
  scores exists that a search could find; the WMT findings papers point back to the same repository.
- **Engine.** `cfa/data.py`: `fetch` now makes the parent folder, so a project can keep its downloads in sub-folders
  (`preds/<model>.csv.gz`). `cfa/gains.py`: four rows added to the table of the papers' own numbers, all in the setting the
  benchmark itself uses (every item scored by choices made on the other folds) - CHM-10 +0.0005 eV/atom against the best of
  the 82 leaderboard models, BIO-21 +0.0723 correlation and -0.0056 on picking the top model against CASP16's best
  estimation group, TXT-17 -0.0123 NDCG@10 against the round's winning entry.
- **Reports refreshed.** `cfa.summary` (220 projects), `cfa.gains` (218 runs, 59 beat), `cfa.diversity`. Engine checks pass.

## 2026-12-15 13:10 to 20:45: a search for more multi-system studies; RSV hub, CASF-2016 docking models, three newsrooms, three leaf descriptors

- **Asked.** Look at the current approaches, then find more studies to apply CFA to; do the research, note every data set in
  the catalog (so `DATASETS_AND_PAPERS.md` has it), and keep searching and implementing.
- **Where to look.** `projects/GAINS.md` at 207 runs: scoring systems that see different information beat the best single
  system in 20 of 37 runs and were **never worse** (median 8.3% of the error removed), while five or ten models on the same
  inputs beat in 35 of 170 and were worse in 26. So the search was for published benchmarks whose **per-item predictions of
  many systems** are downloadable, each with a paper's number to compare against.
- **Nine new problems in the catalog** (`catalog/projects/41_more_systems.toml`; the catalog now has 277, with 7 new papers
  checked on Crossref or arXiv). Every link was requested once on 2026-12-15 and the access field says what came back:
  - **open and run today:** MED-42 (US RSV Forecast Hub), BIO-19 (CASF-2016 binding affinity from 17 published models),
    TXT-16 (3-Sources: one news source per view);
  - **open, heavy:** ENV-12 (CSEP's ten years of next-day earthquake forecasts from 25 models, 9 groups; Serafini et al. 2025,
    one 56 GB archive), AGR-11 (GGCMI phase 1: 14 global crop models, 0.7 to 2 GB per model and crop);
  - **open, a design question first:** TXT-15 (HELM's public per-instance results of dozens of language models; its
    multiple-choice runs record the chosen option, not a score per option, so fusing them is weighted voting unless runs with
    per-option scores are used). This replaces the blocked route to TXT-14;
  - **blocked, and why:** FIN-20 (the M6 competition's 226 teams: the organisers' readme documents submissions.csv, but the
    file is not in the repository, HTTP 404), MED-43 (the CDC West Nile virus challenge: 14 teams' binned county forecasts are
    public, but the truth, ArboNET counts per county and year, needs CDC's data-use agreement; the public pages give only
    multi-year average incidence), BIO-20 (CAMEO's per-target quality-estimation scores: no bulk download found).
  - Also looked at and set aside: the 2015 dengue challenge (only the data is public, not the teams' forecasts), LETOR 4.0
    (still only OneDrive links), TabArena's per-split predictions (not hosted; the raw tier is about 100 GB per method type).
- **MED-42, RSV hospital admissions from the forecast hub's teams** (Johns Hopkins and the CDC; 13 RSV-NET jurisdictions,
  0 to 3 weeks ahead, seasons 2023-24 and 2024-25). Which week a horizon means had to be settled from the files: the hub's
  submission page says horizon 0 is the week starting on origin_date (a Sunday), but the 86,480 rows of the hub's own
  ensemble files carry `target_end_date = origin_date + 7 x horizon - 1`, and the hub's baseline reproduces the week ending
  the Saturday before origin_date almost exactly (MAE 11.5 at horizon -1, against 27.3 a week later), so the second reading
  is used. Only the weeks every kept team forecast are kept, so every system scores every item.
  - **Both seasons** (3 teams; 2023-24 chooses, 2024-25 tests, 928 test items): CFA (ASC of CU-RSV_SVIRS and
    UGA_flucast-INFLAenza) **MAE 66.6 against 96.3** for the best single team chosen on training, **beat** [+21.5, +38.6];
    in the forecasts' own units 70.5 against 97.9, beat. Against the hub's own ensemble on the 480 test items it forecast:
    86.3 against 102.9, **beat the ensemble** [+7.8, +24.8]. The first epidemic hub here where CFA beat the hub's ensemble
    (MED-40 and MED-41 did not).
  - **The 2024-25 season alone** (5 teams, 513 complete items, split by forecast date): no gain shown on the scaled scores
    (59.2 against 57.1), but in the forecasts' own units CFA 52.3 against 56.3, beat [+0.2, +7.8]; beat the ensemble again.
  - Note: between the two seasons the best single team changed (UGA on training, CEPH on the test season), and CFA beat even
    the team that was best on the test part (66.6 against 69.2).
- **BIO-19, CASF-2016 binding affinity from 17 published scoring models.** The lab's home ground (Yang, Chen, Shen, Kristal
  and Hsu 2005 fused docking scoring functions). PDBbind's own site blocks scripts, but a 2026 reproducibility audit (Eaves,
  Needs and Woldring, Michigan State) re-ran 17 published pipelines on the same 285 complexes and released every per-complex
  prediction, each model's published correlation and its own rerun, under CC0.
  - Main split (57 test complexes): CFA (ASC of 5 models) Pearson **0.9008 against 0.8826**, no gain shown [-0.015, +0.058].
  - Over the 11 splits: CFA ahead in **11 of 11**, mean +0.0290, corrected resampled t-test t = 3.66, **p = 0.004: beat**.
  - Every complex scored by a choice made on the other four fifths (five folds, as in BIO-13): CFA **0.8915**, the best
    single rerun 0.8641, the best of the audit's reruns 0.8620 (saCNN), and the best **published** value 0.8810
    (TopoFormer, from its own paper). CFA's pick was WSCP of GIGN, delta_LinF9_XGB and saCNN (and one or two more) in every fold.
  - The audit itself found only 9 of the 17 reruns reproduced the published correlation (ConBAP 0.42 against a published
    0.864, ET-Score 0.40 against 0.827), so the fusion is over the reruns, which are the scores that exist per complex.
- **TXT-16, one newsroom per view (3-Sources).** 169 news stories that the BBC, Reuters and The Guardian all reported, six
  topics, each newsroom's own words as a view. Both designs and the best single newsroom land on the same test accuracy,
  0.9412: the test part is 34 stories, so accuracy moves in steps of 0.029, and one newsroom's words already separate six
  topics. Over the eleven splits neither design gains (views p = 0.62, pooled p = 0.86). Recorded as a tie at a ceiling.
- **BIO-16, three leaf descriptors as three views (100 plant species).** The UCI set gives each leaf a 64-number shape
  signature, a 64-number margin histogram and a 64-number texture histogram in three separate files, with no leaf identifier
  and the species in different orders; Acer Campestre has 15 texture rows against 16 elsewhere, so it is left out, and the
  rest are paired by position inside each species (all 16 leaves of a species carry the same label, so the labels are right
  either way). 1,584 leaves, 99 species, 1,267 training and 317 test.
  - **Over the views** (one model per descriptor; the search kept mlp for shape and lr for margin and texture): CFA WRCDS of
    all three **0.9874 against 0.8423** for the best single view (texture), **beat** [+0.1104, +0.1893], ahead in 11 of 11
    splits (mean +0.1431). The largest view gain after ROB-10 and ROB-09.
  - **But pooling beats both.** One model given all 192 numbers reaches 0.9937 (logistic regression), and CFA over the five
    pooled models does not improve on it (0.9874, no gain shown; ahead in 1 of 11 splits). CFA over the views against that
    pooled benchmark is **worse** over the eleven splits (mean -0.0158, ahead in 0 of 11, t = -3.50, p = 0.006).
  - **What it says.** Fusing views is worth it when the views cannot be pooled (different sites, sensors, laboratories, or a
    system that only publishes a score). Here the three descriptors are 192 numbers of one leaf in one file, so the usual
    design has everything the views have and one model reads them together better. VIS-05 (handwritten digits, six feature
    sets) said the same, and this is the clearer case: a 15-point gap over the best view, and still 0.6 points short of
    pooling.
- **Engine.** New measure `pearson` (CASF's scoring power), with the weighted form used by the paired bootstrap; a constant
  prediction gives 0, which is the right no-skill level for a correlation. Two new engine checks (against `np.corrcoef` and
  the constant case); all checks pass. `cfa/gains.py` now lists MED-42's two runs against the RSV hub's own ensemble, beside
  MED-40's and MED-41's, so the comparison with the hub's median of all teams appears in `projects/GAINS.md`.
- **Reports refreshed** at the end of the session: 216 projects in `projects/README.md`, 214 runs in `projects/GAINS.md`
  (57 beat), 200 runs in `projects/DIVERSITY.md`. By design, now 42 runs where the systems see different information:
  **22 beat, 20 no gain shown, none worse**, median 8.3% of the error removed; against 172 runs of five or ten models on the
  same inputs: 35 beat, 111 no gain shown, 26 worse, median 0.2%. The record of "never worse with different information"
  still holds after nine more such runs.

## 2026-12-14 17:11 to 22:00: how much CFA gained, the papers' own set-ups, three versions of one model, 12 more problems

- **Asked.** Continue to the next problems. Document by how much CFA beat the best models, and where simply using a different
  model than the paper's beat the paper's model. Use the paper's network architecture where a paper used one (tuning later).
  Try CFA over three versions of the same model with very different hyperparameters, checked to make different mistakes.
- **How much CFA gained** (`projects/GAINS.md`, `cfa/gains.py`; numbers at 22:00, 205 runs):
  - five or ten models on the same inputs: 169 runs, 34 beat, 109 no gain shown, 26 worse; median error removed 0.3%
    (7.9% where CFA beat);
  - scoring systems that see different information (ready-made scores, one model per view): 36 runs, 19 beat, 17 no gain
    shown, 0 worse; median error removed 8.2% (8.7% where CFA beat);
  - over repeated splits (127 runs with 11 or 20 splits, corrected resampled t-test): 20 beat, 103 no gain shown, 4 worse;
  - against the papers' best numbers in the papers' own set-ups, CFA was ahead in FIN-10, ROB-04, ROB-06, SOC-01, VIS-01,
    BIO-13, CYB-15, ENV-09 (against the benchmark runs), FCS-01 (the M4 winner), MED-41 (the FluSight ensemble; its interval
    includes zero), ROB-11 (the challenge's best entries) and all six TXT-11 sets; behind in ROB-08, ENR-05, ENR-03,
    CYB-14, VIS-05, ENV-09 (against the paper's LSTM), ENV-10, MED-40, FCS-03, BIO-15 (MOGONET) and ROB-11 (DeepConvLSTM).
- **A different model in the paper's own set-up** (`projects/PAPER_SETUP.md`, `cfa/paper_setup.py`; 20 projects, the paper's
  k-fold, N x 2-fold or repeated hold-out, at most ten outer splits, corrected resampled t-test):
  - another of our ten models beat our version of the paper's model (p < 0.05) in AGR-01, AGR-10 red and white, BIO-04,
    MED-23, ENR-01, MFG-08 and CHM-02; elsewhere no difference was shown;
  - CFA beat our version of the paper's model in the same eight; CFA beat the best single model chosen inside only in CHM-02,
    and was worse in AGR-10 white.
- **Three versions of one model** (`projects/SAME_MODEL.md`, `cfa/same_model.py`, `cfa/same_model_report.py`). Eight
  neural-network versions (depth, width, activation, dropout, optimiser, periodic inputs, an overfitting one) on every saved
  table (smallest first; paused at 20:45 after 94 of 146 to free the GPU); seven or eight versions each of nearest
  neighbours, XGBoost and SVM queued on the same 94 tables. Result (neural network, 92 tables with a verdict): the
  "different" three do make less alike mistakes (error correlation 0.83 against 0.94 for three random starts; rank
  correlation 0.76 against 0.89), yet the three best versions gained most: CFA ahead in 50, behind in 29, beat in 18 and
  worse in 2, median error removed 1.6% (Wilcoxon p = 0.006); "different": 12 beat, 5 worse, 0.9% (p = 0.048); seeds: 14
  beat, 3 worse, 0.4% (p = 0.055). Over 11 splits almost every table shows no gain. This agrees with Yang et al. (2005):
  diversity helps only among models that each perform well.
- **New problems run** (different information unless noted):
  - FCS-01 M4 competition, 61 methods' point forecasts: every method's OWA reproduced the official table to four decimals.
    CFA (WSCP of Smyl and Pawlikowski, chosen on other series) 0.8140 over all 100,000 series against the winner's 0.8209;
    on the test series CFA 0.8109 against Smyl 0.8192, beat [+0.0054, +0.0111].
  - ENV-09 river flow from ten benchmark runs of five hydrological models (CAMELS, 448 basins): the models' NSE reproduced the
    paper's Table 3 (e.g. HBV upper 0.631 both). CFA beat the best single run on the test half (0.6514 against 0.6241,
    [+0.0175, +0.0381]); over the whole period, each half chosen on the other, mean NSE 0.659 against 0.628, ahead in 326 of
    448 basins; still below the paper's LSTM ensemble (0.718).
  - ENV-10 hurricane intensity from early guidance models (NHC, 2017-2024): CFA beat the best single model (12.07 kt against
    13.28 kt); in the forecasts' own units no difference was shown against NHC's official forecast (11.49 kt), its
    consensus IVCN or the paper's corrected consensus HCCA.
  - MED-41 FluSight influenza (8 teams; 2025-26 season tests): no gain shown; in the forecasts' own units the best single
    team (UMass-flusion) beat the hub's ensemble.
  - MED-40 COVID-19 Forecast Hub (the hub now forecasts hospital admissions; 2026 tests): CFA beat the best single team, but
    the hub's ensemble of all teams stayed better.
  - FCS-03 Survey of Professional Forecasters: unemployment beat the best single forecaster but not the consensus; inflation
    and growth no gain shown.
  - TXT-11 hybrid search (BEIR, seven retrieval systems): beat on NFCorpus, FiQA and TREC-COVID, no gain shown on SciFact,
    ArguAna and SCIDOCS; CFA ahead of the paper's fusion of BM25 and MiniLM on all six.
  - BIO-17 CASP14 accuracy estimates (68 groups, 57 targets): no gain shown (the best groups already reach a correlation of
    0.94 per target, and many are near copies).
  - CYB-15 ADBench: rerun with the paper's own baselines in the report; CFA beat the best single detector.
  - ROB-10 PAMAP2 (three inertial units and a heart-rate monitor, 9 people, windows and features after Reiss's thesis;
    people held out): pooled, CFA (ASC of SVM, XGBoost and MLP) 0.9447 against the MLP chosen on training 0.9216, beat,
    ahead in 11 of 11 splits (mean +0.030, p < 0.001). One model per sensor: CFA over the four 0.9061 against the wrist
    alone 0.7333 (ahead in 11 of 11, mean +0.169), but below the pooled design. The thesis's leave-one-person-out
    benchmark: kNN 0.8924, boosted C4.5 0.8796; here XGBoost reached 0.9486 and kNN 0.9271 on the test people (one split
    with two people held out, 119 of the thesis's 137 features).
  - ROB-11 Opportunity (the challenge's split: subjects 2 and 3's fourth and fifth runs are the test part; weighted F1
    with the Null class; 0.5-s windows, mean, sd, min and max of the challenge's 113 on-body channels; bootstrap over the
    test runs' 68 minutes). Locomotion: five models pooled, CFA 0.8732 against XGBoost 0.8739 (no gain shown); one model
    per sensor group (12 accelerometers, the jacket's 5 inertial units, the 2 shoe units), CFA 0.8805 against the jacket
    alone 0.8704 (beat). Gestures: pooled, CFA 0.8997 against the MLP 0.9023 (worse, -0.0026); per sensor group, CFA 0.9131
    against the jacket alone 0.9103 (beat) and against the pooled MLP (+0.0108, beat). The best challenge entries reached
    0.85 (locomotion, 3-NN) and 0.88 (gestures, CStar); DeepConvLSTM, a deep network on the raw windows, 0.895 and 0.915.
  - BIO-15 BRCA (breast-cancer PAM50 subtype from mRNA, methylation and miRNA; the authors' 70/30 split and ten more):
    pooled, CFA 0.8365 against SVM 0.8251 (no gain shown); one model per omics type, CFA tied with the mRNA model (0.8707
    both; over 11 splits mean 0.825 against 0.835). MOGONET reports 0.829 (mean of five random 70/30 splits).
  - Queued after ROB-11 (`/tmp/claude-1000/s/713610778009/scratchpad/queue.sh`, progress in `logs/queue.log` beside it): ROB-09 again (paused at 20:50 to free the GPU), the same-model versions of
    nearest neighbours, XGBoost and SVM, then `cfa.same_model_report`, `cfa.summary`, `cfa.gains` and `cfa.diversity`.
    ROB-09 restarted at 21:48.
  - Not run: TXT-12 (the MT Metrics Eval archive now refuses anonymous downloads, HTTP 403); TXT-14 (the leaderboard's
    per-question details are gated and need a Hugging Face login); BIO-16 (no sample ids to join the three leaf descriptors).
- **Engine.**
  - `cfa/units.py`: CFA for forecasts already in the target's units. A fitted line from the scaled fused score moves every
    forecast the wrong way when the level shifts between the training and test periods (an epidemic wave, a recession), so
    score combinations are weighted means of the forecasts themselves and rank combinations read the fused rank off the
    training target's distribution. Also groups kept in their own units (river flow per basin, M4 series).
  - New measures inside groups: Nash-Sutcliffe efficiency, Pearson correlation and M4's OWA (checked against numpy). New
    measure: class-weighted F1 (the Opportunity challenge's F_w; equal to scikit-learn's weighted F1).
  - `CFA_XGB_GPU=1` puts XGBoost on the GPU for small but wide tables. On a shared GPU it was slower than the CPU for BRCA
    (612 rows x 2,503 inputs).
  - p-values below 0.001 are written "p < 0.001" (10 reports patched); `cfa.refresh` keeps sections a project's script
    added; `cfa.summary` finds runs four folders deep; engine checks added for the ranked probability score, multiclass log
    loss and Brier score, the softmax fit and the measures inside groups (all pass).
- **Fixes.**
  - Compiled loops: numba's cached parallel functions can share internal names, so one runs another's loop body. In FCS-01,
    after the grouped functions had run, the quantile map behind the rank combinations returned wrong values (ARC 0.902
    instead of 0.8245 on the test series). Parallel functions are no longer cached. FCS-01 and ENV-09 were rerun: CFA's
    choices (score combinations) and every reported number stayed the same, and ENV-09's rank combinations had been right.
    The engine check now runs the quantile map after the grouped functions.
  - Three project folders made this session (BIO-17, FCS-01, ROB-10) were cut at 36 letters instead of the catalog's 40;
    renamed to the names `catalog/build.py folder` gives.
  - `cfa/diversity.py` skips runs on groups (they keep no item scores); `cfa/views.py` passes a project's blocks of test
    items (cluster) on to the two designs' own comparison.
  - TXT-11 ArguAna: 5 judged documents are missing from the corpus, so the perfect list for NDCG now counts every
  judged document. BIO-15 BRCA crashed on a measure name (`f1_macro` instead of `macro_f1`). CYB-15's table parser fixed.
  The paper set-up queue now runs in the order given.

## 2026-12-13 21:33 to 23:00: method check, were the ties about diversity, 33 new problems, digits pilot

- **Asked.** Confirm that the CFA method is correct. Where CFA tied with the best single model, were the models not
  diverse enough? Keep looking for data sets and problems (the focus for now). Small reports for the projects where CFA
  beat the best benchmarks (later).
- **Method check.**
  - Re-running every saved search from its saved scores reproduced the saved picks and test values exactly in **160
    of 160** runs. All choices use the training part's out-of-fold scores, and preprocessing is fitted inside each
    fold. The test part is scored once. The paired bootstrap and the corrected t-test are as in the README. The 39 engine
    checks pass.
  - The engine follows the thesis code (`~/MastersThesis-AgePrediction/bioage/fusion.py`):
    - min-max scales and RSC functions fitted on the training part;
    - CD as the root mean square difference of two RSC functions;
    - DS as a model's mean CD to the other models;
    - the six combination types and the Kneedle knee.
  - **Rank weights.** A weighted average of ranks follows its largest weight. So 1/P (and 1/DS) gives the *weaker* (and
    less diverse) model more say. For example, with weights 1/0.9 and 1/0.1, the order follows the weak model. The lab's
    papers differ:
    - InFusionLayer and the Infusion code use 1/w;
    - Alfatemi et al. 2025 (Eq. 11) and the CFA4SA code use w.

    With w, CFA's choice changed in 47 of 160 runs and the verdict in 2: MS-28 family (no gain to worse) and EDU-02
    (no gain to beat). So the weights do not explain the ties. The thesis follow-up also lists "w against 1/w" under
    "What does not help" (`~/MastersThesis-AgePrediction/FUTURE_WORK.md`, item 5). Left as is, for the user to decide.
  - **Knee selection (phase 2) against all five models.** The knee kept the same choice in 116 of 149 runs. Verdicts with
    the knee: 31 beat, 95 no gain, 23 worse. With all five: 33 beat, 98 no gain, 18 worse. The knee did not help.
- **Were the ties about diversity?** `cfa/diversity.py` (new) measures how alike the best and the next-best model were,
  on the training part of every run, and relates this to CFA's gain. The report is `projects/DIVERSITY.md`.

  | Median | beat (32) | no gain shown (103) | worse (25) |
  |---|---|---|---|
  | Cognitive diversity of the two best models | 0.039 | 0.087 | 0.039 |
  | Rank correlation of their scores (1 = same order) | 0.906 | 0.832 | 0.878 |
  | Correlation of their errors (1 = wrong on the same items) | 0.855 | 0.748 | 0.692 |
  | Gap between them (share of the best's skill) | 0.013 | 0.034 | 0.016 |
  | Test items | 2,490 | 297 | 1,959 |
  | CFA minus best single (share of the best's skill) | +0.019 | 0.000 | -0.030 |

  - **By cognitive diversity: no.** The ties had the *most* diverse pairs. CD had no relation to the gain (Spearman
    +0.00, p = 0.98, 148 runs).
    - CD compares the shapes of the score curves, not which items each model puts on top. Within a run, the
      highest-CD pair was also the pair that ordered the items least alike in only 17% of runs.
    - In 80% of the 149 phase-2 runs of the five models, XGBoost or the SVM was in the highest-CD pair; their score
      scales have the most unusual shapes.
    - The thesis follow-up found the same (FUTURE_WORK.md, item 5): "Neither cognitive diversity nor an order-aware
      version of it predicted which pairs gain."
  - **What went with the ties.**
    - Small test parts: the median tie had 297 test items. Of the 103 ties, CFA was ahead on the point estimate in 49,
      behind in 36 and level in 18.
    - A large gap between the best model and the next. In the third of runs with the largest gap, CFA beat the best
      single model in 6%; in the other two thirds, 26-28%.
    - Across the 96 small data sets' 11 splits, the gap correlates with CFA's mean difference (-0.31, p = 0.002); CD
      does not (+0.04, p = 0.72).
  - **Where CFA won,** the two best models were close in quality and fairly alike. The gain was small, about 2% of the
    skill above no skill, and it showed because the test parts were large.
  - **All five models see the same inputs,** so they tend to be wrong on the same items (median error correlation of
    the two best: 0.76).
    - Krogh and Vedelsby's split, for regression: the plain average beats the best member only when the members'
      disagreement exceeds their spread in quality.
    - On the training part, the plain average of the eligible models beat the best member in 6 of
      34 regression runs. Median disagreement was 0.18 and median spread 0.25, as shares of the mean member error.
  - **Literature.**
    - The lab's own condition has two parts (Yang, Chen, Shen, Kristal & Hsu 2005, J. Chem. Inf. Model. 45:1134-1146).
      Fusion helps "only when (a) each of the individual scoring functions has a relatively good performance ... and
      (b) the scoring characteristics of each of the scoring functions are quite different". Ng & Kantor (2000) predict
      fusion's effect from the same two things. Here, (a) (the gap) went with the gain; (b), measured as CD, did not.
    - Jain, Duin & Mao (2000, Section 6.4), on the digit data: combining different classifiers on one feature set "only
      slightly improves" the best result, while combining one classifier over different feature sets "frequently
      outperforms" it.
    - Gontijo-Lopes et al. (2022): models trained in more different ways make less correlated errors and ensemble better.
    - Kuncheva & Whitaker (2003): diversity measures relate only loosely to ensemble accuracy.
- **33 new problems where each scoring system sees different information**
  (`catalog/projects/40_different_information.toml`; the catalog now has 268).
  - **Ready-made scoring systems (21):**
    - CYB-14 face and fingerprint matchers (NIST BSSR1);
    - CYB-15 anomaly detectors without labels (ADBench);
    - TXT-10 classic retrieval functions (LETOR 4.0);
    - TXT-11 lexical and dense search (BEIR);
    - TXT-12 translation metrics (WMT23);
    - TXT-14 open language models' answers to exam questions (MMLU-Pro, Open LLM Leaderboard);
    - BIO-13 and BIO-14 protein and clinical-variant predictors (ProteinGym);
    - BIO-17 protein-model quality estimators (CASP14);
    - BIO-18 gene-network inference methods (DREAM5);
    - MED-40 and MED-41 epidemic forecasting teams (COVID-19 Forecast Hub, FluSight);
    - FCS-01 M4 forecasting methods;
    - FCS-02 Good Judgment forecasters;
    - FCS-03 professional forecasters (US Survey of Professional Forecasters);
    - SPT-04 bookmakers' odds;
    - ENV-08 weather models (WeatherBench 2);
    - ENV-09 hydrological models (CAMELS);
    - ENV-10 hurricane guidance models (NHC);
    - ENV-11 European air-quality models (CAMS);
    - MLB-01 stored predictions of 27 tabular model families on 51 data sets (TabArena); its ensemble across models is
      the benchmark.
  - **One model per view (12):**
    - VIS-05 digit feature sets;
    - VIS-06 differently trained image networks (Oxford Pets);
    - VIS-07 voice and face (RAVDESS);
    - VIS-08 image descriptors (Animals with Attributes);
    - BIO-15 omics types (MOGONET data);
    - BIO-16 leaf descriptors;
    - ROB-09, ROB-10 and ROB-11 body-worn, object and room sensors;
    - MED-39 chest and wrist devices (WESAD);
    - TXT-13 languages (Reuters);
    - SWE-03 metric families (the bug prediction benchmark).
  - New: the domains "Others: Forecasting" (FCS) and "Others: Machine-learning benchmarks" (MLB), and subdomains for
    anomaly detection, retrieval, translation evaluation, question answering, epidemic forecasting, weather, hydrology,
    and emotion from face and voice.
  - 36 papers were added, each checked on Crossref or arXiv. 239 of the catalog's 251 data links answer a script with
    200. Of the 12 others, one is new: FCS-02's Dataverse page answers 202, but its file list is open.
  - Needs a browser or a free account: LETOR (OneDrive links), the WMT23 scores (HTTP 403 to scripts), DREAM5 (Synapse),
    the leaderboard details (Hugging Face) and CAMS (Atmosphere Data Store). CAMELS and Good Judgment, first marked
    "check", are open: HydroShare's file list and Dataverse's file list (25 files, CC0) answer a script.
- **Engine and reports.**
  - `run_project(..., scorer=...)`: for these projects, the scoring systems come from a function of the training rows,
    the test rows and the seed, instead of the five models on X. Every later step is unchanged, and the engine checks
    pass.
  - `projects/DIVERSITY.md` and `projects/diversity.csv` are new, and the README describes both and the new design.
- **Pilot: VIS-05, the six digit feature sets.** 2,000 digits; main split and 10 more
  (`projects/Others/VIS-05_handwritten_digits_from_six_feature_sets/`). Two designs ran on the same splits.
  - **Pooled: the five models on all 649 inputs.** On the main split, CFA beat the best single model (0.9975 against
    0.9850, logistic regression). Across the 11 splits, CFA was ahead in 8 (mean +0.0050), but no gain was shown
    (corrected t-test, p = 0.16).
  - **One scoring system per feature set:** on each set, the best of the five models by training-part accuracy. CFA did
    not beat the best single feature set: 0.9875 against 0.9900 (pixel averages), no gain shown. Across the 11 splits,
    CFA was ahead in 6 (mean +0.0020, p = 0.55). Against the pooled design's best single model: mean +0.0011, ahead in 5
    of 11, p = 0.70.
  - **Why.** The feature sets differ in quality. Training-part accuracy of the kept models: pixel averages 0.978,
    profile correlations 0.974, Karhunen-Loeve 0.971, Zernike 0.835, Fourier 0.832, morphological 0.757. The five
    pooled models: 0.976 to 0.984. The two best views did make less alike errors than the two best pooled models (error
    correlation 0.69 against 0.76). But half the views fail the lab's condition (a), and CFA's choice used all six
    (WRCP). Different information did not help by itself.
  - **The paper's set-up** (500 training and 1,000 test digits; one draw, so no interval):
    - CFA over the views: 2.6% error, against 4.3% for the best view;
    - CFA over the pooled models: 1.6% error, against 3.3% for the best pooled model;
    - the paper's best: 1.5%.

    With few training digits, both designs gained about 1.7 points over their own best single system.
  - **Fixes on the way.** The first run stopped at the report: the scorer returned one run time, not one per system. The
    engine now checks this. The note on the kept models was built before the run and showed the paper set-up's picks.
    It was corrected from the cached scores, and `run.py` now records the main split's picks.
- **Small reports (later, as asked).**
  - **CFA beat the paper's best published number, on the paper's own split:**
    - FIN-10, CoIL 2000: 122 caravan owners among the 800 top-scored test customers, against the winner's 121 (and our
      best single model's 102);
    - ROB-04, SARCOS: standardised MSE 0.0090, against the Gaussian process's 0.011 (Rasmussen & Williams 2006, Table
      2.1);
    - ROB-06, smartphone activity: accuracy 0.9654, against 0.96 (Anguita et al. 2013);
    - SOC-01, Adult: accuracy 0.8699, against 0.859 (the data set's notes);
    - VIS-01, letters: accuracy 0.9782, against "a little over 0.80" (1991).

    In all but CoIL, our best single model was already level with or above the paper.
  - **CFA beat our best single model and the win held:**
    - across the 11 splits: AGR-10 white wine, FIN-14 Ames, CHM-04 fish toxicity, EDU-02 dropout, SOC-02 US crime,
      SWE-01 KC1;
    - on one large or time-ordered split: FIN-01, FIN-07, FIN-10, FIN-15, MFG-06, MFG-07, MFG-09, MFG-13, CHM-05, ENV-01,
      PHY-02, PHY-05, PHY-06 photometry, SOC-01, SWE-01 JM1, VIS-01, ROB-04, ROB-06, TRN-02.
  - **Left out:** main-split wins that did not hold across the splits (BIO-04, MED-28, MS-03 severity, MS-28 genus and
    species, FIN-12, MFG-08, SWE-01 PC5, VIS-05 pooled).
- **Not done.** Old projects were not rerun. Nothing was committed. The `a` tool's suggested `git pull --ff-only` failed,
  because its local branch has diverged from origin; left alone.

## 2026-12-13 05:50 to 08:39: phase 2 through the tier-1 projects, multi-step projects, engine fixes

- **What ran.** Every tier-1 open project in catalog order, then nine multi-step projects. All phase 2: five very
  different models (linear, nearest neighbours, SVM, XGBoost, neural network), selection by the knee of cognitive
  diversity only. One project at a time on each of two queues, so never more than two heavy jobs. **133 runs from 98
  projects** (some projects hold several data sets or steps). On the main split: CFA's choice **beat** the best single
  model in 25, **no gain shown** in 89, **worse** in 17, and **CFA not possible** in 2. The tables by domain are below;
  every folder has its RESULTS.md.
- **One split or eleven** (the record asked for, to justify the extra splits; also in `projects/README.md`). Small data
  sets (at most 5,000 rows, or at most 500 items in the rarest class) ran on the main split and on 10 more splits, and
  both records are kept. Over all 94 small data sets run so far (1,034 splits), the main split's verdict differs from
  the verdict across the 11 splits in **19**. In **9** of them, one split says "beat" while another says "worse". In 75
  of the 94, CFA is ahead on some splits and behind on others. Across the splits (corrected resampled t-test, Nadeau &
  Bengio 2003), CFA beat the best single model in 6 and was worse in 4; the main split alone says 12 and 11. Tonight's
  clear cases across splits: beat in AGR-10 white wine (p = 0.036), CHM-04 (p < 0.001), SOC-02 (p = 0.010) and NASA KC1
  (p = 0.006); worse in MFG-05 (p = 0.021). The clearest warning is MS-28 (frogs). On the main split, the CFA chain beat
  the single-model chain at the species step, but it was ahead in only 3 of the 11 splits.
- **Multi-step projects (new).** `cfa/chain.py` runs a chain of ordinary phase-2 projects on one split. From the second
  step on, a step also gets the earlier steps' fused scores: out of fold on the training part, and from the refitted
  models on the test part, so no test answer leaks in (stacked generalisation, Wolpert 1992). The whole chain runs
  twice, once passing on CFA's choice and once the best single model, and the two chains are compared end to end at
  every step. Small data repeats the whole chain over the 11 splits. Projects that end in another kind of model add it
  after the chain: a Cox model with Harrell's C (MS-01), a T-learner with an inverse-probability-weighted policy value
  (MS-29), a hurdle model with Duan's smearing (MS-15).

  | Project | Steps | Each step, main split: CFA's choice against the best single model | End to end: the chain passing CFA's choice on against the one passing the best single model on |
  |---|---|---|---|
  | MS-01 critical illness (SUPPORT2, 9,105 patients) | death in hospital (AUC), then a Cox model of survival with that score | AUC 0.8674 against 0.8661, no gain shown (average precision: beat); Harrell's C 0.7186 against 0.7208, no gain shown. The step-1 score adds 0.06 to 0.09 to C over age, sex and disease group alone (0.6490) | one split |
  | MS-02 heart disease, trained in Cleveland (303 patients) | the same models tested in Budapest, Switzerland and Long Beach | AUC 0.8825 against 0.8776, 0.7826 against 0.7413, 0.7309 against 0.7405: no gain shown at each | fixed test sets |
  | MS-03 paediatric appendicitis (780 children) | diagnosis, management, severity (AUC) | no gain shown; no gain shown; beat (0.9713 against 0.9593), but no gain shown across the 11 splits | no gain shown at every step |
  | MS-07 indoor position (UJIIndoorLoc, official split) | building, floor, then longitude and latitude | building level (0.9991); floor worse (0.8848 against 0.9073); longitude and latitude worse (MAE 8.81 against 7.92 m, 8.14 against 7.20 m) | **worse**: mean position error 13.27 against 11.67 m. Plain 1-nearest neighbour (the paper's baseline) gives 10.08 m, better than both chains |
  | MS-15 customer value (Online Retail II, 5,224 customers) | buys in the next quarter (AUC), then spend if buying (RMSE of log spend), then expected spend | AUC 0.8041 against 0.8088, no gain shown; 0.913 against 0.928, no gain shown | expected spend: RMSE £1,570 against £1,836, **CFA closer** [+4, +812]; top-decile capture 49.0% against 48.8%, no gain shown |
  | MS-23 late delivery (DataCo, 180,519 order lines) | late or not (F1), then real shipping days (MAE) | 0.7232 against 0.7220, no gain shown; 0.978 against 0.979 days, no gain shown | no gain shown |
  | MS-27 machine failure (AI4I, 10,000 records) | failure or not (F1), then the mode of single-mode failures (accuracy) | 0.7612 against 0.7445, no gain shown (ahead in 6 of 11); 0.9672 both | no gain shown; failures caught with the right mode: 74% against 75% |
  | MS-28 frog calls (7,195 syllables from 60 recordings) | family, genus, species (accuracy) | no gain shown; beat (0.9328 against 0.9198); beat (0.9163 against 0.8937) | beat at genus and species on the main split, but ahead in only 6 and 3 of 11 splits: no gain shown across splits |
  | MS-29 HIV treatment (ACTG 175, 2,139 patients) | CD4 count model in each arm (RMSE), then a treatment rule | RMSE 91.2 against 93.3 (ZDV alone) and 120.8 against 120.4 (other regimens): no gain shown | rule value 376.5 against 381.3 cells/mm³ (everyone on the other regimens: 380.7): no gain shown; lower in 8 of 11 splits |

  - **Reading.** Passing CFA's choice down a chain helped end to end once (MS-15's expected spend, where a few big
    spenders dominate the RMSE). It hurt once (MS-07, where nearest neighbours alone is best). It made no clear
    difference in the rest. MS-28 shows a main-split gain that the 11 splits do not confirm.
- **Findings.**
  - MED-09 (appendicitis): the ultrasound image number is an id, yet it tells the diagnoses apart (AUC 0.64 on its own;
    children with no number have appendicitis 86% of the time, against 59%). It is now left out. Rerun: no gain shown
    (0.9785 against 0.9792), CFA ahead in 6 of 11 splits.
  - MED-16 (Parkinson's severity) and ENV-04 (forest fires): **CFA not possible**. No model beats the no-skill level (the
    training median, as the measure is MAE). ENV-04: our SVR matches the paper (MAD 12.74 against 12.71 ha), but the
    training median alone gives 12.85, so the published model adds almost nothing over predicting the median.
  - CYB-09: shortened column names clashed and broke the run; long names are now kept when short ones clash.
  - MFG-09 (naval propulsion): the decay coefficient moves only in the fourth decimal, so the target is now in
    thousandths. Rerun: CFA beat (MAE 0.462 against 0.498 thousandths).
  - MED-23 (arrhythmia): our Gaussian naive Bayes collapses (0.13; 53 to 138 of the 278 inputs are constant within each
    class). Naive Bayes on binned inputs gets 0.61, against the paper's 0.50. Both are in the report.
  - ENR-02 (building loads): CFA is worse on all 11 splits (heating) and on 10 of 11 (cooling), yet the corrected
    t-test says "no gain shown". It allows for the splits sharing most of their items, so it needs large, steady
    differences.
  - Two p-values of exactly 1.000 (AGR-04; MS-03 step 1) are correct. The 11 differences cancel exactly, because
    accuracy and AUC move in fixed steps on a test part of fixed size (checked: MS-03's are +14, -5, -35, ... steps of
    1/5,859).
- **Papers reproduced** (the full list is under "Papers" below).
  - Close: ROB-04 least squares, standardised MSE 0.0751 against 0.075. SOC-03: COMPAS's own accuracy 0.6537 against
    0.654 (our logistic regression 0.675 against 0.666). SOC-05: random forest on rolling windows, accuracy 0.670 and
    AUC 0.732 against 0.67 and 0.73. ENR-05: LDA 0.9932 against 0.9933. ENR-03: random forest RMSE 69.06 against
    68.48, linear model 93.22 against 93.18. CHM-02: XGBoost RMSE 9.62 against 9.5. PHY-03: G-mean of the SVM 0.924
    against 0.919, of the MLP 0.930 against 0.931. ENV-04: SVR 12.74 against 12.71 ha. MS-01: the SUPPORT model's
    estimate, 180-day AUC 0.788 against 0.79.
  - Not matched (the report says why where known): naive Bayes in SOC-01 (0.772 against 0.839) and MED-23, Gaussian
    here and on discretised inputs in the papers; MED-26 SVM 0.711 against 0.794 (logistic regression matches: 0.720
    against 0.713); ROB-06 SVM 0.952 against 0.96; ROB-08 1-nearest neighbour 0.886 against 0.899 (a number cited by
    later papers).
- **Engine changes.**
  - `cfa/chain.py` (above), and a hook for extra report sections (`R["sections"]`) that survive `cfa.refresh`.
  - CFA not possible: with fewer than two models above the no-skill level, the report says so and draws no figures, and
    such extra splits are skipped and named. The refresh, the page of a multi-data-set project and the summary now
    handle such runs (the first two failed before; the summary left them out).
  - Bootstrap intervals now leave out resamples where the measure is undefined (a class missing from a tiny test part),
    and the report says how many (NASA PC2: 46 of 1,000). Before, such an interval was "nan" and read as "no gain
    shown". SWE-01 and MED-15 were rerun.
  - `projects/README.md` had every link written from the repository root, so all 250 were broken. Fixed: all 569
    relative links in the project's markdown files now resolve. The summary also counts where the main split alone
    disagrees with the 11 splits.
  - Reproductions: `official()` for a data set's own split; SVM decision values cut at 0 and probabilities at 0.5. New
    measures: the APS truck cost (IDA 2016 challenge) and the shares within 0.5 and 1 point (Cortez et al. 2009).
  - Smaller: the refresh keeps the list of skipped extra splits; chains add the passed-on columns in one step (pandas
    warned on wide data).
  - Checks: `tests/check_engine.py` has new checks for chains and for the interval fix; all 39 pass. A full
    `cfa.refresh` rewrote all 160 reports from their saved results with no difference.
- **Left for you to decide, or blocked.**
  - FIN-18 (our lab's paper: Wu, Ye, Xu & Hsu, arXiv 2602.00037). Its 0.19% MAPE picks, for each test day, the
    combination closest to that day's actual price, so the choice uses the answer. It also scales by the test set's
    SD and has no naive baseline. Question: reproduce it as published, with the choice made on the training part only,
    or both?
  - MS-04 (complications after myocardial infarction): which of the 12 complications to chain (some have about 20
    cases), and which inputs count as known at each time point.
  - EDU-04 needs a Kaggle login. SPT-03: the site blocks scripts and the code repository is gone. SWE-02: the data
    could not be found. CYB-13 is a one-class problem and needs its own design.

### Agriculture

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| AGR-02 Rice variety (Cammeo vs Osmancik) | 3,810 | accuracy | 5 of 10 | logistic regression 0.9173 | WRCDS of lr+svm 0.9199 | no gain shown [-0.0079, +0.0132] | 5 of 11 (p = 0.911) |
| AGR-03 Raisin variety (Kecimen vs Besni) | 900 | accuracy | 2 of 10 | SVM (RBF kernel) 0.8944 | WRCDS of knn+svm+xgb 0.8889 | no gain shown [-0.0278, +0.0168] | 6 of 11 (p = 0.346) |
| AGR-04 Pumpkin-seed variety | 2,500 | accuracy | 8 of 10 | SVM (RBF kernel) 0.8880 | WRCDS of svm+mlp 0.8780 | no gain shown [-0.0240, +0.0020] | 3 of 11 (p = 1.000) |
| AGR-05 Wheat-kernel variety (Seeds) | 210 | accuracy | 4 of 10 | logistic regression 0.9524 | WRCDS of svm+mlp 0.9524 | no gain shown [+0.0000, +0.0000] | 1 of 11 (p = 0.617) |
| AGR-10 Wine quality from lab tests (red) | 1,599 | MAE | 3 of 10 | SVR (RBF kernel) 0.5261 | WSCDS of ridge+svr+xgb 0.5250 | no gain shown [-0.0113, +0.0136] | 7 of 11 (p = 0.453) |
| AGR-10 Wine quality from lab tests (white) | 4,898 | MAE | 7 of 10 | SVR (RBF kernel) 0.5406 | WSCP of ridge+knn+svr+xgb+mlp 0.5352 | no gain shown [-0.0027, +0.0137] | 10 of 11 (p = 0.036, beat) |

### Biology

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| BIO-03 Yeast protein localization | 1,484 | accuracy | 8 of 10 | nearest neighbours 0.6094 | WRCP of lr+knn+xgb 0.6229 | no gain shown [-0.0135, +0.0438] | 7 of 11 (p = 0.555) |
| BIO-04 Kingdom from codon usage | 12,962 | accuracy | 5 of 10 | neural network (MLP) 0.9680 | WSCDS of knn+xgb+mlp 0.9757 | **beat** [+0.0035, +0.0120] | 11 of 11 (p = 0.059) |
| BIO-06 Leukaemia type (ALL vs AML) | 72 | accuracy | 1 of 10 | logistic regression 0.8824 | ASC of lr+knn 0.7941 | no gain shown [-0.2059, +0.0294] | fixed split |
| BIO-08 Frog species from call recordings | 7,195 | accuracy | 5 of 10 | neural network (MLP) 0.9321 | WRCDS of lr+knn+svm+mlp 0.8903 | worse [-0.0535, -0.0302] | 7 of 11 (p = 0.780) |
| MED-02 Breast-cancer diagnosis (Wisconsin, WDBC) | 569 | accuracy | 5 of 10 | SVM (RBF kernel) 0.9474 | ARC of lr+svm 0.9474 | no gain shown [+0.0000, +0.0000] | 7 of 11 (p = 0.317) |
| MED-05 Diabetes from a health survey (BRFSS) | 253,680 | AUC | 1 of 10 | neural network (MLP) 0.8277 | ARC of knn+svm 0.8174 | worse [-0.0120, -0.0084] | one split |
| MED-07 Sepsis survival from three features | 110,204 | average precision | 5 of 10 | neural network (MLP) 0.9684 | WSCDS of lr+xgb+mlp 0.9686 | no gain shown [-0.0001, +0.0005] | one split |
| MED-08 Thyroid-cancer recurrence | 383 | accuracy | 9 of 10 | SVM (RBF kernel) 0.9740 | ARC of lr+svm+xgb 0.9740 | no gain shown [+0.0000, +0.0000] | 4 of 11 (p = 0.267) |
| MED-09 Paediatric appendicitis diagnosis | 780 | AUC | 7 of 10 | XGBoost 0.9792 | WSCDS of xgb+mlp 0.9785 | no gain shown [-0.0053, +0.0038] | 6 of 11 (p = 0.888) |
| MED-10 Glioma grade (LGG vs GBM) | 839 | accuracy | 2 of 10 | logistic regression 0.8512 | ASC of knn+svm+xgb 0.8155 | worse [-0.0714, -0.0060] | 3 of 11 (p = 0.430) |
| MED-11 Hepatitis C stage from blood tests | 615 | macro F1 | 5 of 10 | logistic regression 0.5363 | WRCDS of lr+mlp 0.5469 | no gain shown [+0.0000, +0.0436] | 5 of 11 (p = 0.721) |
| MED-12 Cervical-cancer biopsy result | 858 | AUC | 4 of 6 | SVM (RBF kernel) 0.5302 | ARC of knn+svm 0.6293 | no gain shown [-0.0221, +0.2251] | 7 of 11 (p = 0.928) |
| MED-13 Fetal state from cardiotocograms | 2,126 | macro F1 | 3 of 10 | XGBoost 0.9209 | WRCDS of svm+xgb 0.9209 | no gain shown [+0.0000, +0.0000] | 2 of 11 (p = 0.291) |
| MED-14 Maternal health risk | 1,014 | accuracy | 2 of 10 | SVM (RBF kernel) 0.6552 | ASC of lr+svm 0.6552 | no gain shown [+0.0000, +0.0000] | 3 of 11 (p = 0.814) |
| MED-15 Parkinson's disease from the voice | 195 | accuracy | 4 of 10 | XGBoost 0.8378 | WSCDS of knn+svm+xgb 0.7838 | no gain shown [-0.1351, +0.0000] | 5 of 11 (p = 0.842) |
| MED-16 Parkinson's severity by telemonitoring | 5,875 | MAE | 0 of 0 | SVR (RBF kernel) 6.6486 | - | CFA not possible | one split |
| MED-17 One-year survival after lung surgery | 470 | G-mean | 2 of 10 | logistic regression 0.5574 | ARC of xgb+mlp 0.6036 | no gain shown [-0.2192, +0.3164] | 6 of 11 (p = 0.670) |
| MED-18 Diabetic retinopathy screening (Debrecen) | 1,151 | accuracy | 3 of 10 | neural network (MLP) 0.7229 | WRCP of lr+xgb+mlp 0.7359 | no gain shown [-0.0173, +0.0433] | 5 of 11 (p = 0.921) |
| MED-19 Mammographic mass malignancy | 961 | AUC | 2 of 10 | logistic regression 0.8688 | WSCP of lr+svm 0.8680 | no gain shown [-0.0067, +0.0040] | 2 of 11 (p = 0.098) |
| MED-20 Breast cancer from routine blood tests (Coimbra) | 116 | AUC | 2 of 10 | SVM (RBF kernel) 0.9371 | WRCDS of svm+xgb 0.9231 | no gain shown [-0.1008, +0.0469] | 4 of 11 (p = 0.906) |
| MED-21 Alzheimer's disease from handwriting (DARWIN) | 174 | accuracy | 9 of 10 | XGBoost 0.9143 | ASC of knn+xgb 0.8857 | no gain shown [-0.0857, +0.0000] | 4 of 11 (p = 0.937) |
| MED-22 Erythemato-squamous skin disease | 366 | accuracy | 5 of 10 | SVM (RBF kernel) 0.9595 | ASC of lr+svm 0.9595 | no gain shown [+0.0000, +0.0000] | 1 of 11 (p = 0.619) |
| MED-23 Cardiac arrhythmia | 452 | accuracy | 5 of 10 | XGBoost 0.7363 | WRCDS of lr+xgb 0.7363 | no gain shown [-0.0440, +0.0440] | 1 of 11 (p = 0.075) |
| MED-24 Liver-cancer (HCC) survival | 165 | accuracy | 1 of 10 | XGBoost 0.7879 | ASC of svm+xgb 0.7273 | no gain shown [-0.1818, +0.0606] | 1 of 11 (p = 0.258) |
| MED-25 Children's bone-marrow transplant survival | 187 | AUC | 4 of 6 | SVM (RBF kernel) 0.5910 | WRCDS of knn+svm 0.6303 | no gain shown [-0.0406, +0.1212] | 6 of 11 (p = 0.600) |
| MED-26 Indian liver patients (ILPD) | 583 | accuracy | 1 of 3 | neural network (MLP) 0.7094 | ASC of lr+knn 0.7094 | no gain shown [-0.0684, +0.0684] | 6 of 11 (p = 0.722) |
| MED-27 Obesity level (habits and condition only) | 2,111 | accuracy | 3 of 10 | XGBoost 0.8416 | WSCP of knn+xgb 0.8558 | no gain shown [-0.0095, +0.0378] | 1 of 11 (p = 0.222) |
| MED-27 Obesity level (all inputs) | 2,111 | accuracy | 1 of 10 | XGBoost 0.9929 | WSCP of lr+xgb 0.9905 | no gain shown [-0.0095, +0.0047] | 4 of 11 (p = 0.892) |
| MED-28 Body temperature from infrared thermography | 1,020 | RMSE | 5 of 10 | XGBoost 0.2874 | WSCP of ridge+knn+xgb+mlp 0.2657 | **beat** [+0.0021, +0.0440] | 6 of 11 (p = 0.357) |
| MS-01 Critical-illness survival, step 1: hospital death (SUPPORT) | 9,105 | AUC | 4 of 10 | logistic regression 0.8661 | WSCP of lr+xgb 0.8674 | no gain shown [-0.0033, +0.0056] | one split |
| MS-02 Heart disease: trained in Cleveland, tested in Budapest | 597 | AUC | 3 of 10 | logistic regression 0.8776 | WSCP of knn+svm+xgb+mlp 0.8825 | no gain shown [-0.0099, +0.0201] | fixed split |
| MS-02 Heart disease: trained in Cleveland, tested in Long Beach VA | 503 | AUC | 3 of 10 | logistic regression 0.7405 | WSCP of knn+svm+xgb+mlp 0.7309 | no gain shown [-0.0482, +0.0301] | fixed split |
| MS-02 Heart disease: trained in Cleveland, tested in Zurich and Basel | 426 | AUC | 3 of 10 | logistic regression 0.7413 | WSCP of knn+svm+xgb+mlp 0.7826 | no gain shown [-0.0342, +0.1394] | fixed split |
| MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 1 of 3: appendicitis or not | 780 | AUC | 2 of 10 | XGBoost 0.9780 | WSCP of svm+xgb 0.9804 | no gain shown [-0.0010, +0.0073] | 7 of 11 (p = 1.000) |
| MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 2 of 3: surgical or conservative management | 780 | AUC | 8 of 10 | logistic regression 0.9712 | ASC of lr+xgb+mlp 0.9693 | no gain shown [-0.0122, +0.0075] | 8 of 11 (p = 0.209) |
| MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 3 of 3: complicated or uncomplicated | 780 | AUC | 5 of 10 | XGBoost 0.9593 | ARC of svm+xgb+mlp 0.9713 | **beat** [+0.0004, +0.0279] | 8 of 11 (p = 0.376) |
| MS-28 Frogs: family, then genus, then species, step 1 of 3: family | 7,195 | accuracy | 5 of 10 | SVM (RBF kernel) 0.9458 | WSCDS of lr+knn+svm+xgb 0.9417 | no gain shown [-0.0082, +0.0000] | 2 of 11 (p = 0.272) |
| MS-28 Frogs: family, then genus, then species, step 2 of 3: genus | 7,195 | accuracy | 5 of 10 | nearest neighbours 0.9198 | WRCDS of knn+mlp 0.9328 | **beat** [+0.0075, +0.0192] | 11 of 11 (p = 0.084) |
| MS-28 Frogs: family, then genus, then species, step 3 of 3: species | 7,195 | accuracy | 5 of 10 | nearest neighbours 0.8937 | WRCDS of knn+mlp 0.9163 | **beat** [+0.0137, +0.0322] | 8 of 11 (p = 0.800) |
| MS-29 HIV treatment effect, outcome model for zidovudine alone | 532 | RMSE | 5 of 10 | ridge regression 93.3037 | WSCP of ridge+svr 91.2490 | no gain shown [-1.3818, +5.7320] | 8 of 11 (p = 0.439) |
| MS-29 HIV treatment effect, outcome model for the other three regimens | 1,607 | RMSE | 5 of 10 | ridge regression 120.4435 | WRCP of ridge+mlp 120.7508 | no gain shown [-1.2835, +0.7916] | 4 of 11 (p = 0.791) |

### Cybersecurity

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| CYB-01 Network intrusion (NSL-KDD) | 148,517 | accuracy | 7 of 10 | XGBoost 0.8037 | WSCDS of xgb+mlp 0.8015 | worse [-0.0040, -0.0004] | fixed split |
| CYB-06 IoT network anomalies (RT-IoT2022) | 123,117 | macro F1 | 7 of 10 | XGBoost 0.9666 | WSCDS of xgb+mlp 0.9720 | no gain shown [-0.0029, +0.0239] | one split |
| CYB-08 Phishing URLs (PhiUSIIL) | 235,795 | accuracy | 9 of 10 | XGBoost 1.0000 | ASC of lr+xgb 1.0000 | no gain shown [+0.0000, +0.0001] | one split |
| CYB-09 Android malware from permissions (NATICUSdroid) | 29,332 | accuracy | 5 of 10 | XGBoost 0.9163 | ARC of xgb+mlp 0.8973 | worse [-0.0229, -0.0148] | one split |
| CYB-11 Spam e-mail (Spambase) | 4,601 | accuracy | 5 of 10 | XGBoost 0.9587 | WSCDS of knn+xgb 0.9587 | no gain shown [-0.0076, +0.0076] | 6 of 11 (p = 0.874) |
| CYB-12 SMS spam | 5,574 | MCC | 8 of 10 | neural network (MLP) 0.9609 | WSCDS of lr+svm+xgb+mlp 0.9570 | no gain shown [-0.0207, +0.0124] | one split |

### Manufacturing & Supply Chain

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| MFG-04 Semiconductor pass/fail (SECOM) | 1,567 | balanced accuracy | 5 of 10 | SVM (RBF kernel) 0.6389 | WSCP of lr+knn+svm+mlp 0.6389 | no gain shown [-0.0939, +0.0942] | 5 of 11 (p = 0.963) |
| MFG-05 Steel-plate fault type | 1,941 | accuracy | 3 of 10 | XGBoost 0.8072 | WRCP of knn+svm+mlp 0.7789 | no gain shown [-0.0643, +0.0103] | 0 of 11 (p = 0.021, worse) |
| MFG-06 Gas-turbine NOx emissions | 36,733 | MAE | 5 of 10 | neural network (MLP) 11.6730 | WSCDS of xgb+mlp 10.7166 | **beat** [+0.8940, +1.0135] | fixed split |
| MFG-07 Steel-plant energy consumption | 35,040 | RMSE | 4 of 10 | neural network (MLP) 0.9435 | WSCP of xgb+mlp 0.8395 | **beat** [+0.0706, +0.1360] | one split |
| MFG-08 Garment team productivity | 1,197 | MAE | 5 of 10 | XGBoost 0.0825 | WSCP of svr+xgb 0.0776 | **beat** [+0.0006, +0.0093] | 9 of 11 (p = 0.892) |
| MFG-09 Naval propulsion decay (compressor) | 11,934 | MAE | 4 of 10 | neural network (MLP) 0.4982 | WRCDS of xgb+mlp 0.4624 | **beat** [+0.0181, +0.0528] | one split |
| MFG-13 Late-delivery risk (DataCo supply chain) | 180,519 | accuracy | 6 of 10 | XGBoost 0.7179 | WSCP of lr+xgb 0.7204 | **beat** [+0.0016, +0.0033] | one split |
| MS-23 Supply chain: late-delivery risk, then shipping days (DataCo), step 1 of 2: late or not | 180,519 | F1 | 6 of 10 | XGBoost 0.7220 | ASC of lr+svm+xgb 0.7232 | no gain shown [-0.0015, +0.0038] | one split |
| MS-23 Supply chain: late-delivery risk, then shipping days (DataCo), step 2 of 2: real shipping days | 180,519 | MAE | 3 of 10 | ridge regression 0.9789 | WSCDS of ridge+xgb 0.9783 | no gain shown [-0.0000, +0.0012] | one split |
| MS-27 Machine failure, then failure mode (AI4I 2020), step 1 of 2: failure or not | 10,000 | F1 | 5 of 10 | XGBoost 0.7445 | WSCP of xgb+mlp 0.7612 | no gain shown [-0.0184, +0.0527] | 6 of 11 (p = 0.935) |
| MS-27 Machine failure, then failure mode (AI4I 2020), step 2 of 2: failure mode (failures with one known mode) | 306 | accuracy | 3 of 10 | neural network (MLP) 0.9672 | ASC of knn+xgb+mlp 0.9672 | no gain shown [-0.0492, +0.0492] | 2 of 11 (p = 0.894) |

### Others

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| CHM-02 Superconductor critical temperature | 21,263 | RMSE | 5 of 10 | XGBoost 9.7517 | WSCP of xgb+mlp 9.9272 | worse [-0.3095, -0.0376] | one split |
| CHM-03 Ready biodegradability (QSAR) | 1,055 | balanced accuracy | 3 of 10 | SVM (RBF kernel) 0.8266 | WSCDS of lr+svm+xgb+mlp 0.8477 | no gain shown [-0.0146, +0.0583] | 5 of 11 (p = 0.900) |
| CHM-04 Fish acute toxicity (LC50) | 908 | R2 | 7 of 10 | nearest neighbours 0.5280 | WSCDS of ridge+knn+svr+xgb 0.5550 | **beat** [+0.0019, +0.0564] | 11 of 11 (p = 0.000, beat) |
| CHM-05 Gas identity under sensor drift | 13,910 | accuracy | 5 of 10 | neural network (MLP) 0.6542 | ASC of lr+xgb+mlp 0.6986 | **beat** [+0.0364, +0.0531] | fixed split |
| EDU-01 Final mathematics grade (with G1 G2) | 395 | RMSE | 4 of 10 | XGBoost 1.8484 | WSCP of ridge+xgb 1.9353 | no gain shown [-0.2583, +0.0731] | 8 of 11 (p = 0.890) |
| EDU-01 Final mathematics grade (without grades) | 395 | RMSE | 1 of 10 | XGBoost 4.6283 | ARC of ridge+mlp 4.9444 | no gain shown [-0.6442, +0.0441] | 4 of 11 (p = 0.513) |
| ENR-02 Building cooling load | 768 | MAE | 7 of 10 | XGBoost 0.4708 | WSCP of xgb+mlp 0.6381 | worse [-0.2275, -0.1065] | 0 of 11 (p = 0.108) |
| ENR-02 Building heating load | 768 | MAE | 1 of 10 | XGBoost 0.2385 | WSCP of ridge+xgb 0.3656 | worse [-0.1696, -0.0897] | 0 of 11 (p = 0.094) |
| ENR-03 Appliance energy use in a house | 19,735 | RMSE | 7 of 10 | XGBoost 69.3348 | WSCDS of xgb+mlp 71.1222 | worse [-2.7005, -0.8543] | fixed split |
| ENR-04 Smart-grid stability | 10,000 | accuracy | 3 of 10 | neural network (MLP) 0.9685 | WSCDS of xgb+mlp 0.9710 | no gain shown [-0.0020, +0.0075] | one split |
| ENR-05 Office occupancy detection (test set 1) | 10,808 | accuracy | 5 of 10 | XGBoost 0.9388 | ASC of xgb+mlp 0.9332 | worse [-0.0101, -0.0015] | fixed split |
| ENR-05 Office occupancy detection (test set 2) | 17,895 | accuracy | 5 of 10 | XGBoost 0.9645 | ASC of xgb+mlp 0.9633 | no gain shown [-0.0032, +0.0007] | fixed split |
| ENR-06 Room occupant count | 10,129 | macro F1 | 6 of 10 | SVM (RBF kernel) 0.7277 | WSCDS of lr+knn+svm+xgb+mlp 0.7263 | no gain shown [-0.0148, +0.0075] | 6 of 11 (p = 0.544) |
| ENV-01 Benzene from low-cost gas sensors | 8,991 | MAE | 5 of 10 | XGBoost 0.2746 | WSCDS of xgb+mlp 0.2258 | **beat** [+0.0403, +0.0582] | fixed split |
| ENV-02 Beijing PM2.5 from weather | 41,757 | RMSE | 5 of 10 | XGBoost 68.7219 | WSCDS of xgb+mlp 68.3525 | no gain shown [-0.1577, +0.8864] | fixed split |
| ENV-03 Ozone days (eight-hour peak) | 2,534 | AUC | 5 of 10 | XGBoost 0.9113 | ARC of lr+svm+xgb+mlp 0.9310 | no gain shown [-0.0060, +0.0473] | 9 of 11 (p = 0.103) |
| ENV-04 Forest-fire burned area (Portugal) | 517 | MAE | 0 of 0 | SVR (RBF kernel) 1.2252 | - | CFA not possible | one split |
| ENV-05 Algerian forest fires | 244 | accuracy | 6 of 10 | XGBoost 1.0000 | WSCDS of lr+xgb 1.0000 | no gain shown [+0.0000, +0.0000] | 0 of 11 (p = 0.460) |
| PHY-02 Gamma vs hadron showers (MAGIC telescope) | 19,020 | AUC | 5 of 10 | XGBoost 0.9338 | WSCDS of xgb+mlp 0.9381 | **beat** [+0.0022, +0.0064] | one split |
| PHY-03 Pulsar candidates (HTRU 2) | 17,898 | G-mean | 7 of 10 | neural network (MLP) 0.9423 | WSCDS of lr+mlp 0.9448 | no gain shown [-0.0034, +0.0094] | one split |
| PHY-04 Radar returns from the ionosphere | 351 | accuracy | 5 of 10 | SVM (RBF kernel) 0.9577 | ARC of svm+mlp 0.8873 | worse [-0.1408, -0.0141] | 1 of 11 (p = 0.210) |
| PHY-05 Neutrino events (MiniBooNE) | 129,596 | AUC | 3 of 10 | neural network (MLP) 0.9865 | ARC of xgb+mlp 0.9872 | **beat** [+0.0004, +0.0009] | one split |
| PHY-06 Star, galaxy or quasar (SDSS DR17, photometry only) | 100,000 | macro F1 | 5 of 10 | neural network (MLP) 0.9250 | ASC of xgb+mlp 0.9282 | **beat** [+0.0012, +0.0052] | one split |
| PHY-06 Star, galaxy or quasar (SDSS DR17, with redshift) | 100,000 | macro F1 | 7 of 10 | XGBoost 0.9879 | ASC of xgb+mlp 0.9878 | no gain shown [-0.0007, +0.0006] | one split |
| PHY-07 Kepler planet candidates | 9,564 | accuracy | 5 of 10 | XGBoost 0.9018 | WSCDS of xgb+mlp 0.9033 | no gain shown [-0.0058, +0.0089] | one split |
| SOC-01 Income above $50K (Adult census) | 45,222 | accuracy | 4 of 10 | XGBoost 0.8673 | WSCDS of lr+xgb 0.8699 | **beat** [+0.0002, +0.0052] | fixed split |
| SOC-02 Violent crime rate of US communities | 1,994 | RMSE | 6 of 10 | XGBoost 0.1463 | WSCP of ridge+xgb 0.1416 | **beat** [+0.0009, +0.0082] | 11 of 11 (p = 0.010, beat) |
| SOC-03 Two-year recidivism (COMPAS data) | 7,214 | accuracy | 2 of 10 | SVM (RBF kernel) 0.6715 | WSCDS of lr+svm 0.6722 | no gain shown [-0.0090, +0.0104] | one split |
| SOC-04 Speed-dating matches | 8,378 | AUC | 5 of 10 | XGBoost 0.8347 | WRCDS of svm+xgb 0.8370 | no gain shown [-0.0024, +0.0071] | one split |
| SOC-05 Online news popularity (Mashable) | 39,644 | accuracy | 3 of 10 | XGBoost 0.6713 | ASC of svm+xgb 0.6721 | no gain shown [-0.0049, +0.0064] | fixed split |
| SWE-01 Defective software modules (NASA CM1) | 327 | AUC | 5 of 10 | XGBoost 0.7543 | WSCP of svm+xgb 0.7716 | no gain shown [-0.1138, +0.1452] | 5 of 11 (p = 0.856) |
| SWE-01 Defective software modules (NASA JM1) | 7,782 | AUC | 5 of 10 | neural network (MLP) 0.7121 | WSCP of lr+knn+svm+xgb+mlp 0.7341 | **beat** [+0.0033, +0.0403] | one split |
| SWE-01 Defective software modules (NASA KC1) | 1,183 | AUC | 3 of 10 | logistic regression 0.6818 | WSCP of lr+svm+xgb 0.7386 | **beat** [+0.0059, +0.1174] | 11 of 11 (p = 0.006, beat) |
| SWE-01 Defective software modules (NASA KC3) | 194 | AUC | 5 of 10 | SVM (RBF kernel) 0.6205 | WSCP of lr+knn+svm+xgb 0.6562 | no gain shown [-0.1082, +0.1706] | 9 of 11 (p = 0.135) |
| SWE-01 Defective software modules (NASA MC1) | 1,988 | AUC | 5 of 10 | XGBoost 0.8235 | ARC of knn+xgb 0.8338 | no gain shown [-0.0102, +0.0371] | 5 of 11 (p = 0.520) |
| SWE-01 Defective software modules (NASA MC2) | 125 | AUC | 7 of 10 | XGBoost 0.6319 | WSCDS of knn+xgb+mlp 0.6250 | no gain shown [-0.1090, +0.0769] | 7 of 11 (p = 0.316) |
| SWE-01 Defective software modules (NASA MW1) | 253 | AUC | 2 of 10 | logistic regression 0.7435 | ASC of svm+mlp 0.7696 | no gain shown [-0.2254, +0.3092] | 8 of 11 (p = 0.367) |
| SWE-01 Defective software modules (NASA PC1) | 705 | AUC | 6 of 10 | XGBoost 0.8818 | WSCDS of lr+knn+xgb+mlp 0.8508 | no gain shown [-0.1001, +0.0313] | 8 of 11 (p = 0.420) |
| SWE-01 Defective software modules (NASA PC2) | 745 | AUC | 5 of 10 | SVM (RBF kernel) 0.9041 | WSCDS of knn+svm+xgb+mlp 0.9201 | no gain shown [-0.0608, +0.1285] | 8 of 11 (p = 0.732) |
| SWE-01 Defective software modules (NASA PC3) | 1,077 | AUC | 1 of 10 | logistic regression 0.8005 | ARC of svm+xgb 0.7997 | no gain shown [-0.0910, +0.0756] | 6 of 11 (p = 0.470) |
| SWE-01 Defective software modules (NASA PC4) | 1,287 | AUC | 6 of 10 | XGBoost 0.9222 | WSCDS of lr+xgb 0.9229 | no gain shown [-0.0234, +0.0241] | 6 of 11 (p = 0.984) |
| SWE-01 Defective software modules (NASA PC5) | 1,711 | AUC | 2 of 10 | XGBoost 0.7828 | WSCP of knn+svm+xgb 0.8030 | **beat** [+0.0005, +0.0431] | 9 of 11 (p = 0.311) |
| TEL-01 Telco customer churn (IBM) | 7,043 | AUC | 8 of 10 | logistic regression 0.8516 | WRCDS of lr+xgb 0.8491 | no gain shown [-0.0076, +0.0021] | one split |
| TEL-02 Room from Wi-Fi signal strength | 2,000 | accuracy | 5 of 10 | XGBoost 0.9900 | ASC of lr+knn+svm+xgb 0.9850 | no gain shown [-0.0150, +0.0050] | 7 of 11 (p = 0.549) |
| VIS-01 Letter recognition | 20,000 | accuracy | 9 of 10 | neural network (MLP) 0.9725 | WSCDS of knn+xgb+mlp 0.9782 | **beat** [+0.0025, +0.0093] | fixed split |

### Retail

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| MS-15 Customer value, step 1: buys in the next quarter | 5,224 | AUC | 3 of 10 | neural network (MLP) 0.8088 | WRCDS of lr+svm+xgb 0.8041 | no gain shown [-0.0118, +0.0026] | one split |
| MS-15 Customer value, step 2: spend if buying (log of 1 + pounds) | 2,245 | RMSE | 5 of 10 | neural network (MLP) 0.9276 | WSCP of ridge+svr+xgb+mlp 0.9132 | no gain shown [-0.0002, +0.0286] | one split |
| RET-01 Online shoppers' purchase intention | 12,330 | F1 | 5 of 10 | XGBoost 0.6700 | ASC of svm+xgb 0.6784 | no gain shown [-0.0074, +0.0255] | one split |
| RET-02 In-vehicle coupon acceptance | 12,684 | AUC | 5 of 10 | XGBoost 0.8571 | WSCP of svm+xgb 0.8548 | worse [-0.0037, -0.0011] | one split |
| RET-03 Hotel booking cancellation | 119,390 | AUC | 1 of 10 | XGBoost 0.9526 | WSCP of lr+mlp 0.9426 | worse [-0.0113, -0.0088] | one split |

### Robotics

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| MS-07 Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 1 of 4: building | 21,048 | accuracy | 5 of 10 | neural network (MLP) 0.9991 | ASC of svm+mlp 0.9991 | no gain shown [+0.0000, +0.0000] | fixed split |
| MS-07 Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 2 of 4: floor | 21,048 | accuracy | 8 of 10 | XGBoost 0.9073 | WSCP of knn+xgb 0.8848 | worse [-0.0342, -0.0117] | fixed split |
| MS-07 Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 3 of 4: longitude (m) | 21,048 | MAE | 5 of 10 | nearest neighbours 7.9237 | WSCP of knn+xgb 8.8086 | worse [-1.3954, -0.3816] | fixed split |
| MS-07 Indoor position: building, floor, then coordinates (UJIIndoorLoc), step 4 of 4: latitude (m) | 21,048 | MAE | 9 of 10 | nearest neighbours 7.2038 | WSCP of knn+mlp 8.1414 | worse [-1.3215, -0.5486] | fixed split |
| ROB-01 Wall-following robot navigation | 5,456 | accuracy | 5 of 10 | XGBoost 0.9963 | WSCP of lr+xgb 0.9954 | no gain shown [-0.0027, +0.0000] | 0 of 11 (p = 0.281) |
| ROB-02 Robot execution failures, LP1: failures in approach to grasp position | 88 | accuracy | 3 of 6 | XGBoost 0.7222 | ASC of xgb+mlp 0.7778 | no gain shown [+0.0000, +0.1667] | 2 of 11 (p = 0.427) |
| ROB-02 Robot execution failures, LP2: failures in transfer of a part | 47 | accuracy | 9 of 10 | logistic regression 0.5000 | WSCDS of lr+xgb 0.5000 | no gain shown [+0.0000, +0.0000] | 2 of 11 (p = 0.472) |
| ROB-02 Robot execution failures, LP3: position of part after a transfer failure | 47 | accuracy | 6 of 10 | SVM (RBF kernel) 0.6000 | ASC of svm+xgb 0.6000 | no gain shown [+0.0000, +0.0000] | 3 of 11 (p = 0.391) |
| ROB-02 Robot execution failures, LP4: failures in approach to ungrasp position | 117 | accuracy | 3 of 6 | XGBoost 0.9167 | WSCDS of svm+xgb+mlp 0.9167 | no gain shown [+0.0000, +0.0000] | 1 of 11 (p = 1.000) |
| ROB-02 Robot execution failures, LP5: failures in motion with part | 164 | accuracy | 5 of 10 | XGBoost 0.6667 | WSCP of xgb+mlp 0.6667 | no gain shown [-0.1515, +0.1515] | 2 of 11 (p = 0.520) |
| ROB-03 Collaborative-robot faults: grip lost | 7,409 | F1 | 5 of 10 | XGBoost 0.6207 | WSCP of svm+xgb 0.6067 | no gain shown [-0.0419, +0.0118] | 2 of 11 (p = 0.391) |
| ROB-03 Collaborative-robot faults: protective stop | 7,355 | F1 | 5 of 10 | XGBoost 0.6218 | WSCP of svm+xgb 0.6333 | no gain shown [-0.0121, +0.0428] | 5 of 11 (p = 0.430) |
| ROB-04 Robot-arm inverse dynamics (SARCOS) | 48,933 | RMSE | 6 of 10 | neural network (MLP) 2.0685 | WSCP of xgb+mlp 1.9286 | **beat** [+0.1030, +0.1800] | fixed split |
| ROB-06 Human activity recognition (smartphone) | 10,299 | accuracy | 8 of 10 | logistic regression 0.9589 | ASC of lr+svm+xgb 0.9654 | **beat** [+0.0017, +0.0112] | fixed split |
| ROB-08 Building and floor from Wi-Fi fingerprints (UJIIndoorLoc) | 21,048 | accuracy | 8 of 10 | XGBoost 0.9001 | WSCP of knn+xgb 0.8965 | no gain shown [-0.0144, +0.0063] | fixed split |

### Transportation

| Project | Rows | Measure | Knee at pair | Best single (test) | CFA's choice (test) | Main split (95% CI) | 11 splits: CFA ahead |
|---|---|---|---|---|---|---|---|
| TRN-01 Bike-sharing demand (Seoul) | 8,760 | RMSE | 5 of 10 | XGBoost 158.1433 | WSCP of xgb+mlp 151.5532 | no gain shown [-0.8702, +14.1894] | one split |
| TRN-02 Car-park occupancy (Birmingham) | 33,505 | RMSE | 3 of 10 | neural network (MLP) 0.0196 | WSCP of xgb+mlp 0.0187 | **beat** [+0.0006, +0.0012] | fixed split |
| TRN-03 Fuel economy (Auto MPG) | 398 | MAE | 5 of 10 | SVR (RBF kernel) 1.8132 | WSCP of svr+xgb+mlp 1.7955 | no gain shown [-0.0766, +0.1106] | 10 of 11 (p = 0.100) |
| TRN-04 Air-pressure system failures (Scania trucks) | 76,000 | cost per truck (10 a false alarm, 500 a missed failure; IDA 2016 challenge) | 5 of 10 | XGBoost 0.6019 | WRCDS of knn+xgb 0.6181 | worse [-0.0231, -0.0100] | fixed split |

### Papers

- AGR-02 Rice variety (Cammeo vs Osmancik): published Cinar & Koklu 2019 (abstract), 10-fold cross-validation, accuracy: logistic regression: 0.9302; published ... multi-layer perceptron: 0.9286; published ... SVM: 0.9283; published ... decision tree: 0.9249; published ... random forest: 0.9239; published ... naive Bayes: 0.9171; published ... k nearest neighbours: 0.8858; ours, our lr, 10-fold cross-validation (their set-up): accuracy 0.9281 (sd 0.0081); ours, our mlp, 10-fold cross-validation (their set-up): accuracy 0.9310 (sd 0.0088); ours, our svm, 10-fold cross-validation (their set-up): accuracy 0.9294 (sd 0.0095); ours, our knn, 10-fold cross-validation (their set-up): accuracy 0.9247 (sd 0.0124)
- AGR-03 Raisin variety (Kecimen vs Besni): published Cinar et al. 2020 (abstract), 10-fold cross-validation, accuracy: logistic regression: 0.8522; published ... multi-layer perceptron: 0.8633; published ... SVM: 0.8644; ours, our lr, 10-fold cross-validation (their set-up): accuracy 0.8656 (sd 0.0231); ours, our mlp, 10-fold cross-validation (their set-up): accuracy 0.8722 (sd 0.0352); ours, our svm, 10-fold cross-validation (their set-up): accuracy 0.8644 (sd 0.0286)
- AGR-04 Pumpkin-seed variety: published Koklu et al. 2021 (abstract), 10-fold cross-validation, accuracy: logistic regression: 0.8792; published ... multi-layer perceptron: 0.8852; published ... SVM: 0.8864; published ... random forest: 0.8756; published ... k nearest neighbours: 0.8764; ours, our lr, 10-fold cross-validation (their set-up): accuracy 0.8792 (sd 0.0219); ours, our mlp, 10-fold cross-validation (their set-up): accuracy 0.8820 (sd 0.0244); ours, our svm, 10-fold cross-validation (their set-up): accuracy 0.8848 (sd 0.0238); ours, our knn, 10-fold cross-validation (their set-up): accuracy 0.8836 (sd 0.0268)
- AGR-05 Wheat-kernel variety (Seeds): published Charytanowicz et al. 2010 cluster the kernels without labels; no classification accuracy to compare: not comparable
- AGR-10 Wine quality from lab tests (red): published Cortez et al. 2009, Table 2, red, multiple regression, 20 runs of 5-fold cross-validation: MAE: 0.5; published ... share within 0.5 points: 0.624; published ... share within 1 point: 0.89; published Cortez et al. 2009, Table 2, red, neural network, 20 runs of 5-fold cross-validation: MAE: 0.51; published Cortez et al. 2009, Table 2, red, SVM, 20 runs of 5-fold cross-validation: MAE: 0.46; ours, our SVR (fixed settings), 20 runs of 5-fold cross-validation, rows split at random (their set-up): MAE 0.4569 (sd 0.0192), share within 0.5 points 0.6217 (sd 0.0210), share within 1 point 0.8962 (sd 0.0150)
- AGR-10 Wine quality from lab tests (white): published Cortez et al. 2009, Table 2, white, multiple regression, 20 runs of 5-fold cross-validation: MAE: 0.59; published ... share within 0.5 points: 0.646; published ... share within 1 point: 0.868; published Cortez et al. 2009, Table 2, white, neural network, 20 runs of 5-fold cross-validation: MAE: 0.58; published Cortez et al. 2009, Table 2, white, SVM, 20 runs of 5-fold cross-validation: MAE: 0.45; ours, our SVR (fixed settings), 20 runs of 5-fold cross-validation, rows split at random (their set-up): MAE 0.5168 (sd 0.0128), share within 0.5 points 0.5753 (sd 0.0134), share within 1 point 0.8647 (sd 0.0095)
- BIO-03 Yeast protein localization: published Horton & Nakai 1996, their probabilistic system, accuracy over 10 classes: 0.55; ours, our lr, 10-fold cross-validation (their set-up): accuracy 0.5937 (sd 0.0369); ours, our knn, 10-fold cross-validation (their set-up): accuracy 0.6071 (sd 0.0250)
- BIO-04 Kingdom from codon usage: published Khomtchouk 2020, 1-nearest neighbour (best of five), accuracy: 0.966; published ... its macro F1: 0.8611; published Khomtchouk 2020, random forest, accuracy: 0.9298; ours, our knn, 5-fold cross-validation (their set-up, all rows): accuracy 0.9504 (sd 0.0074), macro F1 0.8764 (sd 0.0254); ours, our rf, 5-fold cross-validation (their set-up, all rows): accuracy 0.9464 (sd 0.0046), macro F1 0.8218 (sd 0.0195)
- BIO-06 Leukaemia type (ALL vs AML): published Golub et al. 1999: weighted vote of 50 genes on the 34 test samples: 29 called, all 29 right, 5 left uncertain: 29 of 34 called, 0 errors
- BIO-08 Frog species from call recordings: published Colonna et al. 2016: hierarchical classification of the same syllables; no open copy of its numbers could be checked: not checked
- MED-02 Breast-cancer diagnosis (Wisconsin, WDBC): published Street et al. 1993 (abstract): one separating plane on three features, 10-fold cross-validation accuracy: 0.97; published the data set's notes: the same plane, repeated 10-fold cross-validation: 0.975; ours, our logistic regression on the same three features, 10-fold CV repeated 10 times: accuracy: 0.9649 (sd over repeats 0.0014); ours, our logistic regression on all 30 features, 10-fold CV: accuracy 0.9807 (sd 0.0210), AUC 0.9955 (sd 0.0083)
- MED-05 Diabetes from a health survey (BRFSS): published Xie et al. 2019 (abstract): six models on BRFSS 2014 (138,146 people), AUC from: 0.7182; published ... to: 0.7949
- MED-07 Sepsis survival from three features: published Chicco & Jurman 2020 (abstract): top PR AUC on the primary cohort: 0.966
- MED-08 Thyroid-cancer recurrence: published Borzooei et al. 2024: several classifiers on the same 383 patients; no open copy of its numbers could be checked: not checked
- MED-09 Paediatric appendicitis diagnosis: published Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC: 0.8; published ... AUPR: 0.92
- MED-10 Glioma grade (LGG vs GBM): published Tasci et al. 2022 (abstract): their feature selection and ensemble, accuracy on TCGA: 0.87606; ours, our lr, 10-fold cross-validation: accuracy 0.8724 (sd 0.0391); ours, our svm, 10-fold cross-validation: accuracy 0.8641 (sd 0.0431)
- MED-11 Hepatitis C stage from blood tests: published Hoffmann et al. 2018 build decision trees as diagnostic pathways; no single accuracy to compare could be checked: not checked
- MED-12 Cervical-cancer biopsy result: published Fernandes et al. 2017: AUC for each of the four screening outcomes; no open copy of its numbers could be checked: not checked
- MED-13 Fetal state from cardiotocograms: published Ayres de Campos et al. 2000: the program's alerts predicted poor neonatal outcome in a preliminary study of 85 tracings (sensitivity 100%, specificity 99%); a different question from this data set's 3-class label: not comparable
- MED-14 Maternal health risk: published Ahmed et al. 2020: no open copy of its numbers could be checked: not checked; ours, our XGBoost, 10-fold cross-validation with rows split at random (copies on both sides): accuracy 0.8511 (sd 0.0329)
- MED-15 Parkinson's disease from the voice: published Little et al. 2007 introduce two of the voice measures on a different voice-disorder data set; the Parkinson's classification on this file (Little et al. 2009, IEEE TBME) could not be checked here: not checked
- MED-16 Parkinson's severity by telemonitoring: published Tsanas et al. 2010 (abstract): about 7.5 UPDRS points from the clinicians' estimates: 7.5; ours, our tree on the 16 voice measures, recordings split at random, 10-fold CV (their set-up): MAE: MAE 8.2649 (sd 0.2777); ours, our xgb on the 16 voice measures, recordings split at random, 10-fold CV (their set-up): MAE: MAE 6.4939 (sd 0.1794)
- MED-17 One-year survival after lung surgery: published Zięba et al. 2014: boosted SVM, G-mean; no open copy of its numbers could be checked: not checked
- MED-18 Diabetic retinopathy screening (Debrecen): published Antal & Hajdu 2014: an ensemble of classifiers on these features; no open copy of its numbers could be checked: not checked
- MED-19 Mammographic mass malignancy: published Elter et al. 2007 (abstract): case-based reasoning, AUC, on 2,100 DDSM masses: 0.89; published ... decision tree, AUC: 0.87
- MED-20 Breast cancer from routine blood tests (Coimbra): published Patrício et al. 2018 (abstract): SVM on glucose, resistin, age and BMI, Monte Carlo cross-validation, 95% CI of the AUC: 0.87 to 0.91; published ... sensitivity / specificity: 82-88% / 85-90%; ours, our SVM on the same four inputs, 200 random 80/20 splits (their set-up): AUC: AUC 0.8793 (sd 0.0660)
- MED-21 Alzheimer's disease from handwriting (DARWIN): published Cilia et al. 2022: per-task and combined benchmarks; no open copy of its numbers could be checked: not checked
- MED-22 Erythemato-squamous skin disease: published Güvenir et al. 1998: VFI5 accuracy, as cited by a 2022 paper (the original and its set-up could not be checked): 0.962; ours, our nb, 10-fold cross-validation: accuracy 0.8633 (sd 0.0293); ours, our knn, 10-fold cross-validation: accuracy 0.9564 (sd 0.0227)
- MED-23 Cardiac arrhythmia: published Güvenir et al. 1997: VFI5, 10-fold cross-validation, accuracy: 0.62; published ... naive Bayes: 0.5; published ... nearest neighbour: 0.53; ours, our nb, 10-fold cross-validation (their set-up): accuracy 0.1284 (sd 0.0377); ours, our knn, 10-fold cross-validation (their set-up): accuracy 0.5642 (sd 0.0245); ours, our naive Bayes on inputs cut into 10 equal-width bins, the same folds: accuracy 0.6104 (sd 0.0369)
- MED-24 Liver-cancer (HCC) survival: published Santos et al. 2015: accuracy and F-measure of their oversampling with a neural network; no open copy of the numbers could be checked: not checked
- MED-25 Children's bone-marrow transplant survival: published Sikora et al. 2019 learn survival rules on these children; no single accuracy or AUC to compare: not comparable
- MED-26 Indian liver patients (ILPD): published Straw & Wu 2022 (abstract): published models reproduced, 100 random 70/30 splits, accuracy of logistic regression: 0.7131; published ... of the SVM: 0.794; ours, our lr, 100 random 70/30 splits (their set-up): accuracy 0.7196 (sd 0.0280); ours, our svm, 100 random 70/30 splits (their set-up): accuracy 0.7111 (sd 0.0257)
- MED-27 Obesity level (habits and condition only): published no published number for this version: -; ours, our decision tree, 10-fold cross-validation: accuracy: accuracy 0.7485 (sd 0.0291)
- MED-27 Obesity level (all inputs): published De-La-Hoz-Correa et al. 2019 (abstract): decision tree (J48), all inputs, precision: 0.974; ours, our decision tree, 10-fold cross-validation: accuracy: accuracy 0.9290 (sd 0.0190)
- MED-28 Body temperature from infrared thermography: published Wang et al. 2022, Table 5 (this camera, IRT-1): oral temperature from the whole-face maximum, ordinary least squares, root-mean-square difference on 40% of the people (°C): 0.33; published ... their best, segmented linear regression: 0.29; ours, our line on the whole-face maximum (T_Max1), 100 random 60/40 splits (their set-up): RMSE: RMSE 0.2736 (sd 0.0122)
- MS-01 Critical-illness survival, step 1: hospital death (SUPPORT): published Knaus et al. 1995: SUPPORT model, ROC area for surviving 180 days (validation patients): 0.79; ours, the SUPPORT model's 6-month estimate in the file, our test part: ROC area for surviving 180 days: 0.7883
- MS-02 Heart disease: trained in Cleveland, tested in Budapest: published Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked: not checked
- MS-02 Heart disease: trained in Cleveland, tested in Long Beach VA: published Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked: not checked
- MS-02 Heart disease: trained in Cleveland, tested in Zurich and Basel: published Detrano et al. 1989: their Cleveland algorithm's accuracy and ROC area at each centre; no open copy of the numbers could be checked: not checked
- MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 1 of 3: appendicitis or not: published Marcinkevičs et al. 2024 (abstract): multiview concept bottleneck model on ultrasound images, diagnosis, AUROC: 0.8; published ... AUPR: 0.92
- MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 2 of 3: surgical or conservative management: published Marcinkevičs et al. 2024: management, AUROC and AUPR (no open copy of the numbers checked): not checked
- MS-03 Paediatric appendicitis: diagnosis, then management, then severity, step 3 of 3: complicated or uncomplicated: published Marcinkevičs et al. 2024: severity, AUROC and AUPR (no open copy of the numbers checked): not checked
- MS-28 Frogs: family, then genus, then species, step 1 of 3: family: published Colonna et al. 2016: family level of their hierarchical classifier; no open copy of the numbers could be checked: not checked
- MS-28 Frogs: family, then genus, then species, step 2 of 3: genus: published Colonna et al. 2016: genus level of their hierarchical classifier; no open copy of the numbers could be checked: not checked
- MS-28 Frogs: family, then genus, then species, step 3 of 3: species: published Colonna et al. 2016: species level of their hierarchical classifier; no open copy of the numbers could be checked: not checked
- CYB-01 Network intrusion (NSL-KDD): published Tavallaee et al. 2009, Fig. 4, accuracy on KDDTest+ (trained on the first 20% of KDDTrain+): J48: 0.8105; published ... naive Bayes: 0.7656; published ... NBTree: 0.8202; published ... random forest: 0.8067; published ... random tree: 0.8159; published ... multi-layer perceptron: 0.7741; published ... SVM: 0.6952; ours, our tree, first 20% of KDDTrain+ for training, KDDTest+ (their set-up): accuracy 0.7935 (sd 0.0000); ours, our nb, first 20% of KDDTrain+ for training, KDDTest+ (their set-up): accuracy 0.8247 (sd 0.0000); ours, our rf, first 20% of KDDTrain+ for training, KDDTest+ (their set-up): accuracy 0.7793 (sd 0.0000); ours, our mlp, first 20% of KDDTrain+ for training, KDDTest+ (their set-up): accuracy 0.7734 (sd 0.0000); ours, our svm, first 20% of KDDTrain+ for training, KDDTest+ (their set-up): accuracy 0.7666 (sd 0.0000)
- CYB-06 IoT network anomalies (RT-IoT2022): published Sharmila & Nagapadma 2023 train an autoencoder on normal traffic only (normal vs attack); not the same task: not comparable
- CYB-08 Phishing URLs (PhiUSIIL): published Prasad & Chandra 2024: accuracy of their incremental learners; no open copy of the numbers could be checked: not checked
- CYB-09 Android malware from permissions (NATICUSdroid): published Mathur et al. 2021: accuracy of several classifiers; no open copy of the numbers could be checked: not checked; ours, our XGBoost, 10-fold cross-validation with rows split at random (copies on both sides): accuracy 0.9697 (sd 0.0022)
- CYB-11 Spam e-mail (Spambase): published Xu et al. 2026: best single model (MLP), one stratified 70/15/15 split, accuracy: 0.9349; published ... best CFA combination (MLP + a quantum circuit): 0.9407
- CYB-12 SMS spam: published Almeida et al. 2011: accuracy and MCC of several filters (an SVM best); no open copy of the numbers could be checked: not checked
- MFG-04 Semiconductor pass/fail (SECOM): published Munirathinam & Ramadoss 2016: several classifiers after feature selection; no open copy of the numbers could be checked: not checked
- MFG-05 Steel-plate fault type: published Tian et al. 2015: SVM accuracy; no open copy of the numbers could be checked: not checked
- MFG-06 Gas-turbine NOx emissions: published Kaya et al. 2019: benchmark MAE and R2 on 2014-2015; the paper is open, but its PDF could not be downloaded by script, so the numbers were not checked: not checked
- MFG-07 Steel-plant energy consumption: published Sathishkumar et al. 2021 (abstract): CUBIST best of five models; its errors could not be checked: not checked; ours, our XGBoost with CO2 among the inputs (as in the paper), 5 random 80/20 splits: RMSE: RMSE 1.1107 (sd 0.0383)
- MFG-08 Garment team productivity: published Al Imran et al. 2019 (abstract): deep neural network, MAE: 0.086; published ... their baseline: 0.15; ours, our neural network, 10-fold cross-validation (their split is not given in the abstract): MAE 0.0931 (sd 0.0115)
- MFG-09 Naval propulsion decay (compressor): published Coraddu et al. 2016: errors of several learners; no open copy of the numbers could be checked: not checked
- MFG-13 Late-delivery risk (DataCo supply chain): published Dwivedi et al. 2025, Table 6: random forest accuracy (their inputs include delivery status, which is the answer, and columns this data set does not have: distance, weather, carrier, order priority): 0.90443; ours, our random forest, one random 80/20 split of items, with the after-delivery columns kept: accuracy 1.0000 (sd 0.0000); ours, our random forest, one random 80/20 split of items, order-time inputs only (as in the CFA run): accuracy 0.7568 (sd 0.0000)
- MS-23 Supply chain: late-delivery risk, then shipping days (DataCo), step 1 of 2: late or not: published Dwivedi et al. 2025: random forest accuracy for late delivery (their inputs include delivery status, which is the answer, and columns this data set does not have); see MFG-13: 0.90443
- MS-23 Supply chain: late-delivery risk, then shipping days (DataCo), step 2 of 2: real shipping days: published Dwivedi et al. 2025: shipment duration, random forest 'accuracy' (a regression scored as accuracy, with distance, weather and carrier as inputs, which this data set does not have): not comparable: 0.81351
- MS-27 Machine failure, then failure mode (AI4I 2020), step 1 of 2: failure or not: published Matzka 2020: introduces the data set and an explainable model; no open copy of its numbers could be checked: not checked
- CHM-02 Superconductor critical temperature: published Hamidieh 2018, 25 random 2/3-1/3 splits, out-of-sample: XGBoost (tuned) RMSE: 9.5; published ... XGBoost R2: 0.92; published ... multiple regression RMSE: 17.6; published ... multiple regression R2: 0.74; ours, our xgb, 25 random 2/3-1/3 splits (their set-up; repeated compositions on both sides): RMSE 9.6226 (sd 0.1786), R2 0.9211 (sd 0.0031); ours, our ridge, 25 random 2/3-1/3 splits (their set-up; repeated compositions on both sides): RMSE 17.7239 (sd 0.1596), R2 0.7323 (sd 0.0049)
- CHM-03 Ready biodegradability (QSAR): published Mansouri et al. 2013: kNN, PLS-DA, SVM and consensus models on their own 837/218 split; no open copy of the numbers could be checked: not checked
- CHM-04 Fish acute toxicity (LC50): published Cassotti et al. 2015: kNN on the six descriptors, 726 training and 182 test chemicals; no open copy of the numbers could be checked: not checked; ours, our k-NN, 20 random 80/20 splits (copies on both sides): R2 0.6247 (sd 0.0668), RMSE 0.8868 (sd 0.1023)
- CHM-05 Gas identity under sensor drift: published Vergara et al. 2012: weighted SVM ensembles trained batch by batch; no open copy of the numbers could be checked: not checked
- EDU-01 Final mathematics grade (with G1 G2): published Cortez & Silva 2008: RMSE of random forests and others for set-ups A-C; the paper's server did not answer, so the numbers were not checked: not checked
- EDU-01 Final mathematics grade (without grades): published Cortez & Silva 2008: RMSE of random forests and others for set-ups A-C; the paper's server did not answer, so the numbers were not checked: not checked
- ENR-02 Building cooling load: published Tsanas & Xifara 2012: random forests and iteratively reweighted least squares, 10-fold cross-validation; no open copy of the numbers could be checked: not checked
- ENR-02 Building heating load: published Tsanas & Xifara 2012: random forests and iteratively reweighted least squares, 10-fold cross-validation; no open copy of the numbers could be checked: not checked
- ENR-03 Appliance energy use in a house: published Candanedo et al. 2017, test set, from the comments in the authors' published code: GBM RMSE: 66.65; published ... GBM R2: 0.57; published ... random forest RMSE: 68.48; published ... random forest R2: 0.54; published ... random forest MAE: 31.85; published ... SVM (radial) RMSE: 70.74; published ... SVM (radial) R2: 0.5152; published ... SVM (radial) MAE: 31.36; published ... linear model RMSE: 93.18; published ... linear model R2: 0.16; published ... linear model MAE: 51.97; ours, our rf, the paper's split: RMSE 69.0625 (sd 0.0000), R2 0.5380 (sd 0.0000), MAE 31.9065 (sd 0.0000); ours, our svr, the paper's split: RMSE 82.7817 (sd 0.0000), R2 0.3362 (sd 0.0000), MAE 45.1397 (sd 0.0000); ours, our ridge, the paper's split: RMSE 93.2189 (sd 0.0000), R2 0.1582 (sd 0.0000), MAE 51.9786 (sd 0.0000); ours, our xgb, the paper's split: RMSE 69.5908 (sd 0.0000), R2 0.5309 (sd 0.0000), MAE 33.8313 (sd 0.0000)
- ENR-04 Smart-grid stability: published Arzamasov et al. 2018 fit decision trees for insight; no open copy of their accuracies could be checked: not checked
- ENR-05 Office occupancy detection (test set 1): published Candanedo & Feldheim 2016, test set 1, all inputs with time of day and weekday, from the comments in the authors' published code: LDA: 0.979; published Candanedo & Feldheim 2016, test set 1, all inputs with time of day and weekday, from the comments in the authors' published code: random forest: 0.9553; ours, our lda, the official split: accuracy 0.9790 (sd 0.0000); ours, our rf, the official split: accuracy 0.9580 (sd 0.0000)
- ENR-05 Office occupancy detection (test set 2): published Candanedo & Feldheim 2016, test set 2, all inputs with time of day and weekday, from the comments in the authors' published code: LDA: 0.9933; published Candanedo & Feldheim 2016, test set 2, all inputs with time of day and weekday, from the comments in the authors' published code: random forest: 0.9806; ours, our lda, the official split: accuracy 0.9932 (sd 0.0000); ours, our rf, the official split: accuracy 0.9784 (sd 0.0000)
- ENR-06 Room occupant count: published Singh et al. 2018 (abstract): best accuracy: 0.984; published ... best F1: 0.953; ours, our random forest, 5 random 80/20 splits of readings (neighbours on both sides): accuracy 0.9976 (sd 0.0011), macro F1 0.9918 (sd 0.0036)
- ENV-01 Benzene from low-cost gas sensors: published De Vito et al. 2008: neural-network calibration errors; no open copy of the numbers could be checked: not checked
- ENV-02 Beijing PM2.5 from weather: published Liang et al. 2015 adjust PM2.5 for weather in a statistical analysis; no prediction error to compare: not comparable
- ENV-03 Ozone days (eight-hour peak): published Zhang & Fan 2008: results of their ensembles; no open copy of the numbers could be checked: not checked
- ENV-04 Forest-fire burned area (Portugal): published Cortez & Morais 2007 (as summarised in the data set's description): Gaussian SVM on temp, RH, wind and rain, 10-fold cross-validation x 30 runs, MAD in hectares: 12.71; ours, our SVR on the same 4 inputs, the same set-up: MAD in hectares: 12.74 (sd 8.51); ours, the training mean of the area, the same set-up: MAD in hectares: 18.60 (sd 7.65); ours, the training median of the area (no model at all), the same set-up: MAD in hectares: 12.85 (sd 8.53)
- ENV-05 Algerian forest fires: published Abid & Izeboudjen 2020: decision-tree accuracy; no open copy of the numbers could be checked: not checked
- PHY-02 Gamma vs hadron showers (MAGIC telescope): published Bock et al. 2004: hadron acceptance at fixed gamma acceptance for many classifiers; no open copy of the numbers could be checked: not checked
- PHY-03 Pulsar candidates (HTRU 2): published Lyon et al. 2016, results table, HTRU 2, balanced training samples of 200 + 200, G-mean: C4.5: 0.926; published ... MLP: 0.931; published ... naive Bayes: 0.902; published ... SVM: 0.919; published ... GH-VFDT (their stream tree): 0.907; ours, our svm, trained on 200 + 200 drawn at random, tested on the rest, 20 draws (their set-up): G-mean: 0.9241 (sd 0.0047); ours, our mlp, trained on 200 + 200 drawn at random, tested on the rest, 20 draws (their set-up): G-mean: 0.9300 (sd 0.0077)
- PHY-04 Radar returns from the ionosphere: published Xu et al. 2026: best single model (GBM or SVM RBF), one stratified 70/15/15 split, accuracy: 0.9434; published ... best CFA combination (a quantum circuit + GBM + SVM RBF + AdaBoost, WSCDS): 0.9811
- PHY-05 Neutrino events (MiniBooNE): published Roe et al. 2005 compare background kept at fixed signal efficiency, in figures; no single number to compare: not comparable
- PHY-06 Star, galaxy or quasar (SDSS DR17, photometry only): published Clarke et al. 2020 use SDSS DR15 and WISE infrared photometry with 3.1 million training sources; not the same inputs: not comparable
- PHY-06 Star, galaxy or quasar (SDSS DR17, with redshift): published Clarke et al. 2020 use SDSS DR15 and WISE infrared photometry with 3.1 million training sources; not the same inputs: not comparable
- PHY-07 Kepler planet candidates: published McCauliff et al. 2015 (abstract): Autovetter random forest, 3 classes of threshold-crossing events, Q1-Q12 labels: overall error rate 5.85%, i.e. accuracy: 0.9415
- SOC-01 Income above $50K (Adult census): published adult.names (the data set's notes), official split, unknowns removed, MLC++ defaults: accuracy of NBTree: 0.859; published ... FSS naive Bayes: 0.8595; published ... C4.5: 0.8446; published ... naive Bayes: 0.8388; published ... 1 nearest neighbour: 0.7858; published ... 3 nearest neighbours: 0.7965; ours, our nb, the official split: accuracy 0.7718 (sd 0.0000); ours, our tree, the official split: accuracy 0.8231 (sd 0.0000); ours, our knn, the official split: accuracy 0.8400 (sd 0.0000)
- SOC-02 Violent crime rate of US communities: published Redmond & Baveja 2002 build a case-based tool to find similar communities; no prediction error to compare: not comparable
- SOC-03 Two-year recidivism (COMPAS data): published Dressel & Farid 2018, Table 2, 1,000 random 80/20 splits: logistic regression on the 7 inputs, accuracy: 0.666; published ... logistic regression on age and prior convictions only: 0.668; published ... nonlinear SVM on the 7 inputs: 0.652; published ... COMPAS (137 inputs), all defendants: 0.654; ours, our logistic regression on the 7 inputs, 200 random 80/20 splits: accuracy 0.6751 (sd 0.0121), AUC 0.7246 (sd 0.0131); ours, our logistic regression on age and prior convictions, 200 random 80/20 splits: accuracy 0.6774 (sd 0.0109), AUC 0.7221 (sd 0.0125); ours, COMPAS's own score (decile 5 or above = will re-offend), all 7,214 defendants: accuracy: 0.6537
- SOC-04 Speed-dating matches: published Fisman et al. 2006 estimate what drives each decision (regressions); no prediction score to compare: not comparable
- SOC-05 Online news popularity (Mashable): published Fernandes et al. 2015 (as summarised in the data set's notes): random forest, rolling windows, accuracy: 0.67; published ... AUC: 0.73; ours, our random forest, rolling windows (fit on the 10,000 articles before each block of 1,000, over the newest 20%): accuracy 0.6701 (sd 0.0000), AUC 0.7316 (sd 0.0000)
- SWE-01 Defective software modules (NASA CM1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA JM1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA KC1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA KC3): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA MC1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA MC2): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA MW1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA PC1): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA PC2): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA PC3): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA PC4): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- SWE-01 Defective software modules (NASA PC5): published Shepperd et al. 2013 clean the data and show that earlier results are not comparable; no score of their own: not comparable
- TEL-01 Telco customer churn (IBM): published Lalwani et al. 2022: accuracy and AUC of several classifiers; no open copy of the numbers could be checked: not checked
- TEL-02 Room from Wi-Fi signal strength: published Rohra et al. 2017: accuracy of their hybrid neural network; no open copy of the numbers could be checked: not checked
- VIS-01 Letter recognition: published Frey & Slate 1991 (as summarised in the data set's notes): best accuracy, Holland-style adaptive classifiers: a little over 0.80
- RET-01 Online shoppers' purchase intention: published Sakar et al. 2019: accuracy and F1 of their MLP and LSTM; no open copy of the numbers could be checked: not checked
- RET-02 In-vehicle coupon acceptance: published Wang et al. 2017, Table 3, Lasso, bar coupons, 5-fold AUC: 0.795; published Wang et al. 2017, Table 3, Lasso, takeaway food coupons, 5-fold AUC: 0.673; published Wang et al. 2017, Table 3, Lasso, coffee house coupons, 5-fold AUC: 0.786; published Wang et al. 2017, Table 3, Lasso, cheap restaurant coupons, 5-fold AUC: 0.769; published Wang et al. 2017, Table 3, Lasso, expensive restaurant coupons, 5-fold AUC: 0.706; published ... Bayesian rule set (BRS1), bar coupons: 0.773; published ... Bayesian rule set (BRS1), takeaway food coupons: 0.682; published ... Bayesian rule set (BRS1), coffee house coupons: 0.76; published ... Bayesian rule set (BRS1), cheap restaurant coupons: 0.736; published ... Bayesian rule set (BRS1), expensive restaurant coupons: 0.705; ours, our logistic regression, bar coupons only, 5-fold CV (their set-up): AUC: 0.789; ours, our logistic regression, takeaway food coupons only, 5-fold CV (their set-up): AUC: 0.668; ours, our logistic regression, coffee house coupons only, 5-fold CV (their set-up): AUC: 0.783; ours, our logistic regression, cheap restaurant coupons only, 5-fold CV (their set-up): AUC: 0.771; ours, our logistic regression, expensive restaurant coupons only, 5-fold CV (their set-up): AUC: 0.701
- RET-03 Hotel booking cancellation: published Antonio et al. 2017 (abstract): accuracy above 90%, but on four other resort hotels' own records, not this file: not comparable
- ROB-01 Wall-following robot navigation: published Freire et al. 2009: four neural networks; no open copy of the numbers could be checked: not checked
- ROB-02 Robot execution failures, LP1: failures in approach to grasp position: published Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked: not checked
- ROB-02 Robot execution failures, LP2: failures in transfer of a part: published Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked: not checked
- ROB-02 Robot execution failures, LP3: position of part after a transfer failure: published Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked: not checked
- ROB-02 Robot execution failures, LP4: failures in approach to ungrasp position: published Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked: not checked
- ROB-02 Robot execution failures, LP5: failures in motion with part: published Lopes & Camarinha-Matos 1998: no open copy of the numbers could be checked: not checked
- ROB-03 Collaborative-robot faults: grip lost: published Tyrovolas et al. 2024: fuzzy cognitive maps; no open copy of the numbers could be checked: not checked
- ROB-03 Collaborative-robot faults: protective stop: published Tyrovolas et al. 2024: fuzzy cognitive maps; no open copy of the numbers could be checked: not checked
- ROB-04 Robot-arm inverse dynamics (SARCOS): published Rasmussen & Williams 2006, Table 2.1, standardized MSE: linear regression: 0.075; published ... rigid-body dynamics model: 0.104; published ... LWPR (Vijayakumar et al.): 0.04; published ... Gaussian process: 0.011; ours, our ordinary least squares on the official split: standardized MSE: 0.0751
- ROB-06 Human activity recognition (smartphone): published Anguita et al. 2013: multiclass SVM, official test people, accuracy: 0.96; ours, our SVM (RBF kernel) on the official split: accuracy 0.9522 (sd 0.0000)
- ROB-08 Building and floor from Wi-Fi fingerprints (UJIIndoorLoc): published Torres-Sospedra et al. 2014: 1-nearest neighbour, building and floor both right, on the validation set (as cited by later papers; the original could not be checked): 0.8992; ours, our 1-nearest neighbour (Euclidean) on the official split: building-floor hit rate: 0.8857
- TRN-01 Bike-sharing demand (Seoul): published Sathishkumar et al. 2020: RMSE and R2 of several regressors; no open copy of the numbers could be checked: not checked
- TRN-02 Car-park occupancy (Birmingham): published Stolfi et al. 2017: occupancy forecasts per car park; no open copy of the numbers could be checked: not checked; ours, persistence (the next rate = the rate now) on the test part: RMSE: 0.0525
- TRN-03 Fuel economy (Auto MPG): published Quinlan 1993: errors of instance-based, model-based and combined learners; no open copy of the numbers could be checked: not checked
- TRN-04 Air-pressure system failures (Scania trucks): published Gondek et al. 2016 and the challenge's ranking: total cost on these 16,000 test trucks; the numbers could not be checked here: not checked; published for scale, on the test part: calling no truck faulty costs (per truck): 11.7188 (total 187,500); published ... calling every truck faulty costs (per truck): 9.7656 (total 156,250)

<details><summary>Data sources of the projects run in this session</summary>

- AGR-02: [archive.ics.uci.edu/static/public/545/rice+cammeo+and+osmancik.zip](https://archive.ics.uci.edu/static/public/545/rice+cammeo+and+osmancik.zip)
- AGR-03: [archive.ics.uci.edu/static/public/850/raisin.zip](https://archive.ics.uci.edu/static/public/850/raisin.zip)
- AGR-04: [www.muratkoklu.com/datasets/vtdhnd05.php](https://www.muratkoklu.com/datasets/vtdhnd05.php)
- AGR-05: [archive.ics.uci.edu/static/public/236/seeds.zip](https://archive.ics.uci.edu/static/public/236/seeds.zip)
- AGR-10: [archive.ics.uci.edu/static/public/186/wine+quality.zip](https://archive.ics.uci.edu/static/public/186/wine+quality.zip)
- BIO-03: [archive.ics.uci.edu/static/public/110/yeast.zip](https://archive.ics.uci.edu/static/public/110/yeast.zip)
- BIO-04: [archive.ics.uci.edu/static/public/577/codon+usage.zip](https://archive.ics.uci.edu/static/public/577/codon+usage.zip)
- BIO-06: [www.openml.org/data/v1/download/53987](https://www.openml.org/data/v1/download/53987)
- BIO-08: [archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip](https://archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip)
- CHM-02: [archive.ics.uci.edu/static/public/464/superconductivty+data.zip](https://archive.ics.uci.edu/static/public/464/superconductivty+data.zip)
- CHM-03: [archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip](https://archive.ics.uci.edu/static/public/254/qsar+biodegradation.zip)
- CHM-04: [archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip](https://archive.ics.uci.edu/static/public/504/qsar+fish+toxicity.zip)
- CHM-05: [archive.ics.uci.edu/static/public/224/gas+sensor+array+drift+dataset.z](https://archive.ics.uci.edu/static/public/224/gas+sensor+array+drift+dataset.zip)
- CYB-01: [raw.githubusercontent.com/defcom17/NSL_KDD/master/](https://raw.githubusercontent.com/defcom17/NSL_KDD/master/)
- CYB-06: [archive.ics.uci.edu/static/public/942/rt-iot2022.zip](https://archive.ics.uci.edu/static/public/942/rt-iot2022.zip)
- CYB-08: [archive.ics.uci.edu/static/public/967/phiusiil+phishing+url+dataset.zi](https://archive.ics.uci.edu/static/public/967/phiusiil+phishing+url+dataset.zip)
- CYB-09: [archive.ics.uci.edu/static/public/722/naticusdroid+android+permissions](https://archive.ics.uci.edu/static/public/722/naticusdroid+android+permissions+dataset.zip)
- CYB-11: [archive.ics.uci.edu/static/public/94/spambase.zip](https://archive.ics.uci.edu/static/public/94/spambase.zip)
- CYB-12: [archive.ics.uci.edu/static/public/228/sms+spam+collection.zip](https://archive.ics.uci.edu/static/public/228/sms+spam+collection.zip)
- EDU-01: [archive.ics.uci.edu/static/public/320/student+performance.zip](https://archive.ics.uci.edu/static/public/320/student+performance.zip)
- ENR-02: [archive.ics.uci.edu/static/public/242/energy+efficiency.zip](https://archive.ics.uci.edu/static/public/242/energy+efficiency.zip)
- ENR-03: [archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip](https://archive.ics.uci.edu/static/public/374/appliances+energy+prediction.zip), [raw.githubusercontent.com/LuisM78/Appliances-energy-prediction-data/ma](https://raw.githubusercontent.com/LuisM78/Appliances-energy-prediction-data/master/testing.csv)
- ENR-04: [archive.ics.uci.edu/static/public/471/electrical+grid+stability+simula](https://archive.ics.uci.edu/static/public/471/electrical+grid+stability+simulated+data.zip)
- ENR-05: [archive.ics.uci.edu/static/public/357/occupancy+detection.zip](https://archive.ics.uci.edu/static/public/357/occupancy+detection.zip)
- ENR-06: [archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip](https://archive.ics.uci.edu/static/public/864/room+occupancy+estimation.zip)
- ENV-01: [archive.ics.uci.edu/static/public/360/air+quality.zip](https://archive.ics.uci.edu/static/public/360/air+quality.zip)
- ENV-02: [archive.ics.uci.edu/static/public/381/beijing+pm2+5+data.zip](https://archive.ics.uci.edu/static/public/381/beijing+pm2+5+data.zip)
- ENV-03: [archive.ics.uci.edu/static/public/172/ozone+level+detection.zip](https://archive.ics.uci.edu/static/public/172/ozone+level+detection.zip)
- ENV-04: [archive.ics.uci.edu/static/public/162/forest+fires.zip](https://archive.ics.uci.edu/static/public/162/forest+fires.zip)
- ENV-05: [archive.ics.uci.edu/static/public/547/algerian+forest+fires+dataset.zi](https://archive.ics.uci.edu/static/public/547/algerian+forest+fires+dataset.zip)
- MED-02: [archive.ics.uci.edu/static/public/17/breast+cancer+wisconsin+diagnosti](https://archive.ics.uci.edu/static/public/17/breast+cancer+wisconsin+diagnostic.zip)
- MED-05: [archive.ics.uci.edu/static/public/891/data.csv](https://archive.ics.uci.edu/static/public/891/data.csv)
- MED-07: [archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical](https://archive.ics.uci.edu/static/public/827/sepsis+survival+minimal+clinical+records.zip)
- MED-08: [archive.ics.uci.edu/static/public/915/differentiated+thyroid+cancer+re](https://archive.ics.uci.edu/static/public/915/differentiated+thyroid+cancer+recurrence.zip)
- MED-09: [archive.ics.uci.edu/static/public/938/data.csv](https://archive.ics.uci.edu/static/public/938/data.csv)
- MED-10: [archive.ics.uci.edu/static/public/759/glioma+grading+clinical+and+muta](https://archive.ics.uci.edu/static/public/759/glioma+grading+clinical+and+mutation+features+dataset.zip)
- MED-11: [archive.ics.uci.edu/static/public/571/hcv+data.zip](https://archive.ics.uci.edu/static/public/571/hcv+data.zip)
- MED-12: [archive.ics.uci.edu/static/public/383/cervical+cancer+risk+factors.zip](https://archive.ics.uci.edu/static/public/383/cervical+cancer+risk+factors.zip)
- MED-13: [archive.ics.uci.edu/static/public/193/cardiotocography.zip](https://archive.ics.uci.edu/static/public/193/cardiotocography.zip)
- MED-14: [archive.ics.uci.edu/static/public/863/maternal+health+risk.zip](https://archive.ics.uci.edu/static/public/863/maternal+health+risk.zip)
- MED-15: [archive.ics.uci.edu/static/public/174/parkinsons.zip](https://archive.ics.uci.edu/static/public/174/parkinsons.zip)
- MED-16: [archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip](https://archive.ics.uci.edu/static/public/189/parkinsons+telemonitoring.zip)
- MED-17: [archive.ics.uci.edu/static/public/277/thoracic+surgery+data.zip](https://archive.ics.uci.edu/static/public/277/thoracic+surgery+data.zip)
- MED-18: [archive.ics.uci.edu/static/public/329/diabetic+retinopathy+debrecen.zi](https://archive.ics.uci.edu/static/public/329/diabetic+retinopathy+debrecen.zip)
- MED-19: [archive.ics.uci.edu/static/public/161/mammographic+mass.zip](https://archive.ics.uci.edu/static/public/161/mammographic+mass.zip)
- MED-20: [archive.ics.uci.edu/static/public/451/breast+cancer+coimbra.zip](https://archive.ics.uci.edu/static/public/451/breast+cancer+coimbra.zip)
- MED-21: [archive.ics.uci.edu/static/public/732/darwin.zip](https://archive.ics.uci.edu/static/public/732/darwin.zip)
- MED-22: [archive.ics.uci.edu/static/public/33/dermatology.zip](https://archive.ics.uci.edu/static/public/33/dermatology.zip)
- MED-23: [archive.ics.uci.edu/static/public/5/arrhythmia.zip](https://archive.ics.uci.edu/static/public/5/arrhythmia.zip)
- MED-24: [archive.ics.uci.edu/static/public/423/hcc+survival.zip](https://archive.ics.uci.edu/static/public/423/hcc+survival.zip)
- MED-25: [archive.ics.uci.edu/static/public/565/bone+marrow+transplant+children.](https://archive.ics.uci.edu/static/public/565/bone+marrow+transplant+children.zip)
- MED-26: [archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+datase](https://archive.ics.uci.edu/static/public/225/ilpd+indian+liver+patient+dataset.zip)
- MED-27: [archive.ics.uci.edu/static/public/544/estimation+of+obesity+levels+bas](https://archive.ics.uci.edu/static/public/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition.zip)
- MED-28: [archive.ics.uci.edu/static/public/925/data.csv](https://archive.ics.uci.edu/static/public/925/data.csv)
- MFG-04: [archive.ics.uci.edu/static/public/179/secom.zip](https://archive.ics.uci.edu/static/public/179/secom.zip)
- MFG-05: [archive.ics.uci.edu/static/public/198/steel+plates+faults.zip](https://archive.ics.uci.edu/static/public/198/steel+plates+faults.zip)
- MFG-06: [archive.ics.uci.edu/static/public/551/gas+turbine+co+and+nox+emission+](https://archive.ics.uci.edu/static/public/551/gas+turbine+co+and+nox+emission+data+set.zip)
- MFG-07: [archive.ics.uci.edu/static/public/851/steel+industry+energy+consumptio](https://archive.ics.uci.edu/static/public/851/steel+industry+energy+consumption.zip)
- MFG-08: [archive.ics.uci.edu/static/public/597/productivity+prediction+of+garme](https://archive.ics.uci.edu/static/public/597/productivity+prediction+of+garment+employees.zip)
- MFG-09: [archive.ics.uci.edu/static/public/316/condition+based+maintenance+of+n](https://archive.ics.uci.edu/static/public/316/condition+based+maintenance+of+naval+propulsion+plants.zip)
- MFG-13: [data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3](https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded)
- MS-01: [archive.ics.uci.edu/static/public/880/data.csv](https://archive.ics.uci.edu/static/public/880/data.csv)
- MS-02: [archive.ics.uci.edu/static/public/45/heart+disease.zip](https://archive.ics.uci.edu/static/public/45/heart+disease.zip)
- MS-03: [archive.ics.uci.edu/static/public/938/data.csv](https://archive.ics.uci.edu/static/public/938/data.csv)
- MS-07: [archive.ics.uci.edu/static/public/310/ujiindoorloc.zip](https://archive.ics.uci.edu/static/public/310/ujiindoorloc.zip)
- MS-15: [archive.ics.uci.edu/static/public/502/online+retail+ii.zip](https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip)
- MS-23: [data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3](https://data.mendeley.com/public-files/datasets/8gx2fvg2k6/files/72784be5-36d3-44fe-b75d-0edbf1999f65/file_downloaded)
- MS-27: [archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance](https://archive.ics.uci.edu/static/public/601/ai4i+2020+predictive+maintenance+dataset.zip)
- MS-28: [archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip](https://archive.ics.uci.edu/static/public/406/anuran+calls+mfccs.zip)
- MS-29: [archive.ics.uci.edu/static/public/890/data.csv](https://archive.ics.uci.edu/static/public/890/data.csv)
- PHY-02: [archive.ics.uci.edu/static/public/159/magic+gamma+telescope.zip](https://archive.ics.uci.edu/static/public/159/magic+gamma+telescope.zip)
- PHY-03: [archive.ics.uci.edu/static/public/372/htru2.zip](https://archive.ics.uci.edu/static/public/372/htru2.zip)
- PHY-04: [archive.ics.uci.edu/static/public/52/ionosphere.zip](https://archive.ics.uci.edu/static/public/52/ionosphere.zip)
- PHY-05: [archive.ics.uci.edu/static/public/199/miniboone+particle+identificatio](https://archive.ics.uci.edu/static/public/199/miniboone+particle+identification.zip)
- PHY-06: [skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch](https://skyserver.sdss.org/dr17/SkyServerWS/SearchTools/SqlSearch)
- PHY-07: [exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+cumulat](https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+*+from+cumulative&format=csv)
- RET-01: [archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+inten](https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip)
- RET-02: [archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation](https://archive.ics.uci.edu/static/public/603/in+vehicle+coupon+recommendation.zip)
- RET-03: [raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020](https://raw.githubusercontent.com/rfordatascience/tidytuesday/master/data/2020/2020-02-11/hotels.csv)
- ROB-01: [archive.ics.uci.edu/static/public/194/wall+following+robot+navigation+](https://archive.ics.uci.edu/static/public/194/wall+following+robot+navigation+data.zip)
- ROB-02: [archive.ics.uci.edu/static/public/138/robot+execution+failures.zip](https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip)
- ROB-03: [archive.ics.uci.edu/static/public/963/ur3+cobotops.zip](https://archive.ics.uci.edu/static/public/963/ur3+cobotops.zip)
- ROB-04: [gaussianprocess.org/gpml/data/sarcos_inv.mat](http://gaussianprocess.org/gpml/data/sarcos_inv.mat), [gaussianprocess.org/gpml/data/sarcos_inv_test.mat](http://gaussianprocess.org/gpml/data/sarcos_inv_test.mat)
- ROB-06: [archive.ics.uci.edu/static/public/240/human+activity+recognition+using](https://archive.ics.uci.edu/static/public/240/human+activity+recognition+using+smartphones.zip)
- ROB-08: [archive.ics.uci.edu/static/public/310/ujiindoorloc.zip](https://archive.ics.uci.edu/static/public/310/ujiindoorloc.zip)
- SOC-01: [archive.ics.uci.edu/static/public/2/adult.zip](https://archive.ics.uci.edu/static/public/2/adult.zip)
- SOC-02: [archive.ics.uci.edu/static/public/183/communities+and+crime.zip](https://archive.ics.uci.edu/static/public/183/communities+and+crime.zip)
- SOC-03: [raw.githubusercontent.com/propublica/compas-analysis/master/compas-sco](https://raw.githubusercontent.com/propublica/compas-analysis/master/compas-scores-two-years.csv)
- SOC-04: [www.stat.columbia.edu/~gelman/arm/examples/speed.dating/Speed%20Dating](http://www.stat.columbia.edu/~gelman/arm/examples/speed.dating/Speed%20Dating%20Data.csv)
- SOC-05: [archive.ics.uci.edu/static/public/332/online+news+popularity.zip](https://archive.ics.uci.edu/static/public/332/online+news+popularity.zip)
- SWE-01: [ndownloader.figshare.com/files/10937978](https://ndownloader.figshare.com/files/10937978)
- TEL-01: [raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/dat](https://raw.githubusercontent.com/IBM/telco-customer-churn-on-icp4d/master/data/Telco-Customer-Churn.csv)
- TEL-02: [archive.ics.uci.edu/static/public/422/wireless+indoor+localization.zip](https://archive.ics.uci.edu/static/public/422/wireless+indoor+localization.zip)
- TRN-01: [archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip](https://archive.ics.uci.edu/static/public/560/seoul+bike+sharing+demand.zip)
- TRN-02: [archive.ics.uci.edu/static/public/482/parking+birmingham.zip](https://archive.ics.uci.edu/static/public/482/parking+birmingham.zip)
- TRN-03: [archive.ics.uci.edu/static/public/9/auto+mpg.zip](https://archive.ics.uci.edu/static/public/9/auto+mpg.zip)
- TRN-04: [archive.ics.uci.edu/static/public/421/aps+failure+at+scania+trucks.zip](https://archive.ics.uci.edu/static/public/421/aps+failure+at+scania+trucks.zip)
- VIS-01: [archive.ics.uci.edu/static/public/59/letter+recognition.zip](https://archive.ics.uci.edu/static/public/59/letter+recognition.zip)

</details>

## 2026-12-13 05:22 to 05:50: phase 2, the rest of Finance; engine additions

- **05:25 to 05:40: eight finance projects**, one at a time, all phase 2 (five models, knee only). Results are in
  `projects/Finance/`.

  | Project | Rows | Measure | Knee at pair | Best single model (test) | CFA's choice (test) | Main split | 11 splits: CFA ahead |
  |---|---|---|---|---|---|---|---|
  | FIN-06 Taiwanese bankruptcy | 6,819 | AUC | 5 of 10 | XGBoost 0.9485 | WSCP of 4 models 0.9316 | no gain shown | 4 |
  | FIN-07 bank telemarketing | 41,188 | AUC | 5 of 10 | neural network 0.7956 | WSCDS of svm+xgb+mlp 0.8007 | **beat** (+0.005) | one split |
  | FIN-10 caravan insurance (CoIL 2000) | 9,822 | AUC | 3 of 10 | neural network 0.7001 | ARC of lr+xgb 0.7383 | **beat** (+0.038) | official split |
  | FIN-12 Taipei real estate | 414 | RMSE | 3 of 10 | SVR 7.12 | WSCDS of xgb+mlp 6.35 | **beat** | **11** (p = 0.056) |
  | FIN-13 California housing | 20,640 | RMSE of log value | 5 of 10 | XGBoost 0.2173 | WSCDS of xgb+mlp 0.2188 | no gain shown | one split |
  | FIN-14 Ames house prices | 2,925 | RMSE of log price | 3 of 10 | ridge 0.0982 | WSCP of ridge+xgb+mlp 0.0937 | **beat** | **11** (p = 0.001) |
  | FIN-15 Istanbul stock returns | 535 days | RMSE | 5 of 10 | neural network 0.0130 | ARC of ridge+mlp 0.0125 | beat, but see below | time order |
  | FIN-16 Dow Jones weekly returns | 750 | RMSE | 2 of 10 | XGBoost 2.85 | WRCDS of ridge+xgb 2.84 | no gain shown | paper's split |

  - **Papers reproduced.**
    - FIN-06: on a sample of 220 bankrupt and 220 random firms, our SVM gets 87.5% where Liang et al. report 79.1%.
      Their non-bankrupt firms were matched by size and industry, which is harder.
    - FIN-07: our neural network on rolling windows over the most recent contacts gets AUC 0.759. Moro et al. report
      0.80 on later contacts that are not in the public file. Fitted once instead, the network falls to 0.573: the
      economy changed fast in 2010.
    - FIN-10: CFA's choice finds **122 caravan owners among the 800 top-scored test customers**. The challenge winner
      found 121, the organisers' linear benchmark 118, random selection 42. Checked independently from the saved scores.
  - **Reading.**
    - CFA gains where several very different models are close (Ames, CoIL, bank marketing, Taipei).
    - It loses where one model is far ahead (Polish bankruptcy, and Taiwanese bankruptcy, where it was ahead in only 4
      of 11 splits).
    - FIN-15 and FIN-16 are stock returns: no model beats predicting the mean on the test part, so their "beat" or
      "no gain" says nothing about CFA. Each report now shows that no-skill level.
- **Engine additions (05:25 to 05:50).**
  - `cfa/reproduce.py`: N x 2-fold cross-validation (Lessmann et al.), a time-ordered test, and rolling windows (Moro
    et al.).
  - Reports: a fixed split can say what it is ("time order kept", "the paper's split"), and every report gives the
    no-skill level on the test part.
  - `index()` writes one page for a project with several data sets (FIN-05). The summary and the refresh read
    sub-folders.
  - A class missing from a training fold no longer breaks XGBoost or shifts probability columns: it now gets 0 (a
    new check in `tests/check_engine.py`). Group splits for classification keep every class on both sides where
    possible (stratified group k-fold).
  - The README describes the domain folders, the extra-split record, phase 2 and the reproduction step.

## 2026-12-13 04:30 to 05:22: the first ten projects, the one-split-or-eleven record, domain folders, phase 2 begun

- **Your request (about 04:30).**
  - You confirmed the multiclass convention, the rank weights 1/DS and 1/P, and extra splits for small data sets.
  - You asked for one split and eleven splits to be recorded for small data sets (to justify extra splits), for
    `Information` to be filled in, for project folders to be grouped by domain, and for all tests to run overnight.
- **04:22 to 04:45: layout and record.**
  - Project folders are `projects/<domain>/<ID>_<name>/`, using the ten domains of `Information`. Energy, chemistry,
    education and the like sit under `Others`, as they do in `Information`. `python3 catalog/build.py folder <ID>`
    prints a project's folder.
  - `Information` is filled in: every project under its domain and subdomain, written as
    `[ID name]-[domain][subdomain]-[what is predicted; measure]`.
  - Extra splits. A small data set is run on its main split (seed 0) and on ten more random splits (seeds 1-10), with
    every step repeated. Each RESULTS.md has a "One split or 11" table that gives each split's own verdict, and
    `projects/README.md` collects all of them. This record is part of every small project.
- **04:30 to 05:05: the rest of the first ten**, one at a time. Each was compared with its paper first. Folders are
  linked from `projects/README.md`.

  | Project | Rows | Measure | Best single model (test) | CFA's choice (test) | Main split | 11 splits: CFA ahead |
  |---|---|---|---|---|---|---|
  | MED-04 Pima diabetes | 768 | accuracy | logistic regression 0.766 | WRCDS of 5 models 0.799 | no gain shown | 7 (mean +0.009) |
  | MED-01 heart failure | 299 | MCC | SVM 0.384 | WRCP of lda+nb+rf 0.431 | no gain shown | 5 (mean +0.023) |
  | FIN-01 credit-card default | 30,000 | AUC | neural network 0.7776 | WSCP of svm+rf+xgb+mlp 0.7830 | **beat** (+0.005) | one split only |
  | CHM-01 concrete strength | 1,030 | RMSE (MPa) | XGBoost 3.89 | WSCP of spline+et+xgb 3.95 | no gain shown | 2 (mean -0.74 MPa worse) |
  | AGR-01 dry beans (7 classes) | 13,611 | accuracy | neural network 0.9335 | WRCDS of svm+mlp 0.9335 | no gain shown (same labels) | one split only |
  | CYB-07 phishing websites | 11,055 | accuracy | extra trees 0.9765 | ASC of rf+et+xgb 0.9738 | no gain shown | one split only |
  | ENR-01 power-plant output | 9,568 | RMSE (MW) | XGBoost 2.96 | WSCP of et+xgb 3.00 | worse | one split only |
  | MFG-01 machine failure | 10,000 | AUC | XGBoost 0.9738 | WRCDS of svm+rf+xgb+mlp 0.9667 | worse | 8 (mean +0.001) |
  | EDU-02 student dropout (3 classes) | 4,424 | macro F1 | logistic regression 0.716 | ARC of lda+xgb 0.728 | no gain shown | **10** (mean +0.006) |

  - **Papers reproduced.**
    - MED-01: our random forest gets MCC 0.369 over 100 splits; Chicco & Jurman report 0.384.
    - AGR-01: our SVM gets 92.70% in 10-fold cross-validation; Koklu & Ozkan report 93.13%.
    - CYB-07: our decision tree gets 94.6%; Mohammad et al. report 94.24% for C4.5 on their earlier 2,500 sites.
    - ENR-01: our random forest gets MAE 2.54 and RMSE 3.54 MW in 5x2 cross-validation; Tüfekci's bagged trees are
      quoted at 2.82 to 3.22 and 3.79.
    - FIN-01: the sorting smoothing method gives R2 0.960 (slope 0.97) for our neural network. Yeh & Lien say that
      only the neural network estimates the real default probability accurately.
    - MED-04: Xu et al.'s 70/15/15 protocol was replicated on 20 splits. The test-chosen best combination beat the
      test-chosen best single model in all 20 (+0.024), but choices made honestly on validation won 11 of 20 (+0.006).
    - CHM-01, MFG-01 and EDU-02: the papers are behind paywalls and no open copy of their numbers was found, so these
      are marked "not checked".
  - **Reading.**
    - Only FIN-01, the largest data set, shows a gain on its own split.
    - Where one model is clearly best (XGBoost on concrete, power plant and machine failure), fusing it with weaker
      models costs a little.
    - EDU-02 is the one small data set where CFA was ahead on 10 of 11 splits. That is significant across the splits
      (p = 0.033, below), although no single split's bootstrap showed it.
- **04:57 to 05:08: three additions to the engine.** All projects were re-rendered from their saved results with
  `cfa/refresh.py`, without retraining.
  - Small also means at most 500 items in the rarest class, so MFG-01 (339 failures) gets extra splits.
  - Each split records whether the best single model was among the selected models. In CHM-01 it was left out in 7 of
    11 splits: there the knee picks the weak, very different models (splines, SVR, single tree).
  - A test across the 11 splits: the corrected resampled t-test (Nadeau & Bengio 2003, Machine Learning 52:239-281).
    The splits share rows, so a plain t-test would be too confident.
- **05:09 to 05:14: reruns.** MED-03, MED-04 and MED-01 were rerun with the final engine. Every number stayed the
  same; only the new records were added.
- **05:10 to 05:22: phase 2 begun.** It uses five very different models (logistic regression or ridge, nearest
  neighbours, SVM, XGBoost, neural network) and the knee only, with no performance cut. The reference is all five
  models with no selection.
  - FIN-02 German credit (1,000 rows, AUC).
    - The knee is at pair 2 of 10 (lr, svm, xgb kept).
    - Main split: CFA 0.8025 against logistic regression 0.7865, no gain shown. Over 11 splits CFA was ahead in 10
      (mean +0.012, p = 0.28).
    - Lessmann et al. (10x2 cross-validation): logistic regression 0.784, ours 0.779.
  - FIN-03 Australian credit (690 rows, accuracy).
    - The knee is at pair 2 of 10 (knn, svm, xgb kept).
    - Main split: CFA 0.8913 against SVM 0.8623, no gain shown. Over 11 splits CFA was ahead in 8 and tied in 2
      (mean +0.013, p = 0.20).
    - The lab's CFA paper reports 0.8913 too: 123 of 138, so its test part is likely the same size as ours.
  - FIN-05 Polish bankruptcy, five horizons (5,910 to 10,503 firms, AUC).
    - XGBoost (training AUC 0.92-0.95) is far ahead of the other four (0.64-0.84).
    - The knee keeps the very different but weak models, and CFA is worse than XGBoost on all five files (by 0.025
      to 0.050). It was behind on 10 or 11 of 11 splits for four of them.
    - The all-five reference loses too.
    - This is the case the knee alone cannot handle: diversity without a performance floor.

## 2026-12-12 23:02 to 2026-12-13 04:30: catalog of 235 problems, the CFA engine, first project (MED-03)

- **Your request (23:02).**
  - Find free data sets, each with a paper, to run hundreds of CFA studies across many domains.
  - Start simple: problems already solved with basic machine learning, no Cox step. Use Xu et al.'s selection throughout.
  - For the first ~10 projects: ten models, keep six, every combination. Later: 4-5 very different models and the knee only.
  - First fill in the domains in `Information`. Then build a file of data sets and papers with a separate multi-step
    section. Solve one project at a time with fast code (GPU, compiled code). LaTeX papers come later.
- **23:05 to 23:40: studied.**
  - The thesis code (`~/MastersThesis-AgePrediction/analysis/67_single_split.py`, `68_single_figures.py`) and `~/quantumstd1/cfa.py`.
  - The lab's multiclass convention: rank within the item, RSC from each item's top score.
  - The rank-weight convention: 1/DS and 1/P.
- **23:40 to 03:53: research and catalog.**
  - 243 papers, each checked against Crossref, doi.org, arXiv or OpenAlex. Titles, authors and venues come from the
    records, not from memory. 125 UCI and several OpenML data sets were checked through their APIs.
  - 235 projects: 201 single-step projects in 21 domains, plus 34 multi-step projects.
  - The catalog lives in `catalog/`. `build.py` writes `DATASETS_AND_PAPERS.md` and `Information`, and refuses the same
    data and target twice. The original `Information` is in git (`git show HEAD:Information`).
  - Errors caught and fixed:
    - Five wrong title-search matches.
    - A paper key containing a Cyrillic letter.
    - UCI 462 is gone, so TXT-05 now uses UCI 461.
    - Six broken data links were replaced. 14 links that need a login or a manual check are marked as such.
- **03:23: environment.**
  - `.venv` with Python 3.13 and PyTorch 2.15 (CUDA, RTX 4070 Laptop GPU).
  - Also XGBoost 3.4, LightGBM, CatBoost, numba, polars and scikit-learn 1.10.
- **03:55 to 04:05: the engine (`cfa/`).**
  - The thesis recipe, written once for binary, multiclass and regression tasks.
  - Measures are vectorised so that 1,000 bootstrap resamples run in one call.
  - The neural network and nearest neighbours run on the GPU. XGBoost uses the GPU above 20,000 rows. Scores are cached
    per model and split.
  - `tests/check_engine.py` checks every measure against scikit-learn (ties and bootstrap weights included), the
    threshold search against brute force, and scales, ranks, CD, the knee and the search against their definitions.
    All checks pass.
- **04:05 to 04:20: MED-03, heart disease (Statlog, 270 patients), measured by AUC.** Details in
  `projects/Biology/MED-03_heart_disease_statlog/RESULTS.md` (moved there at 04:30).
  - **Main split** (216 training, 54 test).
    - Selection: the knee fell at pair 12 of 45, so all ten models were candidates. The six best performers were kept:
      logistic regression, linear discriminant, SVM, random forest, extra trees and the neural network.
    - Best single model (chosen on training): linear discriminant, test AUC 0.8736.
    - CFA's choice: ASC of logistic regression, linear discriminant and extra trees, test AUC 0.8722.
    - Difference: 95% CI [-0.036, +0.026], so no gain shown. Accuracy and MCC give the same verdict.
  - **Ten more splits.**
    - CFA's choice beat the best single model in 2 of 10 and tied in 3. Mean difference -0.003.
    - Linear discriminant or logistic regression was the best single model every time.
    - In 8 of the 10 splits, more than 40% of the 342 combinations beat the best single model on the test part. The
      training part could not tell which ones.
  - **Xu et al.'s protocol**, 20 splits of 70/15/15, so 41 test patients each.
    - Both picked on the test part, as in their Table II: the best combination beat the best of the five selected models
      in 16 of 20 splits, but only by +0.005 AUC on average. That is 156 tries against 5.
    - Choices made honestly on the validation part: CFA won 10 of 20 splits, mean -0.002.
    - The test-chosen best combination ranged from 0.82 to 1.00 across splits (mean 0.926). Their published 0.9106 and
      0.9444 sit inside that spread, so a 41-patient test part cannot separate them.
  - **Reading.**
    - On this small, mostly linear problem the ten models largely agree (test AUC 0.84 to 0.88), and CFA neither helps
      nor hurts.
    - Gains reported on test parts this small should be read with that spread in mind.

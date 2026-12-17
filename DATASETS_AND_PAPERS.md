# Datasets and papers for Combinatorial Fusion Analysis projects

Built by `catalog/build.py` on 2026-12-16 from `catalog/projects/*.toml`. 250 single-step projects in 23 domains and 34 multi-step projects; 250 of 284 data sets download without an account. Every DOI and arXiv id was checked against Crossref, DataCite or arXiv (`catalog/verify.py`); a reference without a DOI is written out in full.

**How to read an entry.** *Predict* is the question. *Data* links the free data set. *Paper* is the study we compare with: a paper that publishes results on that data for that question; the same experiment on the same data appears once. *Paper reports* quotes the paper's abstract when it states a result; otherwise the number is read from the paper when the project starts and reproduced before CFA is tried. *CFA already published* lists the lab's own CFA papers on the same problem. *Tier*: 1 = small or medium table, minutes on this machine; 2 = larger data or feature building first (GPU helps); 3 = deep learning on images, signals or text at scale, or data access to arrange.

**Rules used.** Free data only (open, or a free account or request, marked). One experiment per data set and question. Multi-step projects (more than one prediction, more than one data set, or one model's output fed into another) are listed separately at the end.

## Order of work

The first ten projects (about ten models each, Xu et al.'s selection keeps six, all 342 combinations):

1. **MED-03** Heart disease (Statlog): 270 patients; Xu et al. (the selection method we copy) report AUC on it, so it checks our engine against the lab's numbers.
2. **MED-04** Diabetes onset (Pima Indians): Pima diabetes, the second Xu et al. benchmark (accuracy); missing values coded as zeros test the preprocessing.
3. **MED-01** Heart-failure survival: Heart-failure survival: 299 patients and many published classifiers (MCC, AUC).
4. **FIN-01** Credit-card default (Taiwan): Credit-card default: 30,000 clients, six published methods; first medium-size binary task.
5. **CHM-01** Concrete compressive strength: Concrete strength: the first regression (the least-squares line from fused score to MPa).
6. **AGR-01** Dry-bean variety from images: Dry beans: the first multiclass task (7 varieties, 13,611 grains).
7. **CYB-07** Phishing websites: Phishing websites: binary with coded features, 11,055 sites.
8. **ENR-01** Combined-cycle power-plant output: Power-plant output: a second regression with few, strong inputs (a likely early knee).
9. **MFG-01** Machine failure (AI4I 2020): Machine failure: rare positives (3.4%), so accuracy and F1 differ from AUC.
10. **EDU-02** University dropout and academic success: Student dropout: three classes with a published F1, from a different domain.

After these, projects use four or five very different models and run only the cognitive-diversity step of the selection, to see whether the knee comes early (which would mean the models are too alike).

## Summary

| ID | Project | Task | Measure | Tier | Access |
|---|---|---|---|---|---|
| FIN-01 | Credit-card default (Taiwan) | binary | Paper: error rate and lift-chart area ratio | 1 | open |
| FIN-02 | German credit scoring | binary | AUC (the benchmark also uses H-measure, Brier score, KS) | 1 | open |
| FIN-03 | Credit-card approval (Australian / Quinlan) | binary | Accuracy (lab paper), AUC (Lessmann et al., on the Statlog version) | 1 | open |
| FIN-04 | Give Me Some Credit (financial distress) | binary | AUC | 2 | login |
| FIN-05 | Polish company bankruptcy | binary | AUC | 1 | open |
| FIN-06 | Taiwanese company bankruptcy | binary | Paper: accuracy, Type I and II errors | 1 | open |
| FIN-07 | Bank telemarketing success | binary | AUC and ALIFT (area of the cumulative lift curve) | 1 | open |
| FIN-08 | Credit-card fraud (European cardholders) | binary | AUPRC (area under precision-recall), AUC | 2 | open |
| FIN-09 | IEEE-CIS card-not-present fraud | binary | AUC, AUPRC, F1 | 2 | login |
| FIN-10 | Caravan insurance buyers (CoIL 2000) | binary | Policy owners found among the 800 top-scored of 4,000 test customers (challenge measure) | 1 | open |
| FIN-11 | Motor insurance claim frequency (France) | regression (counts) | Poisson deviance (out of sample) | 2 | open |
| FIN-12 | Real-estate valuation (Taipei) | regression | RMSE, MAPE | 1 | open |
| FIN-13 | California housing values | regression | RMSE (of log value in the paper's spatial model) | 1 | open |
| FIN-14 | Ames house prices | regression | RMSE of log price | 1 | open |
| FIN-15 | Istanbul Stock Exchange daily returns | regression | RMSE, MAE | 1 | open |
| FIN-16 | Weekly Dow Jones stock returns | regression then ranking | Return of the stock picked each week | 1 | open |
| FIN-17 | Stock and index direction (India) | binary | Accuracy, F-measure | 2 | open |
| FIN-18 | Bitcoin next-day price | regression | MAPE, RMSE | 1 | open |
| FIN-19 | Financial news sentiment (Financial PhraseBank) | multiclass (3) | Accuracy, F1 | 2 | open |
| BIO-01 | Mouse protein expression (learning in Down syndrome) | multiclass (8) | Accuracy | 1 | open |
| BIO-02 | Splice-junction gene sequences | multiclass (3) | Accuracy | 1 | open |
| BIO-03 | Yeast protein localization | multiclass (10) | Accuracy | 1 | open |
| BIO-04 | Kingdom from codon usage | multiclass (11) | Accuracy, macro F1 | 1 | open |
| BIO-05 | Tumour type from RNA-seq (TCGA pan-cancer) | multiclass (5) | Accuracy, macro F1 | 2 | open |
| BIO-06 | Leukaemia type (ALL vs AML) | binary | Test-set errors on the official 34 samples | 1 | open |
| BIO-07 | Liver cirrhosis from the gut microbiome | binary | AUC | 2 | open |
| BIO-08 | Frog species from call recordings | multiclass (10) | Accuracy, F1 | 1 | open |
| BIO-09 | Forest cover type | multiclass (7) | Accuracy (official 15,120 training cells) | 2 | open |
| BIO-10 | ADMET properties of drug candidates (TDC) | binary and regression (22 endpoints) | Per endpoint as TDC sets it (AUROC, AUPRC, MAE, Spearman) | 2 | open |
| BIO-11 | Blood-brain barrier penetration (BBBP) | binary | AUC (MoleculeNet scaffold split), accuracy | 2 | open |
| BIO-12 | BACE-1 inhibitors | binary | AUC, accuracy | 2 | open |
| MED-01 | Heart-failure survival | binary | MCC, ROC AUC, F1 (the paper reports all) | 1 | open |
| MED-02 | Breast-cancer diagnosis (Wisconsin, WDBC) | binary | Accuracy, AUC | 1 | open |
| MED-03 | Heart disease (Statlog) | binary | AUC (as in Xu et al.) | 1 | open |
| MED-04 | Diabetes onset (Pima Indians) | binary | Accuracy (as in Xu et al.) | 1 | open |
| MED-05 | Diabetes from a health survey (BRFSS) | binary | AUC | 1 | open |
| MED-06 | Early readmission of diabetic patients | binary | AUC (the paper reports odds ratios, so ours is the first predictive number) | 2 | open |
| MED-07 | Sepsis survival from three features | binary | PR AUC, ROC AUC, MCC | 1 | open |
| MED-08 | Thyroid-cancer recurrence | binary | Accuracy, AUC | 1 | open |
| MED-09 | Paediatric appendicitis diagnosis | binary | AUROC, AUPR | 1 | open |
| MED-10 | Glioma grade (LGG vs GBM) | binary | Accuracy | 1 | open |
| MED-11 | Hepatitis C stage from blood tests | multiclass (5) | Accuracy, macro F1 | 1 | open |
| MED-12 | Cervical-cancer biopsy result | binary | AUC | 1 | open |
| MED-13 | Fetal state from cardiotocograms | multiclass (3) | Accuracy, macro F1 | 1 | open |
| MED-14 | Maternal health risk | multiclass (3) | Accuracy | 1 | open |
| MED-15 | Parkinson's disease from the voice | binary | Accuracy (subjects kept whole in each split) | 1 | open |
| MED-16 | Parkinson's severity by telemonitoring | regression | MAE (split by person) | 1 | open |
| MED-17 | One-year survival after lung surgery | binary | G-mean, AUC | 1 | open |
| MED-18 | Diabetic retinopathy screening (Debrecen) | binary | Accuracy, AUC | 1 | open |
| MED-19 | Mammographic mass malignancy | binary | AUC | 1 | open |
| MED-20 | Breast cancer from routine blood tests (Coimbra) | binary | AUC, sensitivity, specificity | 1 | open |
| MED-21 | Alzheimer's disease from handwriting (DARWIN) | binary | Accuracy | 1 | open |
| MED-22 | Erythemato-squamous skin disease | multiclass (6) | Accuracy | 1 | open |
| MED-23 | Cardiac arrhythmia | binary (and 13-class) | Accuracy | 1 | open |
| MED-24 | Liver-cancer (HCC) survival | binary | Accuracy, F1 | 1 | open |
| MED-25 | Children's bone-marrow transplant survival | binary | Accuracy, AUC | 1 | open |
| MED-26 | Indian liver patients (ILPD) | binary | Accuracy, AUC | 1 | open |
| MED-27 | Obesity level from eating habits | multiclass (7) | Accuracy | 1 | open |
| MED-28 | Body temperature from infrared thermography | regression | MAE, RMSE | 1 | open |
| MED-29 | Epileptic seizures from EEG (Bonn) | binary (and 5-class) | Accuracy | 2 | check |
| MED-30 | Heartbeat type from ECG (MIT-BIH) | multiclass (5) | Accuracy | 2 | open |
| MED-31 | 12-lead ECG diagnosis (PTB-XL) | multilabel (5 superclasses) | Macro AUC (official folds 1-8 train, 9 validation, 10 test) | 3 | open |
| MED-32 | ICU in-hospital mortality (PhysioNet 2012) | binary | Challenge score min(sensitivity, precision) | 2 | open |
| MED-33 | Early sepsis warning (PhysioNet 2019) | binary (hourly) | Normalised utility score (rewards early, penalises late or false alarms) | 2 | open |
| MED-34 | Abnormal heart sounds (PhysioNet 2016) | binary | MAcc (mean of sensitivity and specificity) | 2 | open |
| MED-35 | Pneumonia from chest X-rays | binary | Accuracy, AUC | 3 | open |
| MED-36 | Skin-lesion type (HAM10000) | multiclass (7) | Balanced accuracy | 3 | open |
| MED-37 | Blood-cell and pathology images (MedMNIST) | multiclass (8 and 9) | Accuracy, AUC (official splits) | 2 | open |
| MED-38 | Sleep stages from EEG (Sleep-EDF) | multiclass (5) | Accuracy, macro F1 (split by subject) | 3 | open |
| ROB-01 | Wall-following robot navigation | multiclass (4) | Accuracy | 1 | open |
| ROB-02 | Robot execution failures | multiclass (per problem LP1-LP5) | Accuracy | 1 | open |
| ROB-03 | Collaborative-robot faults (UR3 CobotOps) | binary | Accuracy, F1 | 1 | open |
| ROB-04 | Robot-arm inverse dynamics (SARCOS) | regression | Normalised mean squared error (official test set) | 1 | open |
| ROB-05 | Floor surface from robot IMU (CareerCon 2019) | multiclass (9) | Accuracy (series grouped by recording) | 2 | login |
| ROB-06 | Human activity recognition (smartphone) | multiclass (6) | Accuracy (official split by person: 21 train, 9 test) | 1 | open |
| ROB-07 | Hand gestures from forearm EMG | multiclass (7) | Accuracy (split by person) | 2 | open |
| ROB-08 | Building and floor from Wi-Fi fingerprints (UJIIndoorLoc) | multiclass (13) | Building-floor hit rate (official validation set) | 1 | open |
| MAT-01 | Rank of elliptic curves from Frobenius traces | multiclass (ranks 0-2) | Accuracy, MCC | 2 | open |
| MAT-02 | Class number of quadratic number fields | binary | Precision, accuracy | 2 | open |
| MAT-03 | Sato-Tate group of genus-2 curves | multiclass | Accuracy, MCC | 2 | open |
| MAT-04 | Dimension of a Fano variety from its quantum period | multiclass | Accuracy | 2 | check |
| MAT-05 | Terminal singularities of toric varieties | binary | Accuracy | 2 | check |
| MAT-06 | Hodge number h11 of Calabi-Yau threefolds (CICY) | multiclass (or regression) | Accuracy (rounded prediction equals the true value) | 2 | open |
| MAT-07 | Knot signature from hyperbolic invariants | regression (even integers) | Accuracy of the rounded signature | 2 | open |
| RET-01 | Online shoppers' purchase intention | binary | Accuracy, F1 | 1 | open |
| RET-02 | In-vehicle coupon acceptance | binary | Accuracy, AUC | 1 | open |
| RET-03 | Hotel booking cancellation | binary | Accuracy, AUC | 1 | open |
| RET-04 | Music-subscription churn (KKBox, WSDM Cup 2018) | binary | Log loss | 2 | login |
| RET-05 | Movie ratings (MovieLens 1M) | regression | RMSE | 2 | open |
| RET-06 | Display-ad click-through (Criteo) | binary | Log loss, AUC | 3 | check |
| TRN-01 | Bike-sharing demand (Seoul) | regression | RMSE, R2 | 1 | open |
| TRN-02 | Car-park occupancy (Birmingham) | regression | MSE, MAE | 1 | open |
| TRN-03 | Fuel economy (Auto MPG) | regression | MAE, RMSE | 1 | open |
| TRN-04 | Air-pressure system failures (Scania trucks) | binary (cost-sensitive) | Total cost = 10 x false alarms + 500 x missed failures (official test set) | 1 | open |
| TRN-05 | Flight departure delays (US) | binary | Classification error | 2 | open |
| TRN-06 | Traffic accident risk (US Accidents) | binary | F1 | 3 | login |
| TRN-07 | German traffic signs (GTSRB) | multiclass (43) | Accuracy (official test set) | 2 | open |
| CYB-01 | Network intrusion (NSL-KDD) | binary (and 5-class) | Accuracy on KDDTest+ (official split) | 1 | open |
| CYB-02 | Network intrusion (UNSW-NB15) | binary (and 10-class) | Accuracy, false-alarm rate (official partitions) | 2 | open |
| CYB-03 | DoS and DDoS attack type (CIC-IDS2017) | multiclass | Macro F1, accuracy | 2 | open |
| CYB-04 | IoT attacks (CICIoT2023) | multiclass (8 families) | Accuracy, macro F1 | 2 | open |
| CYB-05 | IoT botnet traffic (N-BaIoT) | multiclass (11) | Accuracy, false-positive rate | 2 | open |
| CYB-06 | IoT network anomalies (RT-IoT2022) | multiclass (12) | Accuracy, macro F1 | 1 | open |
| CYB-07 | Phishing websites | binary | Accuracy | 1 | open |
| CYB-08 | Phishing URLs (PhiUSIIL) | binary | Accuracy, F1 | 1 | open |
| CYB-09 | Android malware from permissions (NATICUSdroid) | binary | Accuracy, F1 | 1 | open |
| CYB-10 | Windows malware (EMBER 2018) | binary | AUC, detection rate at 0.1% false positives | 3 | open |
| CYB-11 | Spam e-mail (Spambase) | binary | Accuracy (as in Xu et al.) | 1 | open |
| CYB-12 | SMS spam | binary | Accuracy, MCC | 1 | open |
| CYB-13 | Keystroke-dynamics user verification | anomaly detection (per user) | Equal-error rate (each detector trained on the genuine user only) | 1 | open |
| MFG-01 | Machine failure (AI4I 2020) | binary | Accuracy, F1, AUC | 1 | open |
| MFG-02 | Turbofan remaining useful life (C-MAPSS FD001) | regression | RMSE and the PHM08 asymmetric score (official test engines) | 2 | open |
| MFG-03 | Hydraulic valve condition | multiclass (4) | Accuracy | 2 | open |
| MFG-04 | Semiconductor pass/fail (SECOM) | binary | Balanced accuracy, AUC | 1 | open |
| MFG-05 | Steel-plate fault type | multiclass (7) | Accuracy | 1 | open |
| MFG-06 | Gas-turbine NOx emissions | regression | MAE, R2 (train 2011-2013, test 2014-2015 as in the paper) | 1 | open |
| MFG-07 | Steel-plant energy consumption | regression | RMSE, MAE, CV | 1 | open |
| MFG-08 | Garment team productivity | regression | MAE | 1 | open |
| MFG-09 | Naval propulsion decay | regression | MAE, R2 | 1 | open |
| MFG-10 | Bearing faults (CWRU) | multiclass (10) | Accuracy (split by recording to avoid leakage) | 2 | open |
| MFG-11 | Chemical-process faults (Tennessee Eastman) | multiclass (21) | Accuracy, detection rate | 2 | open |
| MFG-12 | Wafer-map defect patterns (WM-811K) | multiclass (9) | Accuracy, macro F1 | 3 | open |
| MFG-13 | Late-delivery risk (DataCo supply chain) | binary | Accuracy, F1 | 1 | open |
| AGR-01 | Dry-bean variety from images | multiclass (7) | Accuracy | 1 | open |
| AGR-02 | Rice variety (Cammeo vs Osmancik) | binary | Accuracy | 1 | open |
| AGR-03 | Raisin variety (Kecimen vs Besni) | binary | Accuracy | 1 | open |
| AGR-04 | Pumpkin-seed variety | binary | Accuracy | 1 | open |
| AGR-05 | Wheat-kernel variety (Seeds) | multiclass (3) | Accuracy | 1 | open |
| AGR-06 | Crop type from optical and radar time series | multiclass (7) | Overall accuracy, per-crop F-score | 2 | open |
| AGR-07 | Cattle behaviour from collar sensors | multiclass | Accuracy, macro F1 (split by cow) | 2 | open |
| AGR-08 | Plant disease from leaf images (PlantVillage) | multiclass (38) | Accuracy | 3 | open |
| AGR-09 | Weed species (DeepWeeds) | multiclass (9) | Accuracy | 3 | open |
| AGR-10 | Wine quality from lab tests | regression (scores 0-10) | MAD and accuracy within 0.5 / 1.0 points | 1 | open |
| ENR-01 | Combined-cycle power-plant output | regression | MAE, RMSE | 1 | open |
| ENR-02 | Building heating load | regression | MAE, MSE | 1 | open |
| ENR-03 | Appliance energy use in a house | regression | RMSE, R2, MAE, MAPE | 1 | open |
| ENR-04 | Smart-grid stability | binary | Accuracy | 1 | open |
| ENR-05 | Office occupancy detection | binary | Accuracy (official training set and two test sets) | 1 | open |
| ENR-06 | Room occupant count | multiclass (4) | Accuracy, macro F1 | 1 | open |
| ENR-07 | Battery cycle life from early cycles | regression | RMSE, mean percent error (official primary and secondary test sets) | 2 | open |
| ENR-08 | Appliance identification from plug-load signatures (PLAID) | multiclass (11) | Accuracy, macro F1 (split by house) | 2 | check |
| ENR-09 | Day-ahead electricity prices | regression (24 hourly prices) | MAE, rMAE, sMAPE, Diebold-Mariano tests (official test years) | 2 | open |
| ENR-10 | Building meter readings (BDG2) | regression | RMSLE (as in the ASHRAE competition) | 3 | open |
| ENV-01 | Benzene from low-cost gas sensors | regression | MAE, RMSE (time-ordered split) | 1 | open |
| ENV-02 | Beijing PM2.5 | regression | RMSE, MAE | 1 | open |
| ENV-03 | Ozone days | binary | AUC, F1 | 1 | open |
| ENV-04 | Forest-fire burned area (Portugal) | regression | MAD, RMSE | 1 | open |
| ENV-05 | Algerian forest fires | binary | Accuracy | 1 | open |
| ENV-06 | Earthquake building damage (Nepal 2015) | multiclass (3) | Accuracy, macro F1 | 2 | check |
| ENV-07 | Land use from satellite images (EuroSAT) | multiclass (10) | Accuracy | 3 | open |
| CHM-01 | Concrete compressive strength | regression | RMSE, R2 | 1 | open |
| CHM-02 | Superconductor critical temperature | regression | RMSE, R2 | 1 | open |
| CHM-03 | Ready biodegradability (QSAR) | binary | Balanced accuracy, sensitivity, specificity | 1 | open |
| CHM-04 | Fish acute toxicity (LC50) | regression | R2, RMSE | 1 | open |
| CHM-05 | Gas identity under sensor drift | multiclass (6) | Accuracy on later batches (train on earlier ones) | 1 | open |
| CHM-06 | Experimental band gap from composition | regression | MAE (Matbench five-fold protocol) | 2 | open |
| CHM-07 | Steel yield strength from composition | regression | MAE (Matbench five-fold protocol) | 2 | open |
| CHM-08 | Aqueous solubility (ESOL) | regression | RMSE (MoleculeNet random and scaffold splits) | 2 | open |
| CHM-09 | Perovskite crystal formation | binary | Precision, accuracy | 3 | check |
| PHY-01 | Higgs boson signal vs background | binary | AUC (last 500,000 events as test, as in the paper) | 2 | open |
| PHY-02 | Gamma vs hadron showers (MAGIC telescope) | binary | AUC | 1 | open |
| PHY-03 | Pulsar candidates (HTRU2) | binary | Recall, false-positive rate, G-mean | 1 | open |
| PHY-04 | Radar returns from the ionosphere | binary | Accuracy (as in Xu et al.) | 1 | open |
| PHY-05 | Neutrino events (MiniBooNE) | binary | Background kept at fixed signal efficiency | 1 | open |
| PHY-06 | Star, galaxy or quasar (SDSS) | multiclass (3) | Accuracy, macro F1 | 1 | check |
| PHY-07 | Kepler planet candidates | binary | Error rate | 1 | open |
| PHY-08 | Galaxy morphology (Galaxy10 DECaLS) | multiclass (10) | Accuracy | 3 | open |
| PHY-09 | Top-quark jet tagging | binary | AUC, background rejection at 30% signal efficiency | 3 | open |
| PHY-10 | LIGO glitch classes (Gravity Spy) | multiclass (22) | Accuracy | 3 | check |
| EDU-01 | Secondary-school final grade (Portugal) | regression (and pass/fail) | RMSE (regression), PCC (pass/fail and five-level) | 1 | open |
| EDU-02 | University dropout and academic success | multiclass (3) | F1, accuracy | 1 | open |
| EDU-03 | Online course outcome (OULAD) | binary | AUC, accuracy | 2 | open |
| EDU-04 | Student performance level (xAPI-Edu) | multiclass (3) | Accuracy | 1 | login |
| EDU-05 | Next answer correctness (ASSISTments 2009) | binary | AUC | 2 | open |
| SOC-01 | Income above $50K (Adult census) | binary | Accuracy (official train/test files) | 1 | open |
| SOC-02 | Violent crime rate of US communities | regression | RMSE, MAE | 1 | open |
| SOC-03 | Two-year recidivism (COMPAS) | binary | Accuracy, AUC, false-positive rates by race | 1 | open |
| SOC-04 | Speed-dating decisions | binary | AUC, accuracy | 1 | open |
| SOC-05 | Online news popularity (Mashable) | binary | Accuracy, AUC | 1 | open |
| SOC-06 | Income from the American Community Survey (Folktables) | binary | Accuracy | 2 | open |
| TXT-01 | Movie-review sentiment (IMDb) | binary | Accuracy (official test set) | 2 | open |
| TXT-02 | Tweet sentiment (Sentiment140) | binary | Accuracy | 2 | open |
| TXT-03 | News topic (AG News) | multiclass (4) | Test error | 2 | open |
| TXT-04 | Truthfulness of political statements (LIAR) | multiclass (6) | Accuracy | 2 | open |
| TXT-05 | Drug-review sentiment | multiclass (3) | Accuracy, Cohen's kappa | 2 | open |
| TXT-06 | Sustainable Development Goal of a text (OSDG) | multiclass (16) | Accuracy | 2 | open |
| TXT-07 | Hate speech vs offensive language | multiclass (3) | Precision, recall, F1 | 2 | open |
| TXT-08 | Emotion in tweets (CARER) | multiclass (6) | Accuracy, macro F1 | 2 | open |
| TXT-09 | Newsgroup topic (20 Newsgroups) | multiclass (20) | Accuracy | 2 | open |
| VIS-01 | Letter recognition | multiclass (26) | Accuracy (first 16,000 train, last 4,000 test, as in the paper) | 1 | open |
| VIS-02 | Handwritten digits (MNIST) | multiclass (10) | Test error | 2 | open |
| VIS-03 | Clothing images (Fashion-MNIST) | multiclass (10) | Accuracy | 2 | open |
| VIS-04 | Small object images (CIFAR-10) | multiclass (10) | Accuracy | 3 | open |
| SPT-01 | NCAA tournament games | binary | Accuracy, Brier score | 2 | login |
| SPT-02 | Football match results (Open International Soccer Database) | multiclass (3) | Ranked probability score (2017 Soccer Prediction Challenge test set) | 2 | check |
| SPT-03 | Tennis match winner (ATP) | binary | Accuracy, log loss, calibration (2014 season as test, as in the paper) | 1 | check |
| TEL-01 | Telco customer churn (IBM) | binary | AUC, accuracy | 1 | open |
| TEL-02 | Room from Wi-Fi signal strength | multiclass (4) | Accuracy | 1 | open |
| TEL-03 | Encrypted and VPN traffic classes (ISCX VPN-nonVPN) | multiclass | Precision, recall | 2 | open |
| SWE-01 | Defective software modules (NASA MDP) | binary | AUC, MCC | 1 | check |
| SWE-02 | Defect-inducing commits (just-in-time) | binary | AUC, recall at 20% effort | 1 | check |
| MS-01 | Critical-illness survival: classifier scores into a Cox model (SUPPORT2) | binary then survival | Harrell's C (the SUPPORT model is the published reference) | 1 | open |
| MS-02 | Heart disease across four hospitals | binary, train on one data set and test on others | AUC per site | 1 | open |
| MS-03 | Paediatric appendicitis: diagnosis, then management, then severity | three linked binary predictions | AUROC and AUPR per step | 1 | open |
| MS-04 | Myocardial-infarction complications over the first three days | several binary outcomes at several times | AUC | 1 | open |
| MS-05 | Hydraulic rig: four components and stability | four multiclass outputs and one binary | Accuracy | 2 | open |
| MS-06 | Turbofan health state, then remaining life | binary then regression | RMSE and PHM08 score | 2 | open |
| MS-07 | Indoor position: building, floor, then coordinates | two classifications then regression | Building hit rate, floor hit rate, mean position error in metres | 1 | open |
| MS-08 | Algorithm selection for SAT solvers (ASlib) | several regressions then a choice | PAR10, share of the gap closed between single best and oracle | 2 | open |
| MS-09 | Telecom churn, appetency and up-selling (Orange KDD Cup 2009) | three binary outputs | AUC per task | 2 | check |
| MS-10 | Hierarchical retail sales forecasting (M5) | forecasting then reconciliation | WRMSSE (weighted root mean squared scaled error) | 3 | login |
| MS-11 | Electricity load: forecasts fed back as inputs | recursive multi-horizon forecasting | ND and NRMSE (as in DeepAR), MAE | 3 | open |
| MS-12 | Industry rotation portfolio | regression then portfolio | Out-of-sample R2 | 2 | open |
| MS-13 | Market timing with equity-premium forecasts | regression then portfolio | Out-of-sample R2, certainty-equivalent return gain | 2 | open |
| MS-14 | Stock movement from tweets and prices (StockNet) | text scores then binary | Accuracy, MCC | 2 | open |
| MS-15 | Customer value: will they buy, then how much | binary times regression | AUC (stage 1), RMSE (stage 2 and combined), lift | 1 | open |
| MS-16 | Motor insurance pure premium: frequency x severity | count model times severity model | Poisson and gamma deviance | 2 | open |
| MS-17 | Peer-to-peer lending: default, then profit | binary then regression then choice | AUC, IRR of the selected portfolio | 2 | login |
| MS-18 | Fraud alerts under an investigation budget | binary then ranked alerts | Alert precision (Pk), card precision | 2 | open |
| MS-19 | Insider threat from logs (CERT r4.2) | feature building, anomaly scores, ranking | Recall at k investigated users, AUC | 3 | open |
| MS-20 | Two-stage intrusion detection (UNSW-NB15) | binary then multiclass | Accuracy, macro F1, false-alarm rate | 2 | open |
| MS-21 | Battery life: early warning, then cycle count | binary then regression | Accuracy (stage 1), RMSE and percent error (stage 2) | 2 | open |
| MS-22 | Hotel cancellations, then overbooking | binary then decision | AUC | 2 | open |
| MS-23 | Supply chain: late-delivery risk, then shipping days | binary then regression | F1, MAE | 1 | open |
| MS-24 | Toxicity assays as a chain (Tox21) | 12 linked binary outputs | Mean AUC (official test set) | 2 | open |
| MS-25 | Consensus scoring in virtual screening (DUD-E) | several scorers then fusion | EF1%, AUC, BEDROC | 3 | open |
| MS-26 | Rank fusion of passage retrievers (MS MARCO) | several rankers then fusion | MRR@10, recall@1000 | 3 | open |
| MS-27 | Machine failure, then failure mode (AI4I 2020) | binary then multiclass | F1 for failure | 1 | open |
| MS-28 | Frogs: family, then genus, then species | three linked multiclass predictions | Accuracy, hierarchical F1 | 1 | open |
| MS-29 | HIV treatment effect (ACTG 175) | two regressions then a treatment rule | Policy value | 1 | open |
| MS-30 | Weekly early warning in online courses (OULAD) | a chain of weekly binary predictions | AUC per week | 2 | open |
| MS-31 | Traffic speed at three horizons (METR-LA) | multi-horizon forecasting | MAE, RMSE, MAPE | 3 | open |
| MS-32 | Sleep staging: epochs, then the night | per-epoch scores then sequence model | Accuracy, macro F1 | 3 | open |
| MS-33 | Microbiome disease models across studies | binary, several data sets | AUC | 2 | open |
| MS-34 | Wafer maps: defect or not, then which pattern | binary then multiclass | Accuracy, macro F1 | 3 | open |
| CYB-14 | Face and fingerprint score fusion (NIST BSSR1) | binary | Paper: genuine accept rate at a fixed false accept rate (ROC) | 1 | open |
| CYB-15 | Anomaly detection without labels (ADBench classical sets) | binary | AUC-ROC (and AUC-PR) | 1 | open |
| TXT-10 | Fusing classic retrieval functions (LETOR 4.0) | ranking | NDCG@k and MAP, as for LETOR's baselines (RankSVM, RankBoost, ListNet, AdaRank) | 1 | check |
| TXT-11 | Hybrid search: lexical and dense retrieval (BEIR) | ranking | NDCG@10 (BEIR) | 2 | open |
| TXT-12 | Translation quality from many automatic metrics (WMT23) | regression | Agreement with MQM at segment and system level (Kendall tau, pairwise accuracy), as in the shared task | 2 | check |
| TXT-13 | Multilingual news topics, one view per language (Reuters RCV1/RCV2) | multiclass | Paper: accuracy and F1 per language | 2 | open |
| BIO-13 | Protein fitness from many zero-shot predictors (ProteinGym DMS) | regression | Spearman correlation per assay, averaged over assays (the leaderboard's measure) | 2 | open |
| BIO-14 | Clinical variant pathogenicity from zero-shot predictors (ProteinGym clinical) | binary | AUC, as on the clinical leaderboard | 1 | open |
| BIO-15 | Multi-omics classification, one view per omics type (ROSMAP, BRCA) | binary and multiclass | ROSMAP: accuracy, F1, AUC | 1 | open |
| BIO-16 | Plant species from three leaf descriptors (100 species) | multiclass | Accuracy | 1 | open |
| VIS-05 | Handwritten digits from six feature sets (Multiple Features) | multiclass | Error rate (paper) | 1 | open |
| VIS-06 | Pet breeds from differently trained image networks (Oxford-IIIT Pets) | multiclass | Mean per-class accuracy (the CLIP paper's linear-probe measure for Pets) | 2 | open |
| ROB-09 | Daily and sports activities from five body-worn sensor units | multiclass | Accuracy (the paper uses several validation schemes, including leaving one person out) | 1 | open |
| MED-39 | Stress from chest and wrist sensors (WESAD) | multiclass | Accuracy and macro F1, leaving one person out (as in the paper) | 2 | open |
| MED-40 | COVID-19 deaths: combining forecasting teams (US COVID-19 Forecast Hub) | regression | Weighted interval score and absolute error of the median, as in the paper | 2 | open |
| MED-41 | Influenza hospital admissions: combining FluSight teams | regression | Weighted interval score (WIS), relative WIS, coverage | 2 | open |
| FCS-01 | Combining the M4 competition's forecasting methods | regression | sMAPE, MASE and their average relative to Naive 2 (OWA) | 2 | open |
| FCS-02 | Geopolitical questions: combining forecasters (Good Judgment Project) | binary | Brier score | 2 | open |
| SPT-04 | Football results from many bookmakers' odds | multiclass | Paper: how well probabilities from odds forecast results | 1 | open |
| ENV-08 | Medium-range weather: physical and machine-learned forecasts (WeatherBench 2) | regression | RMSE and anomaly correlation, area-weighted (the paper's headline scores) | 3 | open |
| BIO-17 | Protein model accuracy from many quality-assessment predictors (CASP14) | regression | Per target: correlation of predicted and observed accuracy, and the loss from picking the top-scored model, as in the assessment | 2 | open |
| ENV-09 | River flow from five hydrological models (CAMELS basins) | regression | Nash-Sutcliffe efficiency per basin, summarised over basins, as in the paper | 2 | open |
| ROB-10 | Physical activities from three body-worn sensors and a heart-rate monitor (PAMAP2) | multiclass | Accuracy and F1, with and without the test person in training, as in the paper | 2 | open |
| SWE-03 | Defect-prone classes from five families of metrics (bug prediction benchmark) | binary | Paper: classification and ranking, with and without review effort | 1 | open |
| BIO-18 | Gene regulatory networks from 35 inference methods (DREAM5) | binary | AUPR and AUROC of the ranked edge list, as in the challenge | 2 | login |
| VIS-07 | Emotion from voice and face (RAVDESS) | multiclass | Accuracy, cross-validation by actor (5 folds), as in Luna-Jimenez et al. | 3 | open |
| FCS-03 | US inflation, growth and unemployment from individual professional forecasters (Survey of Professional Forecasters) | regression | Mean squared error, against the equal-weighted average of the forecasters | 2 | open |
| ENV-10 | Hurricane intensity and track from many forecast models (NHC guidance) | regression | Mean absolute intensity error (kt) and mean track error (km) per lead time, as in NHC verification | 2 | open |
| VIS-08 | Animal class from six image descriptors (Animals with Attributes) | multiclass | Accuracy and mean per-class accuracy (class sizes differ) | 2 | open |
| ROB-11 | Daily activities and gestures from body-worn, object and ambient sensors (Opportunity) | multiclass | Weighted F1 on the challenge's test runs, as in the challenge | 2 | open |
| TXT-14 | Answers to exam questions from many open language models (MMLU-Pro) | multiclass | Accuracy | 2 | login |
| ENV-11 | Air pollution from several European forecast models (CAMS regional ensemble) | regression | RMSE and bias at the stations, against the ensemble median | 3 | login |
| MLB-01 | Every stored prediction of 27 model families on 51 tabular data sets (TabArena) | binary, multiclass and regression | Each data set's own measure (ROC AUC, log loss or RMSE), summarised by Elo and average rank, as on the leaderboard | 2 | open |
| MED-42 | RSV hospital admissions: combining forecast hub teams | regression (weekly counts, 0-3 weeks ahead) | Weighted interval score and absolute error of the median forecast, as the hub scores teams | 1 | open |
| MED-43 | West Nile virus neuroinvasive disease: combining challenge teams | regression (annual county counts, binned probabilities) | Log score of the binned forecast and discriminatory power, as in the evaluation | 2 | request |
| FIN-20 | Asset-return quintiles: combining the M6 competition's teams | multiclass (5 return quintiles) | Ranked probability score over the five quintiles (the competition's forecasting measure), and the information ratio for the investment track | 2 | check |
| ENV-12 | Next-day earthquake forecasts from 25 models (CSEP California) | binary per cell and day (counts of M >= 3.95 events) | The CSEP consistency and comparison tests (log likelihood per cell, information gain per earthquake) | 3 | open |
| AGR-11 | Crop yields from fourteen global crop models (GGCMI phase 1) | regression | Correlation and RMSE of simulated against reported yields (FAOSTAT and the Iizumi gridded yields), as in the paper's evaluation | 3 | open |
| BIO-19 | Protein-ligand binding affinity from 17 published scoring models (CASF-2016) | regression | Pearson correlation of predicted and measured affinity (CASF's scoring power), as every one of these papers reports | 1 | open |
| BIO-20 | Protein model quality from the CAMEO quality-estimation servers | regression (per target) | Per-target correlation of predicted and observed accuracy, and the loss from choosing the top-scored model, as CAMEO reports them | 2 | check |
| TXT-15 | Exam answers from many language models (HELM public results) | multiclass (the answer options) | Accuracy per scenario, as on the HELM leaderboard | 2 | open |
| TXT-16 | News stories told by three news sources, one model per source (3-Sources) | multiclass (6) | The paper measures clustering agreement (NMI) | 1 | open |
| CHM-10 | Crystal stability from many machine-learned energy models (Matbench Discovery) | regression | The benchmark's own: F1 of the stability decision (predicted energy above the hull below zero) and MAE of the formation energy in eV/atom | 1 | open |
| BIO-21 | Protein model accuracy from the CASP16 accuracy estimators | regression | Per target: correlation of predicted and observed accuracy, and the loss from picking the top-scored model, as in the assessment | 2 | open |
| MLB-02 | Per-fold predictions of nine AutoML frameworks (AMLB) | classification | Each task's own measure (AUC, log loss or RMSE), as the benchmark reports | 2 | check |
| BIO-22 | Protein function from the CAFA predictors | classification | Fmax and the semantic distance Smin over the ontology, as the challenge reports | 3 | check |
| BIO-23 | Single-cell tasks from many published methods (Open Problems) | regression | Each task's own metrics, as the platform reports them | 3 | check |
| TXT-17 | Fusing the TREC-COVID participants' own runs | classification | NDCG@10, P@5 and bpref per topic, as the round reports | 1 | open |
| FCS-04 | Euro-area inflation, growth and unemployment from the ECB's individual forecasters | regression | Mean squared error against the realised value, relative to the survey's equal-weighted average, exactly as Genre et al. (2013) report it | 1 | open |

## Finance

Subdomains: Portfolio Management; Stock price prediction; Credit risk and lending; Bankruptcy prediction; Fraud detection; Insurance; Real estate; Banking and marketing; Financial text.

Multi-step projects that belong here too: MS-12 (Industry rotation portfolio), MS-13 (Market timing with equity-premium forecasts), MS-14 (Stock movement from tweets and prices (StockNet)), MS-16 (Motor insurance pure premium: frequency x severity), MS-17 (Peer-to-peer lending: default, then profit), MS-18 (Fraud alerts under an investigation budget).

#### FIN-01 · Credit-card default (Taiwan)

- **Predict:** Whether a card holder defaults on next month's payment (binary)
- **Data:** [UCI 350: Default of Credit Card Clients](https://archive.ics.uci.edu/dataset/350/default+of+credit+card+clients) · 30,000 rows x 23 features · open download
- **Paper:** Yeh and Lien (2009). The comparisons of data mining techniques for the predictive accuracy of probability of default of credit card clients. *Expert Systems with Applications 36(2), 2473-2480*. [doi:10.1016/j.eswa.2007.12.020](https://doi.org/10.1016/j.eswa.2007.12.020)
- **Measure:** Paper: error rate and lift-chart area ratio; ours: AUC, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Six months of bills, payments and repayment status of 30,000 Taiwanese card holders; the paper compares six data-mining methods.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-01_credit_card_default_taiwan`](projects/Finance/FIN-01_credit_card_default_taiwan/RESULTS.md) (results written)

#### FIN-02 · German credit scoring

- **Predict:** Good or bad credit risk of a loan applicant (binary)
- **Data:** [UCI 144: Statlog (German Credit Data)](https://archive.ics.uci.edu/dataset/144/statlog+german+credit+data) · 1,000 rows x 20 features · open download
- **Paper:** Lessmann et al. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research. *European Journal of Operational Research 247(1), 124-136*. [doi:10.1016/j.ejor.2015.05.030](https://doi.org/10.1016/j.ejor.2015.05.030)
- **Measure:** AUC (the benchmark also uses H-measure, Brier score, KS)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The classic 1,000-applicant credit file; Lessmann et al. benchmark 41 classifiers (and ensembles) on it and seven other credit sets.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-02_german_credit_scoring`](projects/Finance/FIN-02_german_credit_scoring/RESULTS.md) (results written)

#### FIN-03 · Credit-card approval (Australian / Quinlan)

- **Predict:** Whether a credit-card application is approved (binary)
- **Data:** [UCI 27: Credit Approval](https://archive.ics.uci.edu/dataset/27/credit+approval) · 690 rows x 15 features · open download
- **Paper:** Wu et al. (2025). A Model Fusion Approach for Enhancing Credit Approval Decision Making. *2025 Artificial Intelligence for Business (AIxB), 35-40*. [doi:10.1109/aixb65684.2025.00013](https://doi.org/10.1109/aixb65684.2025.00013)
- **Paper:** Lessmann et al. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research. *European Journal of Operational Research 247(1), 124-136*. [doi:10.1016/j.ejor.2015.05.030](https://doi.org/10.1016/j.ejor.2015.05.030)
- **Measure:** Accuracy (lab paper), AUC (Lessmann et al., on the Statlog version)
- **Paper reports:** Lab CFA paper: "The CFA results show an accuracy of 89.13% which is better than conventional machine learning and ensemble methods."
- **CFA already published:** Wu et al. (2025). A Model Fusion Approach for Enhancing Credit Approval Decision Making. *2025 Artificial Intelligence for Business (AIxB), 35-40*. [doi:10.1109/aixb65684.2025.00013](https://doi.org/10.1109/aixb65684.2025.00013)
- **About:** 690 applications with anonymised attributes; UCI 143 (Statlog Australian) is the same data cleaned, so it is not listed again.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-03_credit_card_approval_australian_quinlan`](projects/Finance/FIN-03_credit_card_approval_australian_quinlan/RESULTS.md) (results written)

#### FIN-04 · Give Me Some Credit (financial distress)

- **Predict:** Serious delinquency within two years (binary)
- **Data:** [Give Me Some Credit (Kaggle 2011)](https://www.kaggle.com/c/GiveMeSomeCredit) · 150,000 x 10 · free account needed
- **Paper:** Lessmann et al. (2015). Benchmarking state-of-the-art classification algorithms for credit scoring: An update of research. *European Journal of Operational Research 247(1), 124-136*. [doi:10.1016/j.ejor.2015.05.030](https://doi.org/10.1016/j.ejor.2015.05.030)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A large consumer-credit set used as one of the eight benchmark sets in Lessmann et al.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-04_give_me_some_credit_financial_distress` (not run yet)

#### FIN-05 · Polish company bankruptcy

- **Predict:** Bankruptcy within one to five years from 64 financial ratios (binary)
- **Data:** [UCI 365: Polish Companies Bankruptcy](https://archive.ics.uci.edu/dataset/365/polish+companies+bankruptcy+data) · 10,503 rows x 65 features · open download
- **Paper:** Zięba et al. (2016). Ensemble boosted trees with synthetic features generation in application to bankruptcy prediction. *Expert Systems with Applications 58, 93-101*. [doi:10.1016/j.eswa.2016.04.001](https://doi.org/10.1016/j.eswa.2016.04.001)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Five forecasting horizons of Polish manufacturing firms; the paper proposes boosted trees with synthetic features.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-05_polish_company_bankruptcy`](projects/Finance/FIN-05_polish_company_bankruptcy/RESULTS.md) (results written)

#### FIN-06 · Taiwanese company bankruptcy

- **Predict:** Bankruptcy from financial ratios and corporate-governance indicators (binary)
- **Data:** [UCI 572: Taiwanese Bankruptcy Prediction](https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction) · 6,819 rows x 95 features · open download
- **Paper:** Liang et al. (2016). Financial ratios and corporate governance indicators in bankruptcy prediction: A comprehensive study. *European Journal of Operational Research 252(2), 561-572*. [doi:10.1016/j.ejor.2016.01.012](https://doi.org/10.1016/j.ejor.2016.01.012)
- **Measure:** Paper: accuracy, Type I and II errors; ours: AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 6,819 firms from the Taiwan Economic Journal, 1999-2009; very imbalanced (about 3% bankrupt).
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-06_taiwanese_company_bankruptcy`](projects/Finance/FIN-06_taiwanese_company_bankruptcy/RESULTS.md) (results written)

#### FIN-07 · Bank telemarketing success

- **Predict:** Whether a client subscribes to a term deposit after a call (binary)
- **Data:** [UCI 222: Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) · 45,211 rows x 16 features · open download
- **Paper:** Moro et al. (2014). A data-driven approach to predict the success of bank telemarketing. *Decision Support Systems 62, 22-31*. [doi:10.1016/j.dss.2014.03.001](https://doi.org/10.1016/j.dss.2014.03.001)
- **Measure:** AUC and ALIFT (area of the cumulative lift curve)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Portuguese bank campaigns 2008-2013; the paper compares logistic regression, trees, neural nets and SVM.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-07_bank_telemarketing_success`](projects/Finance/FIN-07_bank_telemarketing_success/RESULTS.md) (results written)

#### FIN-08 · Credit-card fraud (European cardholders)

- **Predict:** Whether a transaction is fraudulent (binary)
- **Data:** [OpenML 1597](https://www.openml.org/d/1597) · open download
- **Paper:** Pozzolo et al. (2015). Calibrating Probability with Undersampling for Unbalanced Classification. *2015 IEEE Symposium Series on Computational Intelligence, 159-166*. [doi:10.1109/ssci.2015.33](https://doi.org/10.1109/ssci.2015.33)
- **Measure:** AUPRC (area under precision-recall), AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 284,807 transactions over two days with 492 frauds; PCA-transformed features.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-08_credit_card_fraud_european_cardholders` (not run yet)

#### FIN-09 · IEEE-CIS card-not-present fraud

- **Predict:** Whether an online transaction is fraudulent (binary)
- **Data:** [IEEE-CIS Fraud Detection (Kaggle 2019)](https://www.kaggle.com/c/ieee-fraud-detection) · 590,540 x 433 · free account needed
- **Paper:** Han and Wu (2026). Validation-Stage Combinatorial Fusion Analysis for Imbalanced Credit-Card Fraud Detection. *arXiv preprint arXiv:2606.10393*. [arXiv:2606.10393](https://arxiv.org/abs/2606.10393)
- **Measure:** AUC, AUPRC, F1
- **Paper reports:** Lab CFA paper: "diversity-weighted score fusion of Random Forest, XGBoost, and LightGBM ... AUC-ROC = 0.9405, AUPRC = 0.6699, and F1 = 0.6373."
- **CFA already published:** Han and Wu (2026). Validation-Stage Combinatorial Fusion Analysis for Imbalanced Credit-Card Fraud Detection. *arXiv preprint arXiv:2606.10393*. [arXiv:2606.10393](https://arxiv.org/abs/2606.10393)
- **About:** Vesta e-commerce transactions with identity tables; the lab used a 60/20/20 split and 480 fusion configurations.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-09_ieee_cis_card_not_present_fraud` (not run yet)

#### FIN-10 · Caravan insurance buyers (CoIL 2000)

- **Predict:** Whether a customer owns a caravan insurance policy (binary)
- **Data:** [UCI 125: Insurance Company Benchmark (COIL 2000)](https://archive.ics.uci.edu/dataset/125/insurance+company+benchmark+coil+2000) · 9,000 rows · open download
- **Paper:** van der Putten and van Someren (2004). A Bias-Variance Analysis of a Real World Learning Problem: The CoIL Challenge 2000. *Machine Learning 57(1-2), 177-195*. [doi:10.1023/b:mach.0000035476.95130.99](https://doi.org/10.1023/b:mach.0000035476.95130.99)
- **Measure:** Policy owners found among the 800 top-scored of 4,000 test customers (challenge measure)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A data-mining competition with an official train/test split; the paper analyses why entries differed (bias and variance).
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-10_caravan_insurance_buyers_coil_2000`](projects/Finance/FIN-10_caravan_insurance_buyers_coil_2000/RESULTS.md) (results written)

#### FIN-11 · Motor insurance claim frequency (France)

- **Predict:** Number of claims per policy-year (Poisson, with exposure) (regression (counts))
- **Data:** [OpenML 41214](https://www.openml.org/d/41214) · open download
- **Paper:** Noll et al. (2018). Case Study: French Motor Third-Party Liability Claims. *SSRN Electronic Journal*. [doi:10.2139/ssrn.3164764](https://doi.org/10.2139/ssrn.3164764)
- **Measure:** Poisson deviance (out of sample)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 678,013 French motor third-party liability policies (freMTPL2freq); the case study compares GLM, boosting and neural nets.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-11_motor_insurance_claim_frequency_france` (not run yet)

#### FIN-12 · Real-estate valuation (Taipei)

- **Predict:** House price per unit area (regression)
- **Data:** [UCI 477: Real Estate Valuation](https://archive.ics.uci.edu/dataset/477/real+estate+valuation+data+set) · 414 rows x 6 features · open download
- **Paper:** Yeh and Hsu (2018). Building real estate valuation models with comparative approach through case-based reasoning. *Applied Soft Computing 65, 260-271*. [doi:10.1016/j.asoc.2018.01.029](https://doi.org/10.1016/j.asoc.2018.01.029)
- **Measure:** RMSE, MAPE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 414 sales in Sindian District with age, distance to MRT, nearby stores and coordinates.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-12_real_estate_valuation_taipei`](projects/Finance/FIN-12_real_estate_valuation_taipei/RESULTS.md) (results written)

#### FIN-13 · California housing values

- **Predict:** Median house value of a census block group (regression)
- **Data:** [OpenML 537](https://www.openml.org/d/537) · 20,640 x 8 · open download
- **Paper:** Kelley Pace and Barry (1997). Sparse spatial autoregressions. *Statistics & Probability Letters 33(3), 291-297*. [doi:10.1016/s0167-7152(96)00140-x](https://doi.org/10.1016/s0167-7152(96)00140-x)
- **Measure:** RMSE (of log value in the paper's spatial model)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1990 census block groups; the dataset behind many regression benchmarks.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-13_california_housing_values`](projects/Finance/FIN-13_california_housing_values/RESULTS.md) (results written)

#### FIN-14 · Ames house prices

- **Predict:** Sale price of a house (log scale) (regression)
- **Data:** [Ames Housing (De Cock)](https://jse.amstat.org/v19n3/decock/AmesHousing.txt) · 2,930 x 80 · open download
- **Paper:** De Cock (2011). Ames, Iowa: Alternative to the Boston Housing Data as an End of Semester Regression Project. *Journal of Statistics Education 19(3)*. [doi:10.1080/10691898.2011.11889627](https://doi.org/10.1080/10691898.2011.11889627)
- **Measure:** RMSE of log price
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Residential sales in Ames, Iowa 2006-2010, designed as a modern replacement for the Boston housing data.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-14_ames_house_prices`](projects/Finance/FIN-14_ames_house_prices/RESULTS.md) (results written)

#### FIN-15 · Istanbul Stock Exchange daily returns

- **Predict:** Next ISE-100 daily return from other world indices (regression)
- **Data:** [UCI 247: ISTANBUL STOCK EXCHANGE](https://archive.ics.uci.edu/dataset/247/istanbul+stock+exchange) · 536 rows x 10 features · open download
- **Paper:** Akbilgic et al. (2013). A novel Hybrid RBF Neural Networks model as a forecaster. *Statistics and Computing 24(3), 365-375*. [doi:10.1007/s11222-013-9375-7](https://doi.org/10.1007/s11222-013-9375-7)
- **Measure:** RMSE, MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 536 trading days (2009-2011) of ISE and seven international indices; the paper proposes a hybrid RBF network.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-15_istanbul_stock_exchange_daily_returns`](projects/Finance/FIN-15_istanbul_stock_exchange_daily_returns/RESULTS.md) (results written)

#### FIN-16 · Weekly Dow Jones stock returns

- **Predict:** Next week's percent change of each of 30 Dow Jones stocks (regression then ranking)
- **Data:** [UCI 312: Dow Jones Index](https://archive.ics.uci.edu/dataset/312/dow+jones+index) · 750 rows x 15 features · open download
- **Paper:** Brown et al. (2013). Dynamic-Radius Species-Conserving Genetic Algorithm for the Financial Forecasting of Dow Jones Index Stocks. *Lecture Notes in Computer Science, 27-41*. [doi:10.1007/978-3-642-39712-7_3](https://doi.org/10.1007/978-3-642-39712-7_3)
- **Measure:** Return of the stock picked each week; RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Weekly prices for 2011; the paper picks the stock with the largest expected return with a genetic algorithm.
- **Tier:** 1
- **Folder:** [`projects/Finance/FIN-16_weekly_dow_jones_stock_returns`](projects/Finance/FIN-16_weekly_dow_jones_stock_returns/RESULTS.md) (results written)

#### FIN-17 · Stock and index direction (India)

- **Predict:** Whether the price goes up the next day (Nifty, Sensex, Reliance, Infosys) (binary)
- **Data:** [Daily prices 2003-2012 (Yahoo Finance / NSE)](https://finance.yahoo.com/) · about 2,500 days x 10 indicators, 4 series · open download
- **Paper:** Patel et al. (2015). Predicting stock and stock price index movement using Trend Deterministic Data Preparation and machine learning techniques. *Expert Systems with Applications 42(1), 259-268*. [doi:10.1016/j.eswa.2014.07.040](https://doi.org/10.1016/j.eswa.2014.07.040)
- **Measure:** Accuracy, F-measure
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Ten technical indicators, with and without trend-deterministic preparation; ANN, SVM, random forest and naive Bayes compared.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-17_stock_and_index_direction_india` (not run yet)

#### FIN-18 · Bitcoin next-day price

- **Predict:** Next-day closing price of Bitcoin (regression)
- **Data:** [BTC-USD daily prices (Yahoo Finance)](https://finance.yahoo.com/quote/BTC-USD/history) · about 3,000 days · open download
- **Paper:** Wu et al. (2025). Bitcoin Price Prediction Using Machine Learning and Combinatorial Fusion Analysis. *2025 IEEE Conference on Artificial Intelligence (CAI), 61-68*. [doi:10.1109/cai64502.2025.00017](https://doi.org/10.1109/cai64502.2025.00017)
- **Measure:** MAPE, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Wu et al. (2025). Bitcoin Price Prediction Using Machine Learning and Combinatorial Fusion Analysis. *2025 IEEE Conference on Artificial Intelligence (CAI), 61-68*. [doi:10.1109/cai64502.2025.00017](https://doi.org/10.1109/cai64502.2025.00017)
- **About:** The lab's CFA paper fused several forecasters on Bitcoin prices.
- **Tier:** 1
- **Folder:** `projects/Finance/FIN-18_bitcoin_next_day_price` (not run yet)

#### FIN-19 · Financial news sentiment (Financial PhraseBank)

- **Predict:** Positive, neutral or negative tone of a financial news sentence (multiclass (3))
- **Data:** [Financial PhraseBank](https://huggingface.co/datasets/takala/financial_phrasebank) · 4,846 sentences · open download
- **Paper:** Malo et al. (2013). Good debt or bad debt: Detecting semantic orientations in economic texts. *Journal of the Association for Information Science and Technology 65(4), 782-796*. [doi:10.1002/asi.23062](https://doi.org/10.1002/asi.23062)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Sentences annotated by 16 finance experts, with subsets by level of agreement.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-19_financial_news_sentiment_financial_phras` (not run yet)

#### FIN-20 · Asset-return quintiles: combining the M6 competition's teams

- **Predict:** Which quintile of percentage return each of 100 assets falls in over a month (multiclass (5 return quintiles))
- **Scoring systems:** Each team's five rank probabilities per asset and month are a ready-made probabilistic scoring system; the competition's own benchmark gives every quintile a probability of 0.2.
- **Data:** [M6 competition submissions (team, month, asset, probability of ranks 1-5) and daily prices of the 100 assets](https://github.com/Mcompetitions/M6-methods) · 226 teams, 100 assets (50 S&P 500 stocks, 50 international ETFs), 12 monthly evaluation periods · free; link to confirm
- **Paper:** Makridakis et al. (2025). The M6 forecasting competition: Bridging the gap between forecasting and investment decisions. *International Journal of Forecasting 41(4), 1315-1354*. [arXiv:2310.13357](https://arxiv.org/abs/2310.13357)
- **Measure:** Ranked probability score over the five quintiles (the competition's forecasting measure), and the information ratio for the investment track
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The organisers' readme documents submissions.csv, but the file is not in the repository (HTTP 404 on 2026-12-15); only the paper's analysis files are there. Needs the submissions from the organisers before it can run. Fewer than a quarter of the teams beat the equal-probability benchmark, so the fusion question is sharp.
- **Tier:** 2
- **Folder:** `projects/Finance/FIN-20_asset_return_quintiles_combining_the_m6` (not run yet)

## Biology: Life Sciences

Subdomains: Genomics and gene expression; Proteins and cells; Microbiome; Drug discovery (ADMET, molecules); Ecology and bioacoustics.

Multi-step projects that belong here too: MS-24 (Toxicity assays as a chain (Tox21)), MS-25 (Consensus scoring in virtual screening (DUD-E)), MS-28 (Frogs: family, then genus, then species), MS-33 (Microbiome disease models across studies).

#### BIO-01 · Mouse protein expression (learning in Down syndrome)

- **Predict:** Mouse class (genotype x treatment x behaviour) from 77 protein levels (multiclass (8))
- **Data:** [UCI 342: Mice Protein Expression](https://archive.ics.uci.edu/dataset/342/mice+protein+expression) · 1,080 rows x 80 features · open download
- **Paper:** Higuera et al. (2015). Self-Organizing Feature Maps Identify Proteins Critical to Learning in a Mouse Model of Down Syndrome. *PLOS ONE 10(6), e0129126*. [doi:10.1371/journal.pone.0129126](https://doi.org/10.1371/journal.pone.0129126)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Protein expression in the cortex of control and trisomic mice, with and without memantine and learning stimulation.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-01_mouse_protein_expression_learning_in_dow`](projects/Biology/BIO-01_mouse_protein_expression_learning_in_dow/RESULTS.md) (results written)

#### BIO-02 · Splice-junction gene sequences

- **Predict:** Exon-intron boundary, intron-exon boundary or neither, from a 60-base DNA window (multiclass (3))
- **Data:** [UCI 69: Molecular Biology (Splice-junction Gene Sequences)](https://archive.ics.uci.edu/dataset/69/molecular+biology+splice+junction+gene+sequences) · 3,190 rows x 60 features · open download
- **Reference:** Noordewier M.O., Towell G.G., Shavlik J.W. (1991). Training knowledge-based neural networks to recognize genes in DNA sequences. Advances in Neural Information Processing Systems 3, 530-536.
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 3,190 primate sequences; a classic test for knowledge-based neural networks.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-02_splice_junction_gene_sequences`](projects/Biology/BIO-02_splice_junction_gene_sequences/RESULTS.md) (results written)

#### BIO-03 · Yeast protein localization

- **Predict:** Cellular compartment of a yeast protein from sequence-derived scores (multiclass (10))
- **Data:** [UCI 110: Yeast](https://archive.ics.uci.edu/dataset/110/yeast) · 1,484 rows x 8 features · open download
- **Reference:** Horton P., Nakai K. (1996). A probabilistic classification system for predicting the cellular localization sites of proteins. Proc. ISMB-96, 109-115.
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,484 proteins, eight signal scores, ten very unequal classes.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-03_yeast_protein_localization`](projects/Biology/BIO-03_yeast_protein_localization/RESULTS.md) (results written)

#### BIO-04 · Kingdom from codon usage

- **Predict:** Taxonomic kingdom of an organism from its 64 codon frequencies (multiclass (11))
- **Data:** [UCI 577: Codon usage](https://archive.ics.uci.edu/dataset/577/codon+usage) · 13,028 rows x 69 features · open download
- **Paper:** Khomtchouk (2020). Codon Usage Bias Levels Predict Taxonomic Identity and Genetic Composition. **. [doi:10.1101/2020.10.26.356295](https://doi.org/10.1101/2020.10.26.356295)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Codon usage of 13,028 genomes from the CUTG database.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-04_kingdom_from_codon_usage`](projects/Biology/BIO-04_kingdom_from_codon_usage/RESULTS.md) (results written)

#### BIO-05 · Tumour type from RNA-seq (TCGA pan-cancer)

- **Predict:** Tumour type (BRCA, KIRC, COAD, LUAD, PRAD) from 20,531 gene expression values (multiclass (5))
- **Data:** [UCI 401: gene expression cancer RNA-Seq](https://archive.ics.uci.edu/dataset/401/gene+expression+cancer+rna+seq) · 801 rows x 20531 features · open download
- **Paper:** The Cancer Genome Atlas Research Network et al. (2013). The Cancer Genome Atlas Pan-Cancer analysis project. *Nature Genetics 45(10), 1113-1120*. [doi:10.1038/ng.2764](https://doi.org/10.1038/ng.2764)
- **Measure:** Accuracy, macro F1
- **Paper reports:** Weinstein et al. 2013 describes the Pan-Cancer project, not a classifier
- **About:** A very wide data set (801 samples); the paper describes the TCGA pan-cancer data it comes from.
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-05_tumour_type_from_rna_seq_tcga_pan_cancer` (not run yet)

#### BIO-06 · Leukaemia type (ALL vs AML)

- **Predict:** Acute lymphoblastic vs acute myeloid leukaemia from 7,129 genes (binary)
- **Data:** [Golub leukaemia (golubEsets)](https://bioconductor.org/packages/golubEsets/) · 72 x 7,129 (38 train / 34 test) · open download
- **Paper:** Golub et al. (1999). Molecular Classification of Cancer: Class Discovery and Class Prediction by Gene Expression Monitoring. *Science 286(5439), 531-537*. [doi:10.1126/science.286.5439.531](https://doi.org/10.1126/science.286.5439.531)
- **Measure:** Test-set errors on the official 34 samples
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The first gene-expression class-prediction study; tiny n, huge p.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-06_leukaemia_type_all_vs_aml`](projects/Biology/BIO-06_leukaemia_type_all_vs_aml/RESULTS.md) (results written)

#### BIO-07 · Liver cirrhosis from the gut microbiome

- **Predict:** Cirrhosis vs healthy from species abundances (binary)
- **Data:** [MetAML cirrhosis set](https://github.com/SegataLab/metaml) · 232 x about 500 · open download
- **Paper:** Pasolli et al. (2016). Machine Learning Meta-analysis of Large Metagenomic Datasets: Tools and Biological Insights. *PLOS Computational Biology 12(7), e1004977*. [doi:10.1371/journal.pcbi.1004977](https://doi.org/10.1371/journal.pcbi.1004977)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** One of eight metagenome disease sets in the MetAML meta-analysis (random forest, SVM, lasso, elastic net compared).
- **Tier:** 2
- **Folder:** [`projects/Biology/BIO-07_liver_cirrhosis_from_the_gut_microbiome`](projects/Biology/BIO-07_liver_cirrhosis_from_the_gut_microbiome/RESULTS.md) (results written)

#### BIO-08 · Frog species from call recordings

- **Predict:** Anuran species from 22 MFCC features of a call syllable (multiclass (10))
- **Data:** [UCI 406: Anuran Calls (MFCCs)](https://archive.ics.uci.edu/dataset/406/anuran+calls+mfccs) · 7,195 rows · open download
- **Paper:** Colonna et al. (2016). Recognizing Family, Genus, and Species of Anuran Using a Hierarchical Classification Approach. *Lecture Notes in Computer Science, 198-212*. [doi:10.1007/978-3-319-46307-0_13](https://doi.org/10.1007/978-3-319-46307-0_13)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 7,195 syllables from 60 recordings in Brazil; recordings must not be split across train and test.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-08_frog_species_from_call_recordings`](projects/Biology/BIO-08_frog_species_from_call_recordings/RESULTS.md) (results written)

#### BIO-09 · Forest cover type

- **Predict:** Dominant tree cover of a 30 m cell from cartographic variables (multiclass (7))
- **Data:** [UCI 31: Covertype](https://archive.ics.uci.edu/dataset/31/covertype) · 581,012 rows x 54 features · open download
- **Paper:** Blackard and Dean (1999). Comparative accuracies of artificial neural networks and discriminant analysis in predicting forest cover types from cartographic variables. *Computers and Electronics in Agriculture 24(3), 131-151*. [doi:10.1016/s0168-1699(99)00046-0](https://doi.org/10.1016/s0168-1699(99)00046-0)
- **Measure:** Accuracy (official 15,120 training cells)
- **Paper reports:** Blackard & Dean 1999: neural network 70.58% accuracy, linear discriminant analysis 58.38%, on the 565,892 official test cells
- **About:** 581,012 cells in Colorado wilderness; the paper compares neural networks with discriminant analysis.
- **Tier:** 2
- **Folder:** [`projects/Biology/BIO-09_forest_cover_type`](projects/Biology/BIO-09_forest_cover_type/RESULTS.md) (results written)

#### BIO-10 · ADMET properties of drug candidates (TDC)

- **Predict:** Absorption, distribution, metabolism, excretion and toxicity endpoints from molecular structure (binary and regression (22 endpoints))
- **Data:** [TDC ADMET benchmark group](https://tdcommons.ai/benchmark/admet_group/overview/) · 22 data sets, 475 to 13,130 molecules · open download
- **Paper:** jiang et al. (2023). Enhancing ADMET Property Models Performance through Combinatorial Fusion Analysis.. **. [doi:10.26434/chemrxiv-2023-dh70x](https://doi.org/10.26434/chemrxiv-2023-dh70x)
- **Measure:** Per endpoint as TDC sets it (AUROC, AUPRC, MAE, Spearman)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** jiang et al. (2023). Enhancing ADMET Property Models Performance through Combinatorial Fusion Analysis.. **. [doi:10.26434/chemrxiv-2023-dh70x](https://doi.org/10.26434/chemrxiv-2023-dh70x)
- **About:** The lab applied CFA to these endpoints; molecules need fingerprints or descriptors (RDKit).
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-10_admet_properties_of_drug_candidates_tdc` (not run yet)

#### BIO-11 · Blood-brain barrier penetration (BBBP)

- **Predict:** Whether a compound crosses the blood-brain barrier (binary)
- **Data:** [BBBP (MoleculeNet)](https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/BBBP.csv) · 2,039 molecules · open download
- **Paper:** Martins et al. (2012). A Bayesian Approach to <i>in Silico</i> Blood-Brain Barrier Penetration Modeling. *Journal of Chemical Information and Modeling 52(6), 1686-1697*. [doi:10.1021/ci300124c](https://doi.org/10.1021/ci300124c)
- **Paper:** Wu et al. (2018). MoleculeNet: a benchmark for molecular machine learning. *Chemical Science 9(2), 513-530*. [doi:10.1039/c7sc02664a](https://doi.org/10.1039/c7sc02664a)
- **Measure:** AUC (MoleculeNet scaffold split), accuracy
- **Paper reports:** "The best fitted model produced an overall accuracy of 95%" (Martins et al.)
- **About:** Compounds with penetration labels; MoleculeNet adds a scaffold split that keeps similar molecules together.
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-11_blood_brain_barrier_penetration_bbbp` (not run yet)

#### BIO-12 · BACE-1 inhibitors

- **Predict:** Whether a compound inhibits beta-secretase 1 (pIC50 >= 7) (binary)
- **Data:** [BACE (MoleculeNet)](https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/bace.csv) · 1,513 molecules · open download
- **Paper:** Subramanian et al. (2016). Computational Modeling of β-Secretase 1 (BACE-1) Inhibitors Using Ligand Based Approaches. *Journal of Chemical Information and Modeling 56(10), 1936-1949*. [doi:10.1021/acs.jcim.6b00290](https://doi.org/10.1021/acs.jcim.6b00290)
- **Measure:** AUC, accuracy
- **Paper reports:** "The machine-learning methods investigated herein performed well in both the qualitative classification (~70% accuracy) and quantitative IC50 predictions (RMSE ~ 1 log)."
- **About:** An Alzheimer's drug target; classification and regression versions exist.
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-12_bace_1_inhibitors` (not run yet)

#### BIO-13 · Protein fitness from many zero-shot predictors (ProteinGym DMS)

- **Predict:** Measured fitness of each protein variant in a deep mutational scan (regression)
- **Scoring systems:** About 80 published predictors that learned from different information: multiple sequence alignments (EVE, GEMME), protein language models (ESM, Tranception), structures (ProteinMPNN, ESM-IF) and hybrids. The scores are ready-made.
- **Data:** [ProteinGym v1.3: DMS substitutions and zero-shot model scores](https://github.com/OATML-Markslab/ProteinGym) · 217 assays, about 2.7 million variants; model scores 1.9 GB zipped · open download
- **Paper:** Notin et al. (2023). ProteinGym: Large-Scale Benchmarks for Protein Design and Fitness Prediction. *openRxiv*. [doi:10.1101/2023.12.07.570727](https://doi.org/10.1101/2023.12.07.570727)
- **Measure:** Spearman correlation per assay, averaged over assays (the leaderboard's measure)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Two designs: fuse within an assay (80/20 split of its variants), or choose the fusion on some assays and test on others (a new protein without labels).
- **Tier:** 2
- **Folder:** [`projects/Biology/BIO-13_protein_fitness_from_many_zero_shot_pred`](projects/Biology/BIO-13_protein_fitness_from_many_zero_shot_pred/RESULTS.md) (results written)

#### BIO-14 · Clinical variant pathogenicity from zero-shot predictors (ProteinGym clinical)

- **Predict:** Whether a human missense variant is pathogenic or benign (ClinVar labels) (binary)
- **Scoring systems:** The same kinds of predictors as BIO-13 (alignments, language models, structures), scored on ClinVar variants.
- **Data:** [ProteinGym v1.3: clinical substitutions and zero-shot model scores](https://github.com/OATML-Markslab/ProteinGym) · Model scores 13 MB zipped, labels 3.4 MB · open download
- **Paper:** Notin et al. (2023). ProteinGym: Large-Scale Benchmarks for Protein Design and Fitness Prediction. *openRxiv*. [doi:10.1101/2023.12.07.570727](https://doi.org/10.1101/2023.12.07.570727)
- **Measure:** AUC, as on the clinical leaderboard
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A small download; the same predictors judged on expert labels instead of lab assays.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-14_clinical_variant_pathogenicity_from_zero`](projects/Biology/BIO-14_clinical_variant_pathogenicity_from_zero/RESULTS.md) (results written)

#### BIO-15 · Multi-omics classification, one view per omics type (ROSMAP, BRCA)

- **Predict:** Alzheimer's disease or normal (ROSMAP); breast cancer PAM50 subtype (BRCA) (binary and multiclass)
- **Scoring systems:** One model per omics type: mRNA expression, DNA methylation and microRNA expression. Different measurements of the same people.
- **Data:** [MOGONET's preprocessed data (ROSMAP, BRCA)](https://github.com/txWang/MOGONET) · A few hundred people per data set; three omics types; the paper's own train/test split · open download
- **Paper:** Wang et al. (2021). MOGONET integrates multi-omics data using graph convolutional networks allowing patient classification and biomarker identification. *Nature Communications 12(1)*. [doi:10.1038/s41467-021-23774-w](https://doi.org/10.1038/s41467-021-23774-w)
- **Measure:** ROSMAP: accuracy, F1, AUC; BRCA: accuracy, weighted F1, macro F1
- **Paper reports:** Tables 2 and 4: MOGONET accuracy 0.815 (ROSMAP) and 0.829 (BRCA); XGBoost on all omics together 0.760 (ROSMAP).
- **About:** The paper's baselines include models on all omics together, so the gain from keeping the views apart can be read directly.
- **Tier:** 1
- **Folder:** `projects/Biology/BIO-15_multi_omics_classification_one_view_per` (not run yet)

#### BIO-16 · Plant species from three leaf descriptors (100 species)

- **Predict:** Which of 100 plant species a leaf comes from (multiclass)
- **Scoring systems:** One model per descriptor: leaf shape (contour), margin (edge detail) and texture (interior). The paper itself fuses the three probabilistically.
- **Data:** [UCI 241: One-hundred plant species leaves data set](https://archive.ics.uci.edu/dataset/241/one+hundred+plant+species+leaves+data+set) · 1,600 leaves (16 per species); shape, margin and texture, 64 values each · open download
- **Paper:** Mallah et al. (2013). Plant Leaf Classification using Probabilistic Integration of Shape, Texture and Margin Features. *Computer Graphics and Imaging / 798: Signal Processing, Pattern Recognition and Applications*. [doi:10.2316/P.2013.798-098](https://doi.org/10.2316/P.2013.798-098)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A small fusion benchmark by design: 16 leaves per class, three weak and different views.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-16_plant_species_from_three_leaf_descriptor`](projects/Biology/BIO-16_plant_species_from_three_leaf_descriptor/RESULTS.md) (results written)

#### BIO-17 · Protein model accuracy from many quality-assessment predictors (CASP14)

- **Predict:** Global accuracy (GDT_TS or LDDT) of each predicted 3D model of a CASP14 target (regression)
- **Scoring systems:** Dozens of accuracy-estimation methods built differently: single-model scorers, deep networks, and consensus methods that compare a target's models with each other. Ready-made scores of the same server models.
- **Data:** [CASP14 accuracy-estimation (EMA) predictions and official results](https://predictioncenter.org/download_area/CASP14/) · Stage 1 predictions 98 MB (one archive), stage 2 one archive per target; result tables 5 MB · open download
- **Paper:** Kwon et al. (2021). Assessment of protein model structure accuracy estimation in
                    <scp>CASP14</scp>
                    : Old and new challenges. *Proteins: Structure, Function, and Bioinformatics 89(12), 1940-1948*. [doi:10.1002/prot.26192](https://doi.org/10.1002/prot.26192)
- **Measure:** Per target: correlation of predicted and observed accuracy, and the loss from picking the top-scored model, as in the assessment
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Each target's models must be put in order, so rank fusion is natural; choices on some targets, tested on others.
- **Tier:** 2
- **Folder:** [`projects/Biology/BIO-17_protein_model_accuracy_from_many_quality`](projects/Biology/BIO-17_protein_model_accuracy_from_many_quality/RESULTS.md) (results written)

#### BIO-18 · Gene regulatory networks from 35 inference methods (DREAM5)

- **Predict:** Whether a transcription factor regulates a gene (known interactions), in E. coli and in an in silico network (binary)
- **Scoring systems:** 35 inference methods built on different principles (regression, mutual information, correlation, Bayesian networks, meta-methods), each ranking every possible regulator-gene edge.
- **Data:** [DREAM5 network inference challenge: expression data, gold standards and every method's ranked edge list](https://www.synapse.org/#!Synapse:syn2787209) · free account needed
- **Paper:** Marbach et al. (2012). Wisdom of crowds for robust gene network inference. *Nature Methods 9(8), 796-804*. [doi:10.1038/nmeth.2016](https://doi.org/10.1038/nmeth.2016)
- **Measure:** AUPR and AUROC of the ranked edge list, as in the challenge
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper's community network, an average of the methods' ranks, was the most robust; CFA adds selection and weights to that rank fusion.
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-18_gene_regulatory_networks_from_35_inferen` (not run yet)

#### BIO-19 · Protein-ligand binding affinity from 17 published scoring models (CASF-2016)

- **Predict:** Measured binding constant (pK) of a protein-ligand complex (regression)
- **Scoring systems:** The 17 structure-based models of the audit that could be re-run (AEScore, ConBAP, DEAttentionDTA, delta_LinF9_XGB, Dynaformer, egGNN, EGNA, EHIGN-PLA, ET-Score, GIGN, HAC-Net, IGModel, OnionNet-2, PIGNet2, SFCNN, saCNN, TopoFormer); their predicted pK per complex are the scoring systems.
- **Data:** [Per-complex predictions of 17 published models on the CASF-2016 core set, released by a reproducibility audit (CC0)](https://github.com/WoldringLabMSU/PLBAP_Reproducibility) · 285 complexes x 17 models (4,842 predictions), with each model's published and re-run correlation · open download
- **Paper:** Su et al. (2018). Comparative Assessment of Scoring Functions: The CASF-2016 Update. *Journal of Chemical Information and Modeling 59(2), 895-913*. [doi:10.1021/acs.jcim.8b00545](https://doi.org/10.1021/acs.jcim.8b00545)
- **Measure:** Pearson correlation of predicted and measured affinity (CASF's scoring power), as every one of these papers reports; ours: the same, and RMSE in pK units
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Combinatorial fusion's home ground in chemistry: Yang, Chen, Shen, Kristal and Hsu (2005) fused docking scoring functions and set the lab's two conditions for when fusion helps. The PDBbind site that holds the classic 25 scoring functions answers scripts with HTTP 403, but a 2026 audit (Eaves, Needs and Woldring, Michigan State) re-ran 17 published pipelines on the same 285 complexes and released every per-complex prediction under CC0, together with each model's published correlation.
- **Tier:** 1
- **Folder:** [`projects/Biology/BIO-19_protein_ligand_binding_affinity_from_17`](projects/Biology/BIO-19_protein_ligand_binding_affinity_from_17/RESULTS.md) (results written)

#### BIO-20 · Protein model quality from the CAMEO quality-estimation servers

- **Predict:** Observed accuracy (lDDT) of each predicted 3D model of a weekly CAMEO target (regression (per target))
- **Scoring systems:** Each public QE server is a ready-made scoring system for the same models of the same target; the measure and the scales are taken inside each target, as in BIO-17.
- **Data:** [CAMEO continuous evaluation: public per-target predictions and reference scores of the quality-estimation (QE) servers](https://www.cameo3d.org/) · About 20 targets a week, several years of history; tens of QE servers (those whose authors made their results public) · free; link to confirm
- **Paper:** Haas et al. (2017). Continuous Automated Model EvaluatiOn (CAMEO) complementing the critical assessment of structure prediction in CASP12. *Proteins: Structure, Function, and Bioinformatics 86(S1), 387-398*. [doi:10.1002/prot.25431](https://doi.org/10.1002/prot.25431)
- **Measure:** Per-target correlation of predicted and observed accuracy, and the loss from choosing the top-scored model, as CAMEO reports them
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The continuous version of BIO-17 (CASP14), with years of weekly targets instead of one round. Whether a bulk download of the per-target scores exists was not confirmed; the site documents 'all scores per target' pages.
- **Tier:** 2
- **Folder:** `projects/Biology/BIO-20_protein_model_quality_from_the_cameo_qua` (not run yet)

#### BIO-21 · Protein model accuracy from the CASP16 accuracy estimators

- **Predict:** Observed accuracy of each predicted 3D model of a CASP16 target (regression)
- **Scoring systems:** The CASP16 accuracy estimators: single-model scorers, deep networks, the predictors' own pLDDT, and consensus methods that compare a target's models with each other. CASP16 brought back the global and local accuracy modes (QMODE1 and QMODE2) that CASP15 had narrowed to complexes, and added QMODE3 (pick the best five of thousands).
- **Data:** [CASP16 accuracy-estimation (EMA) predictions and the official result tables](https://predictioncenter.org/download_area/CASP16/) · 118 QA prediction archives (one or two per target); result tables in the same area · open download
- **Paper:** Anon. (2025). Highlights of Model Quality Assessment in
                    <scp>CASP16</scp>. **. [doi:10.1002/prot.70035](https://doi.org/10.1002/prot.70035)
- **Measure:** Per target: correlation of predicted and observed accuracy, and the loss from picking the top-scored model, as in the assessment
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A second round for the design BIO-17 used on CASP14, with more targets and newer methods, and the chance to see whether a fusion built on one round's choices carries to the next. The same code reads it: one archive per target, scores per model, and the official tables for the observed accuracy.
- **Tier:** 2
- **Folder:** [`projects/Biology/BIO-21_protein_model_accuracy_from_the_casp16_a`](projects/Biology/BIO-21_protein_model_accuracy_from_the_casp16_a/RESULTS.md) (results written)

#### BIO-22 · Protein function from the CAFA predictors

- **Predict:** Whether a protein has a given Gene Ontology term (classification)
- **Scoring systems:** Each participating group's method scores every protein-term pair it chooses to predict: sequence similarity, machine learning on features, network propagation and text mining, all on the same proteins.
- **Data:** [The predictions submitted to the Critical Assessment of Function Annotation (CAFA2, CAFA3)](https://www.biofunctionprediction.org/) · 126 methods from 56 groups in CAFA2; a score per protein and GO term · free; link to confirm
- **Paper:** Anon. (2019). The CAFA challenge reports improved protein function prediction and new functional annotations for hundreds of genes through experimental screens. **. [doi:10.1186/s13059-019-1835-8](https://doi.org/10.1186/s13059-019-1835-8)
- **Measure:** Fmax and the semantic distance Smin over the ontology, as the challenge reports
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The natural successor to BIO-13 and BIO-14 in the same domain, and the challenge papers report per-method numbers to compare against. Checked 2026-12-16: the assessment papers are open, but no bulk download of the participants' submitted prediction files was found; the community site is the place to ask. Unlike ProteinGym, the predictions are sparse (each method predicts the pairs it wants), so every system scoring every item would have to be arranged first.
- **Tier:** 3
- **Folder:** `projects/Biology/BIO-22_protein_function_from_the_cafa_predictor` (not run yet)

#### BIO-23 · Single-cell tasks from many published methods (Open Problems)

- **Predict:** Each task's own target (batch integration, label projection, denoising, perturbation response) (regression)
- **Scoring systems:** Every published method entered for a task, run by the platform on the same data sets, so each produces a comparable output per cell or per gene.
- **Data:** [Open Problems in Single-Cell Analysis: the stored output of every method on every data set](https://openproblems.bio/) · Around 170 methods over 12 tasks and 81 data sets · free; link to confirm
- **Paper:** Anon. (2024). Defining and benchmarking open problems in single-cell analysis. **. [doi:10.21203/rs.3.rs-4181617/v1](https://doi.org/10.21203/rs.3.rs-4181617/v1)
- **Measure:** Each task's own metrics, as the platform reports them
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Checked 2026-12-16: the platform publishes the scores of every method on every data set and metric, which is the leaderboard, not the per-cell outputs; whether the method outputs themselves are kept in its cloud storage is not stated on the site. If they are, this is one problem per task with dozens of systems.
- **Tier:** 3
- **Folder:** `projects/Biology/BIO-23_single_cell_tasks_from_many_published_me` (not run yet)

## Biology: Healthcare

Subdomains: Diagnosis from clinical data; Prognosis and survival; Hospital outcomes; Physiological signals (ECG, EEG, heart sounds); Medical imaging; Maternal and child health; Epidemic forecasting.

Multi-step projects that belong here too: MS-01 (Critical-illness survival: classifier scores into a Cox model (SUPPORT2)), MS-02 (Heart disease across four hospitals), MS-03 (Paediatric appendicitis: diagnosis, then management, then severity), MS-04 (Myocardial-infarction complications over the first three days), MS-29 (HIV treatment effect (ACTG 175)), MS-32 (Sleep staging: epochs, then the night).

#### MED-01 · Heart-failure survival

- **Predict:** Death during follow-up from 12 clinical features (binary)
- **Data:** [UCI 519: Heart Failure Clinical Records](https://archive.ics.uci.edu/dataset/519/heart+failure+clinical+records) · 299 rows x 12 features · open download
- **Paper:** Chicco and Jurman (2020). Machine learning can predict survival of patients with heart failure from serum creatinine and ejection fraction alone. *BMC Medical Informatics and Decision Making 20(1)*. [doi:10.1186/s12911-020-1023-5](https://doi.org/10.1186/s12911-020-1023-5)
- **Measure:** MCC, ROC AUC, F1 (the paper reports all)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 299 heart-failure patients in Pakistan (2015); the paper compares many classifiers and a two-feature model.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-01_heart_failure_survival`](projects/Biology/MED-01_heart_failure_survival/RESULTS.md) (results written)

#### MED-02 · Breast-cancer diagnosis (Wisconsin, WDBC)

- **Predict:** Malignant vs benign from 30 nuclear features of a fine-needle aspirate (binary)
- **Data:** [UCI 17: Breast Cancer Wisconsin (Diagnostic)](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic) · 569 rows x 30 features · open download
- **Paper:** Street et al. (1993). &lt;title&gt;Nuclear feature extraction for breast tumor diagnosis&lt;/title&gt;. *SPIE Proceedings 1905, 861-870*. [doi:10.1117/12.148698](https://doi.org/10.1117/12.148698)
- **Measure:** Accuracy, AUC
- **Paper reports:** "Ten-fold cross-validation accuracy of 97% was achieved using a single separating plane on three of the thirty features"
- **About:** 569 aspirates; near the ceiling, so it mainly checks that CFA does no harm.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-02_breast_cancer_diagnosis_wisconsin_wdbc`](projects/Biology/MED-02_breast_cancer_diagnosis_wisconsin_wdbc/RESULTS.md) (results written)

#### MED-03 · Heart disease (Statlog)

- **Predict:** Presence of heart disease from 13 clinical features (binary)
- **Data:** [UCI 145: Statlog (Heart)](https://archive.ics.uci.edu/dataset/145/statlog+heart) · 270 rows x 13 features · open download
- **Paper:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **Reference:** Michie D., Spiegelhalter D.J., Taylor C.C. (eds.) (1994). Machine Learning, Neural and Statistical Classification. Ellis Horwood (the Statlog project).
- **Measure:** AUC (as in Xu et al.)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **About:** 270 patients; one of the four benchmarks of the diversity-aware selection paper this project copies.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-03_heart_disease_statlog`](projects/Biology/MED-03_heart_disease_statlog/RESULTS.md) (results written)

#### MED-04 · Diabetes onset (Pima Indians)

- **Predict:** Diabetes within five years from eight clinical measurements (binary)
- **Data:** [OpenML 37](https://www.openml.org/d/37) · open download
- **Paper:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **Reference:** Smith J.W., Everhart J.E., Dickson W.C., Knowler W.C., Johannes R.S. (1988). Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. Proc. Annu. Symp. Comput. Appl. Med. Care, 261-265.
- **Measure:** Accuracy (as in Xu et al.)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **About:** 768 Pima women; zeros stand for missing values in several columns.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-04_diabetes_onset_pima_indians`](projects/Biology/MED-04_diabetes_onset_pima_indians/RESULTS.md) (results written)

#### MED-05 · Diabetes from a health survey (BRFSS)

- **Predict:** Diabetes or prediabetes from 21 survey answers (binary)
- **Data:** [UCI 891: CDC Diabetes Health Indicators](https://archive.ics.uci.edu/dataset/891/cdc+diabetes+health+indicators) · 253,680 rows x 21 features · open download
- **Paper:** Xie et al. (2019). Building Risk Prediction Models for Type 2 Diabetes Using Machine Learning Techniques. *Preventing Chronic Disease 16*. [doi:10.5888/pcd16.190109](https://doi.org/10.5888/pcd16.190109)
- **Measure:** AUC
- **Paper reports:** "All predictive models for type 2 diabetes achieved a high area under the curve (AUC), ranging from 0.7182 to 0.7949." (BRFSS 2014; our file is BRFSS 2015)
- **About:** 253,680 CDC telephone-survey answers; the comparison with Xie et al. is approximate because the survey year differs.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-05_diabetes_from_a_health_survey_brfss`](projects/Biology/MED-05_diabetes_from_a_health_survey_brfss/RESULTS.md) (results written)

#### MED-06 · Early readmission of diabetic patients

- **Predict:** Readmission within 30 days (binary)
- **Data:** [UCI 296: Diabetes 130-US Hospitals for Years 1999-2008](https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008) · 101,766 rows x 47 features · open download
- **Paper:** Strack et al. (2014). Impact of HbA1c Measurement on Hospital Readmission Rates: Analysis of 70,000 Clinical Database Patient Records. *BioMed Research International 2014, 1-11*. [doi:10.1155/2014/781670](https://doi.org/10.1155/2014/781670)
- **Measure:** AUC (the paper reports odds ratios, so ours is the first predictive number)
- **Paper reports:** Strack et al. 2014 report odds ratios from a multinomial logistic model, not a predictive measure
- **About:** 101,766 encounters from 130 US hospitals, 1999-2008.
- **Tier:** 2
- **Folder:** [`projects/Biology/MED-06_early_readmission_of_diabetic_patients`](projects/Biology/MED-06_early_readmission_of_diabetic_patients/RESULTS.md) (results written)

#### MED-07 · Sepsis survival from three features

- **Predict:** Survival of a sepsis admission from age, sex and episode number (binary)
- **Data:** [UCI 827: Sepsis Survival Minimal Clinical Records](https://archive.ics.uci.edu/dataset/827/sepsis+survival+minimal+clinical+records) · 110,341 rows x 3 features · open download
- **Paper:** Chicco and Jurman (2020). Survival prediction of patients with sepsis from age, sex, and septic episode number alone. *Scientific Reports 10(1)*. [doi:10.1038/s41598-020-73558-3](https://doi.org/10.1038/s41598-020-73558-3)
- **Measure:** PR AUC, ROC AUC, MCC
- **Paper reports:** "obtained high prediction scores both on this complete dataset (top precision-recall area under the curve PR AUC = 0.966)"
- **About:** 110,204 Norwegian admissions; only three inputs, so the models cannot differ much (a test of the knee).
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-07_sepsis_survival_from_three_features`](projects/Biology/MED-07_sepsis_survival_from_three_features/RESULTS.md) (results written)

#### MED-08 · Thyroid-cancer recurrence

- **Predict:** Recurrence of well-differentiated thyroid cancer (binary)
- **Data:** [UCI 915: Differentiated Thyroid Cancer Recurrence](https://archive.ics.uci.edu/dataset/915/differentiated+thyroid+cancer+recurrence) · 383 rows x 16 features · open download
- **Paper:** Borzooei et al. (2023). Machine learning for risk stratification of thyroid cancer patients: a 15-year cohort study. *European Archives of Oto-Rhino-Laryngology 281(4), 2095-2104*. [doi:10.1007/s00405-023-08299-w](https://doi.org/10.1007/s00405-023-08299-w)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 383 patients followed for at least 10 years; 16 clinicopathologic features.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-08_thyroid_cancer_recurrence`](projects/Biology/MED-08_thyroid_cancer_recurrence/RESULTS.md) (results written)

#### MED-09 · Paediatric appendicitis diagnosis

- **Predict:** Appendicitis vs not, from clinical, laboratory and ultrasound findings (binary)
- **Data:** [UCI 938: Regensburg Pediatric Appendicitis](https://archive.ics.uci.edu/dataset/938/regensburg+pediatric+appendicitis) · 782 rows x 53 features · open download
- **Paper:** Marcinkevičs et al. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. *Medical Image Analysis 91, 103042*. [doi:10.1016/j.media.2023.103042](https://doi.org/10.1016/j.media.2023.103042)
- **Measure:** AUROC, AUPR
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 782 children in Regensburg; the tabular part only (the paper also uses the ultrasound images).
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-09_paediatric_appendicitis_diagnosis`](projects/Biology/MED-09_paediatric_appendicitis_diagnosis/RESULTS.md) (results written)

#### MED-10 · Glioma grade (LGG vs GBM)

- **Predict:** Lower-grade glioma vs glioblastoma from 3 clinical and 20 mutation features (binary)
- **Data:** [UCI 759: Glioma Grading Clinical and Mutation Features](https://archive.ics.uci.edu/dataset/759/glioma+grading+clinical+and+mutation+features+dataset) · 839 rows x 23 features · open download
- **Paper:** Tasci et al. (2022). Hierarchical Voting-Based Feature Selection and Ensemble Learning Model Scheme for Glioma Grading with Clinical and Molecular Characteristics. *International Journal of Molecular Sciences 23(22), 14155*. [doi:10.3390/ijms232214155](https://doi.org/10.3390/ijms232214155)
- **Measure:** Accuracy
- **Paper reports:** "the proposed method achieves 87.606% and 79.668% accuracy rates on TCGA and CGGA datasets, respectively"
- **About:** 839 TCGA patients; the paper itself uses a voting ensemble.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-10_glioma_grade_lgg_vs_gbm`](projects/Biology/MED-10_glioma_grade_lgg_vs_gbm/RESULTS.md) (results written)

#### MED-11 · Hepatitis C stage from blood tests

- **Predict:** Blood donor, suspect donor, hepatitis, fibrosis or cirrhosis (multiclass (5))
- **Data:** [UCI 571: HCV data](https://archive.ics.uci.edu/dataset/571/hcv+data) · 615 rows x 12 features · open download
- **Paper:** Hoffmann et al. (2018). Using machine learning techniques to generate laboratory diagnostic pathways—a case study. *Journal of Laboratory and Precision Medicine 3, 58-58*. [doi:10.21037/jlpm.2018.06.01](https://doi.org/10.21037/jlpm.2018.06.01)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 615 patients with 10 laboratory values; the paper builds diagnostic decision trees.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-11_hepatitis_c_stage_from_blood_tests`](projects/Biology/MED-11_hepatitis_c_stage_from_blood_tests/RESULTS.md) (results written)

#### MED-12 · Cervical-cancer biopsy result

- **Predict:** Positive biopsy from risk factors and history (binary)
- **Data:** [UCI 383: Cervical Cancer (Risk Factors)](https://archive.ics.uci.edu/dataset/383/cervical+cancer+risk+factors) · 858 rows x 36 features · open download
- **Paper:** Fernandes et al. (2017). Transfer Learning with Partial Observability Applied to Cervical Cancer Screening. *Lecture Notes in Computer Science, 243-250*. [doi:10.1007/978-3-319-58838-4_27](https://doi.org/10.1007/978-3-319-58838-4_27)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 858 women in Caracas with many missing answers; the paper uses transfer learning with partial observability.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-12_cervical_cancer_biopsy_result`](projects/Biology/MED-12_cervical_cancer_biopsy_result/RESULTS.md) (results written)

#### MED-13 · Fetal state from cardiotocograms

- **Predict:** Normal, suspect or pathological fetal state (multiclass (3))
- **Data:** [UCI 193: Cardiotocography](https://archive.ics.uci.edu/dataset/193/cardiotocography) · 2,126 rows x 21 features · open download
- **Paper:** Ayres-de-Campos et al. (2000). Sisporto 2.0: A program for automated analysis of cardiotocograms. *The Journal of Maternal-Fetal Medicine 9(5), 311-318*. [doi:10.1002/1520-6661(200009/10)9:5<311::aid-mfm12>3.0.co;2-9](https://doi.org/10.1002/1520-6661(200009/10)9:5<311::aid-mfm12>3.0.co;2-9)
- **Measure:** Accuracy, macro F1
- **Paper reports:** "a sensitivity of 100% and a specificity of 99% were obtained in prediction of poor neonatal outcome" (preliminary study, n = 85)
- **About:** 2,126 CTG recordings measured by the SisPorto program and labelled by obstetricians.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-13_fetal_state_from_cardiotocograms`](projects/Biology/MED-13_fetal_state_from_cardiotocograms/RESULTS.md) (results written)

#### MED-14 · Maternal health risk

- **Predict:** Low, mid or high pregnancy risk from six vital signs (multiclass (3))
- **Data:** [UCI 863: Maternal Health Risk](https://archive.ics.uci.edu/dataset/863/maternal+health+risk) · 1,013 rows x 6 features · open download
- **Paper:** Ahmed et al. (2020). Review and Analysis of Risk Factor of Maternal Health in Remote Area Using the Internet of Things (IoT). *Lecture Notes in Electrical Engineering, 357-365*. [doi:10.1007/978-981-15-2317-5_30](https://doi.org/10.1007/978-981-15-2317-5_30)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,013 records from rural Bangladesh collected with an IoT monitoring system.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-14_maternal_health_risk`](projects/Biology/MED-14_maternal_health_risk/RESULTS.md) (results written)

#### MED-15 · Parkinson's disease from the voice

- **Predict:** Parkinson's vs healthy from 22 voice measures (binary)
- **Data:** [UCI 174: Parkinsons](https://archive.ics.uci.edu/dataset/174/parkinsons) · 197 rows x 22 features · open download
- **Paper:** Little et al. (2007). Exploiting Nonlinear Recurrence and Fractal Scaling Properties for Voice Disorder Detection. *BioMedical Engineering OnLine 6(1), 23*. [doi:10.1186/1475-925x-6-23](https://doi.org/10.1186/1475-925x-6-23)
- **Measure:** Accuracy (subjects kept whole in each split)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 195 recordings of 31 people; several recordings per person, so splits must be by person.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-15_parkinson_s_disease_from_the_voice`](projects/Biology/MED-15_parkinson_s_disease_from_the_voice/RESULTS.md) (results written)

#### MED-16 · Parkinson's severity by telemonitoring

- **Predict:** Total UPDRS score from home voice recordings (regression)
- **Data:** [UCI 189: Parkinsons Telemonitoring](https://archive.ics.uci.edu/dataset/189/parkinsons+telemonitoring) · 5,875 rows x 19 features · open download
- **Paper:** Tsanas et al. (2010). Accurate Telemonitoring of Parkinson's Disease Progression by Noninvasive Speech Tests. *IEEE Transactions on Biomedical Engineering 57(4), 884-893*. [doi:10.1109/tbme.2009.2036000](https://doi.org/10.1109/tbme.2009.2036000)
- **Measure:** MAE (split by person)
- **Paper reports:** "replication of UPDRS assessment with clinically useful accuracy (about 7.5 UPDRS points difference from the clinicians' estimates)"
- **About:** 5,875 recordings of 42 early-stage patients over six months.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-16_parkinson_s_severity_by_telemonitoring`](projects/Biology/MED-16_parkinson_s_severity_by_telemonitoring/RESULTS.md) (results written)

#### MED-17 · One-year survival after lung surgery

- **Predict:** Death within one year after lung-cancer surgery (binary)
- **Data:** [UCI 277: Thoracic Surgery Data](https://archive.ics.uci.edu/dataset/277/thoracic+surgery+data) · 470 rows x 16 features · open download
- **Paper:** Zięba et al. (2014). Boosted SVM for extracting rules from imbalanced data in application to prediction of the post-operative life expectancy in the lung cancer patients. *Applied Soft Computing 14, 99-108*. [doi:10.1016/j.asoc.2013.07.016](https://doi.org/10.1016/j.asoc.2013.07.016)
- **Measure:** G-mean, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 470 Polish patients, 15% deaths; the paper designs a boosted SVM for imbalance.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-17_one_year_survival_after_lung_surgery`](projects/Biology/MED-17_one_year_survival_after_lung_surgery/RESULTS.md) (results written)

#### MED-18 · Diabetic retinopathy screening (Debrecen)

- **Predict:** Signs of diabetic retinopathy from 19 features extracted from fundus images (binary)
- **Data:** [UCI 329: Diabetic Retinopathy Debrecen](https://archive.ics.uci.edu/dataset/329/diabetic+retinopathy+debrecen) · 1,151 rows x 19 features · open download
- **Paper:** Antal and Hajdu (2014). An ensemble-based system for automatic screening of diabetic retinopathy. *Knowledge-Based Systems 60, 20-27*. [doi:10.1016/j.knosys.2013.12.023](https://doi.org/10.1016/j.knosys.2013.12.023)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,151 Messidor images; the paper is itself an ensemble, which makes it a direct rival to CFA.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-18_diabetic_retinopathy_screening_debrecen`](projects/Biology/MED-18_diabetic_retinopathy_screening_debrecen/RESULTS.md) (results written)

#### MED-19 · Mammographic mass malignancy

- **Predict:** Malignant vs benign from BI-RADS, age and mass shape, margin, density (binary)
- **Data:** [UCI 161: Mammographic Mass](https://archive.ics.uci.edu/dataset/161/mammographic+mass) · 961 rows x 5 features · open download
- **Paper:** Elter et al. (2007). The prediction of breast cancer biopsy outcomes using two CAD approaches that both emphasize an intelligible decision process. *Medical Physics 34(11), 4164-4172*. [doi:10.1118/1.2786864](https://doi.org/10.1118/1.2786864)
- **Measure:** AUC
- **Paper reports:** "the CRB approach ... resulted in an area under the ROC curve of A(z) = 0.89 +/- 0.01, the decision-tree approach in A(z) = 0.87" (on 2,100 DDSM masses)
- **About:** 961 masses; the paper compares case-based reasoning, decision trees and neural networks.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-19_mammographic_mass_malignancy`](projects/Biology/MED-19_mammographic_mass_malignancy/RESULTS.md) (results written)

#### MED-20 · Breast cancer from routine blood tests (Coimbra)

- **Predict:** Breast cancer vs healthy from age, BMI, glucose, insulin, resistin and other markers (binary)
- **Data:** [UCI 451: Breast Cancer Coimbra](https://archive.ics.uci.edu/dataset/451/breast+cancer+coimbra) · 116 rows x 9 features · open download
- **Paper:** Patrício et al. (2018). Using Resistin, glucose, age and BMI to predict the presence of breast cancer. *BMC Cancer 18(1)*. [doi:10.1186/s12885-017-3877-1](https://doi.org/10.1186/s12885-017-3877-1)
- **Measure:** AUC, sensitivity, specificity
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 116 women; a small set where variance is large.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-20_breast_cancer_from_routine_blood_tests_c`](projects/Biology/MED-20_breast_cancer_from_routine_blood_tests_c/RESULTS.md) (results written)

#### MED-21 · Alzheimer's disease from handwriting (DARWIN)

- **Predict:** Alzheimer's patient vs healthy from 450 handwriting features of 25 tasks (binary)
- **Data:** [UCI 732: DARWIN](https://archive.ics.uci.edu/dataset/732/darwin) · 174 rows x 451 features · open download
- **Paper:** Cilia et al. (2022). Diagnosing Alzheimer’s disease from on-line handwriting: A novel dataset and performance benchmarking. *Engineering Applications of Artificial Intelligence 111, 104822*. [doi:10.1016/j.engappai.2022.104822](https://doi.org/10.1016/j.engappai.2022.104822)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 174 people; more features than people.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-21_alzheimer_s_disease_from_handwriting_dar`](projects/Biology/MED-21_alzheimer_s_disease_from_handwriting_dar/RESULTS.md) (results written)

#### MED-22 · Erythemato-squamous skin disease

- **Predict:** Which of six skin diseases from clinical and histopathological findings (multiclass (6))
- **Data:** [UCI 33: Dermatology](https://archive.ics.uci.edu/dataset/33/dermatology) · 366 rows x 34 features · open download
- **Paper:** Güvenir et al. (1998). Learning differential diagnosis of erythemato-squamous diseases using voting feature intervals. *Artificial Intelligence in Medicine 13(3), 147-165*. [doi:10.1016/s0933-3657(98)00028-1](https://doi.org/10.1016/s0933-3657(98)00028-1)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 366 patients; the paper uses voting feature intervals.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-22_erythemato_squamous_skin_disease`](projects/Biology/MED-22_erythemato_squamous_skin_disease/RESULTS.md) (results written)

#### MED-23 · Cardiac arrhythmia

- **Predict:** Normal vs arrhythmia (and arrhythmia type) from 279 ECG and clinical features (binary (and 13-class))
- **Data:** [UCI 5: Arrhythmia](https://archive.ics.uci.edu/dataset/5/arrhythmia) · 452 rows x 279 features · open download
- **Paper:** Guvenir et al. (None). A supervised machine learning algorithm for arrhythmia analysis. *Computers in Cardiology 1997, 433-436*. [doi:10.1109/cic.1997.647926](https://doi.org/10.1109/cic.1997.647926)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 452 patients and 279 features; many rare classes.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-23_cardiac_arrhythmia`](projects/Biology/MED-23_cardiac_arrhythmia/RESULTS.md) (results written)

#### MED-24 · Liver-cancer (HCC) survival

- **Predict:** Alive at one year after diagnosis of hepatocellular carcinoma (binary)
- **Data:** [UCI 423: HCC Survival](https://archive.ics.uci.edu/dataset/423/hcc+survival) · 165 rows · open download
- **Paper:** Santos et al. (2015). A new cluster-based oversampling method for improving survival prediction of hepatocellular carcinoma patients. *Journal of Biomedical Informatics 58, 49-59*. [doi:10.1016/j.jbi.2015.09.012](https://doi.org/10.1016/j.jbi.2015.09.012)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 165 patients from a Portuguese hospital with many missing values.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-24_liver_cancer_hcc_survival`](projects/Biology/MED-24_liver_cancer_hcc_survival/RESULTS.md) (results written)

#### MED-25 · Children's bone-marrow transplant survival

- **Predict:** Survival status after a stem-cell transplant (binary)
- **Data:** [UCI 565: Bone marrow transplant: children](https://archive.ics.uci.edu/dataset/565/bone+marrow+transplant+children) · 187 rows x 36 features · open download
- **Paper:** Sikora et al. (2019). GuideR: A guided separate-and-conquer rule learning in classification, regression, and survival settings. *Knowledge-Based Systems 173, 1-14*. [doi:10.1016/j.knosys.2019.02.019](https://doi.org/10.1016/j.knosys.2019.02.019)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 187 children in Poland; the paper learns guided rule sets (classification, regression, survival).
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-25_children_s_bone_marrow_transplant_surviv`](projects/Biology/MED-25_children_s_bone_marrow_transplant_surviv/RESULTS.md) (results written)

#### MED-26 · Indian liver patients (ILPD)

- **Predict:** Liver patient vs not from ten blood and demographic values (binary)
- **Data:** [UCI 225: ILPD (Indian Liver Patient Dataset)](https://archive.ics.uci.edu/dataset/225/ilpd+indian+liver+patient+dataset) · 583 rows x 10 features · open download
- **Paper:** Venkata Ramana et al. (2011). A Critical Study of Selected Classification Algorithms for Liver Disease Diagnosis. *International Journal of Database Management Systems 3(2), 101-114*. [doi:10.5121/ijdms.2011.3207](https://doi.org/10.5121/ijdms.2011.3207)
- **Paper:** Straw and Wu (2022). Investigating for bias in healthcare algorithms: a sex-stratified analysis of supervised machine learning models in liver disease prediction. *BMJ Health & Care Informatics 29(1), e100457*. [doi:10.1136/bmjhci-2021-100457](https://doi.org/10.1136/bmjhci-2021-100457)
- **Measure:** Accuracy, AUC; accuracy by sex (Straw and Wu)
- **Paper reports:** "We reproduce published models achieving accuracies of >70% (LR 71.31% (2.37 SD) - SVM 79.40% (2.50 SD))" (Straw and Wu)
- **About:** 583 patients; Straw and Wu also show a performance gap between men and women.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-26_indian_liver_patients_ilpd`](projects/Biology/MED-26_indian_liver_patients_ilpd/RESULTS.md) (results written)

#### MED-27 · Obesity level from eating habits

- **Predict:** Obesity level from diet, activity and demographic answers (multiclass (7))
- **Data:** [UCI 544: Estimation of Obesity Levels Based On Eating Habits and Physical Condition ](https://archive.ics.uci.edu/dataset/544/estimation+of+obesity+levels+based+on+eating+habits+and+physical+condition) · 2,111 rows x 16 features · open download
- **Paper:** Palechor and Manotas (2019). Dataset for estimation of obesity levels based on eating habits and physical condition in individuals from Colombia, Peru and Mexico. *Data in Brief 25, 104344*. [doi:10.1016/j.dib.2019.104344](https://doi.org/10.1016/j.dib.2019.104344)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 2,111 records, 77% of them synthetic (SMOTE), which must be kept in mind when reading any result.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-27_obesity_level_from_eating_habits`](projects/Biology/MED-27_obesity_level_from_eating_habits/RESULTS.md) (results written)

#### MED-28 · Body temperature from infrared thermography

- **Predict:** Oral temperature from facial infrared readings and ambient conditions (regression)
- **Data:** [UCI 925: Infrared Thermography Temperature](https://archive.ics.uci.edu/dataset/925/infrared+thermography+temperature+dataset) · 1,020 rows x 33 features · open download
- **Paper:** Wang et al. (2021). Infrared Thermography for Measuring Elevated Body Temperature: Clinical Accuracy, Calibration, and Evaluation. *Sensors 22(1), 215*. [doi:10.3390/s22010215](https://doi.org/10.3390/s22010215)
- **Measure:** MAE, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,020 subjects; a fever-screening study by the US FDA.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-28_body_temperature_from_infrared_thermogra`](projects/Biology/MED-28_body_temperature_from_infrared_thermogra/RESULTS.md) (results written)

#### MED-29 · Epileptic seizures from EEG (Bonn)

- **Predict:** Seizure vs non-seizure EEG segment (binary (and 5-class))
- **Data:** [Bonn University EEG sets A-E](https://www.ukbonn.de/epileptologie/arbeitsgruppen/ag-lehnertz-neurophysik/downloads/) · 500 segments of 23.6 s · free; link to confirm
- **Paper:** Andrzejak et al. (2001). Indications of nonlinear deterministic and finite-dimensional structures in time series of brain electrical activity: Dependence on recording region and brain state. *Physical Review E 64(6)*. [doi:10.1103/physreve.64.061907](https://doi.org/10.1103/physreve.64.061907)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Single-channel EEG from healthy volunteers and epilepsy patients; features are extracted from each segment first.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-29_epileptic_seizures_from_eeg_bonn` (not run yet)

#### MED-30 · Heartbeat type from ECG (MIT-BIH)

- **Predict:** AAMI heartbeat class (N, S, V, F, Q) of a single beat (multiclass (5))
- **Data:** [MIT-BIH Arrhythmia Database (PhysioNet)](https://physionet.org/content/mitdb/1.0.0/) · about 109,000 beats · open download
- **Paper:** Kachuee et al. (2018). ECG Heartbeat Classification: A Deep Transferable Representation. *2018 IEEE International Conference on Healthcare Informatics (ICHI), 443-444*. [doi:10.1109/ichi.2018.00092](https://doi.org/10.1109/ichi.2018.00092)
- **Measure:** Accuracy
- **Paper reports:** "the suggested method is able to make predictions with the average accuracies of 93.4% and 95.9% on arrhythmia classification and MI classification"
- **About:** 48 half-hour two-lead ECGs; GPU 1-D convolutional nets and tabular models can be fused.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-30_heartbeat_type_from_ecg_mit_bih` (not run yet)

#### MED-31 · 12-lead ECG diagnosis (PTB-XL)

- **Predict:** Normal, MI, ST/T change, conduction disturbance, hypertrophy (multilabel (5 superclasses))
- **Data:** [PTB-XL (PhysioNet)](https://physionet.org/content/ptb-xl/1.0.3/) · 21,799 records of 10 s · open download
- **Paper:** Wagner et al. (2020). PTB-XL, a large publicly available electrocardiography dataset. *Scientific Data 7(1)*. [doi:10.1038/s41597-020-0495-6](https://doi.org/10.1038/s41597-020-0495-6)
- **Paper:** Strodthoff et al. (2021). Deep Learning for ECG Analysis: Benchmarks and Insights from PTB-XL. *IEEE Journal of Biomedical and Health Informatics 25(5), 1519-1528*. [doi:10.1109/jbhi.2020.3022989](https://doi.org/10.1109/jbhi.2020.3022989)
- **Measure:** Macro AUC (official folds 1-8 train, 9 validation, 10 test)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The largest open clinical ECG set; Strodthoff et al. give deep-learning benchmarks.
- **Tier:** 3
- **Folder:** `projects/Biology/MED-31_12_lead_ecg_diagnosis_ptb_xl` (not run yet)

#### MED-32 · ICU in-hospital mortality (PhysioNet 2012)

- **Predict:** In-hospital death from the first 48 hours of ICU data (binary)
- **Data:** [PhysioNet/CinC Challenge 2012](https://physionet.org/content/challenge-2012/1.0.0/) · 12,000 stays (sets A, B, C) · open download
- **Reference:** Silva I., Moody G., Scott D.J., Celi L.A., Mark R.G. (2012). Predicting in-hospital mortality of ICU patients: the PhysioNet/Computing in Cardiology Challenge 2012. Computing in Cardiology 39, 245-248.
- **Measure:** Challenge score min(sensitivity, precision); AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Irregular time series of up to 37 variables, summarised into features per stay.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-32_icu_in_hospital_mortality_physionet_2012` (not run yet)

#### MED-33 · Early sepsis warning (PhysioNet 2019)

- **Predict:** Sepsis onset within the next six hours (binary (hourly))
- **Data:** [PhysioNet/CinC Challenge 2019](https://physionet.org/content/challenge-2019/1.0.0/) · 40,336 patients, hourly rows · open download
- **Paper:** Reyna et al. (2020). Early Prediction of Sepsis From Clinical Data: The PhysioNet/Computing in Cardiology Challenge 2019. *Critical Care Medicine 48(2), 210-217*. [doi:10.1097/ccm.0000000000004145](https://doi.org/10.1097/ccm.0000000000004145)
- **Measure:** Normalised utility score (rewards early, penalises late or false alarms)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** ICU data from two hospital systems; the challenge tested on a hidden third system.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-33_early_sepsis_warning_physionet_2019` (not run yet)

#### MED-34 · Abnormal heart sounds (PhysioNet 2016)

- **Predict:** Normal vs abnormal phonocardiogram (binary)
- **Data:** [PhysioNet/CinC Challenge 2016](https://physionet.org/content/challenge-2016/1.0.0/) · 3,240 recordings · open download
- **Paper:** Liu et al. (2016). An open access database for the evaluation of heart sound algorithms. *Physiological Measurement 37(12), 2181-2213*. [doi:10.1088/0967-3334/37/12/2181](https://doi.org/10.1088/0967-3334/37/12/2181)
- **Measure:** MAcc (mean of sensitivity and specificity)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Heart-sound recordings from nine sources; features from segmented beats.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-34_abnormal_heart_sounds_physionet_2016` (not run yet)

#### MED-35 · Pneumonia from chest X-rays

- **Predict:** Pneumonia vs normal paediatric chest X-ray (binary)
- **Data:** [Labeled OCT and Chest X-Ray Images (Mendeley Data)](https://data.mendeley.com/datasets/rscbjbr9sj/2) · 5,856 images (official test 624) · open download
- **Paper:** Kermany et al. (2018). Identifying Medical Diagnoses and Treatable Diseases by Image-Based Deep Learning. *Cell 172(5), 1122-1131.e9*. [doi:10.1016/j.cell.2018.02.010](https://doi.org/10.1016/j.cell.2018.02.010)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Guangzhou children's X-rays; several pretrained CNNs on the GPU give the scoring systems.
- **Tier:** 3
- **Folder:** `projects/Biology/MED-35_pneumonia_from_chest_x_rays` (not run yet)

#### MED-36 · Skin-lesion type (HAM10000)

- **Predict:** Diagnostic category of a dermatoscopic image (multiclass (7))
- **Data:** [HAM10000 (Harvard Dataverse)](https://doi.org/10.7910/DVN/DBW86T) · 10,015 images · open download
- **Paper:** Tschandl et al. (2018). The HAM10000 dataset, a large collection of multi-source dermatoscopic images of common pigmented skin lesions. *Scientific Data 5(1)*. [doi:10.1038/sdata.2018.161](https://doi.org/10.1038/sdata.2018.161)
- **Measure:** Balanced accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The ISIC 2018 training set; one patient can have several images, so splits use lesion ids.
- **Tier:** 3
- **Folder:** `projects/Biology/MED-36_skin_lesion_type_ham10000` (not run yet)

#### MED-37 · Blood-cell and pathology images (MedMNIST)

- **Predict:** Cell type (BloodMNIST) and tissue type (PathMNIST) of 28x28 images (multiclass (8 and 9))
- **Data:** [MedMNIST v2](https://medmnist.com/) · 17,092 and 107,180 images · open download
- **Paper:** Yang et al. (2023). MedMNIST v2 - A large-scale lightweight benchmark for 2D and 3D biomedical image classification. *Scientific Data 10(1)*. [doi:10.1038/s41597-022-01721-8](https://doi.org/10.1038/s41597-022-01721-8)
- **Measure:** Accuracy, AUC (official splits)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Small images that train in minutes on the GPU; the paper gives ResNet and AutoML baselines.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-37_blood_cell_and_pathology_images_medmnist` (not run yet)

#### MED-38 · Sleep stages from EEG (Sleep-EDF)

- **Predict:** Wake, N1, N2, N3 or REM for each 30-s epoch (multiclass (5))
- **Data:** [Sleep-EDF Expanded (PhysioNet)](https://physionet.org/content/sleep-edfx/1.0.0/) · 197 nights · open download
- **Paper:** Kemp et al. (2000). Analysis of a sleep-dependent neuronal feedback loop: the slow-wave microcontinuity of the EEG. *IEEE Transactions on Biomedical Engineering 47(9), 1185-1194*. [doi:10.1109/10.867928](https://doi.org/10.1109/10.867928)
- **Paper:** Supratak et al. (2017). DeepSleepNet: A Model for Automatic Sleep Stage Scoring Based on Raw Single-Channel EEG. *IEEE Transactions on Neural Systems and Rehabilitation Engineering 25(11), 1998-2008*. [doi:10.1109/tnsre.2017.2721116](https://doi.org/10.1109/tnsre.2017.2721116)
- **Measure:** Accuracy, macro F1 (split by subject)
- **Paper reports:** "our model achieved similar overall accuracy and macro F1-score (... Sleep-EDF: 82.0%-76.9)" (DeepSleepNet)
- **About:** Fpz-Cz EEG channel; per-epoch features or 1-D CNNs.
- **Tier:** 3
- **Folder:** `projects/Biology/MED-38_sleep_stages_from_eeg_sleep_edf` (not run yet)

#### MED-39 · Stress from chest and wrist sensors (WESAD)

- **Predict:** Baseline, stress or amusement, from a window of physiological signals (multiclass)
- **Scoring systems:** One model per device (chest, wrist) and per signal type: different sensors on the same person at the same time.
- **Data:** [UCI 465: WESAD (Wearable Stress and Affect Detection)](https://archive.ics.uci.edu/dataset/465/wesad+wearable+stress+and+affect+detection) · 15 people; a chest device (ECG, EDA, EMG, respiration, temperature, motion) and a wrist device (BVP, EDA, temperature, motion) · open download
- **Paper:** Schmidt et al. (2018). Introducing WESAD, a Multimodal Dataset for Wearable Stress and Affect Detection. *Proceedings of the 20th ACM International Conference on Multimodal Interaction, 400-408*. [doi:10.1145/3242969.3242985](https://doi.org/10.1145/3242969.3242985)
- **Measure:** Accuracy and macro F1, leaving one person out (as in the paper)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper reports results per device and for both together, which is the fusion question directly.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-39_stress_from_chest_and_wrist_sensors_wesa` (not run yet)

#### MED-40 · COVID-19 deaths: combining forecasting teams (US COVID-19 Forecast Hub)

- **Predict:** Weekly reported COVID-19 deaths per US state, 1 to 4 weeks ahead (run on the hub's current target: weekly COVID-19 hospital admissions per jurisdiction, 0 to 3 weeks ahead, forecasts of 2024-2026) (regression)
- **Scoring systems:** Each group's model: compartmental, statistical and machine-learned, built on different data and assumptions. Ready-made forecasts.
- **Data:** [US COVID-19 Forecast Hub (the 2020-2023 repository for the paper's deaths; the CDC hub's public copy for admissions since late 2024)](https://github.com/CDCgov/covid19-forecast-hub) · Forecasts from more than 90 groups, April 2020 on; the paper follows 27 models with complete forecasts. Admissions: 34 teams, 104 weeks · open download
- **Paper:** Cramer et al. (2022). Evaluation of individual and ensemble probabilistic forecasts of COVID-19 mortality in the United States. *Proceedings of the National Academy of Sciences 119(15)*. [doi:10.1073/pnas.2113561119](https://doi.org/10.1073/pnas.2113561119)
- **Measure:** Weighted interval score and absolute error of the median, as in the paper
- **Paper reports:** Abstract: "A multimodel ensemble forecast that combined predictions from dozens of groups every week provided the most consistently accurate probabilistic forecasts of incident deaths".
- **About:** The hub's ensemble is the benchmark CFA must beat; every choice is made on earlier weeks only.
- **Tier:** 2
- **Folder:** [`projects/Biology/MED-40_covid_19_deaths_combining_forecasting_te`](projects/Biology/MED-40_covid_19_deaths_combining_forecasting_te/RESULTS.md) (results written)

#### MED-41 · Influenza hospital admissions: combining FluSight teams

- **Predict:** Weekly confirmed influenza hospital admissions per US jurisdiction, 1 to 4 weeks ahead (regression)
- **Scoring systems:** Each team's model, built on different data and assumptions. Ready-made forecasts.
- **Data:** [CDC FluSight forecast data (2021-22 and 2022-23 seasons); run on the hub's 2023-24 to 2025-26 seasons (cdcepi/FluSight-forecast-hub)](https://github.com/cdcepi/FluSight-forecast-hub) · 26 teams in the paper's two seasons; 164 teams in the hub's later seasons (8 forecast at least 90% of the weeks) · open download
- **Paper:** Mathis et al. (2024). Evaluation of FluSight influenza forecasting in the 2021–22 and 2022–23 seasons with a new target laboratory-confirmed influenza hospitalizations. *Nature Communications 15(1)*. [doi:10.1038/s41467-024-50601-9](https://doi.org/10.1038/s41467-024-50601-9)
- **Measure:** Weighted interval score (WIS), relative WIS, coverage
- **Paper reports:** Abstract: "the FluSight ensemble is the 2nd most accurate model measured by WIS in 2021-22 and the 5th most accurate in the 2022-23 season."
- **About:** An ensemble that is not always the best: room for a selection step such as CFA's, chosen on earlier weeks.
- **Tier:** 2
- **Folder:** [`projects/Biology/MED-41_influenza_hospital_admissions_combining`](projects/Biology/MED-41_influenza_hospital_admissions_combining/RESULTS.md) (results written)

#### MED-42 · RSV hospital admissions: combining forecast hub teams

- **Predict:** Weekly laboratory-confirmed RSV hospital admissions per US state, 0 to 3 weeks ahead (regression (weekly counts, 0-3 weeks ahead))
- **Scoring systems:** Each team's submitted quantile forecast is a ready-made scoring system: CEPH-Rtrend_rsv, CU-RSV_SVIRS, JHU_CSSE-RSV, Metaculus-cp, PSI-PROF, UGA_flucast-INFLAenza, UM-DeepOutbreak, hub-baseline; the hub's ensemble of all teams is the published benchmark.
- **Data:** [US RSV Forecast Hub: model-output (one folder per team) and target-data (RSV-NET admissions)](https://github.com/HopkinsIDD/rsv-forecast-hub) · 8 teams, a baseline and the hub ensemble; weekly forecasts for 50 states and the US, 2023-24 to 2025-26; target data 7.7 MB · open download
- **Reference:** US RSV Forecast Hub (Johns Hopkins and CDC), https://hopkinsidd.github.io/rsv-forecast-hub_website/ ; no team-level evaluation paper is published yet, so the hub's own ensemble is the benchmark, as in MED-40.
- **Measure:** Weighted interval score and absolute error of the median forecast, as the hub scores teams; ours: MAE of the median in admissions, and the hub ensemble beside it
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The third epidemic hub after COVID-19 (MED-40) and influenza (MED-41); a different disease, and the only one where a human forecasting platform (Metaculus) submits beside mechanistic and statistical models.
- **Tier:** 1
- **Folder:** [`projects/Biology/MED-42_rsv_hospital_admissions_combining_foreca`](projects/Biology/MED-42_rsv_hospital_admissions_combining_foreca/RESULTS.md) (results written)

#### MED-43 · West Nile virus neuroinvasive disease: combining challenge teams

- **Predict:** Total West Nile neuroinvasive disease cases in each US county in a calendar year (regression (annual county counts, binned probabilities))
- **Scoring systems:** Every team's binned probabilistic forecast for each county: ARS, LANL, MHC, MSSM, NCSU, NYSW, NYSW-CVD, Rutgers, Stanford, UA, UCD, UI, UI-NCSA, WDH (2020), and the challenge's own ensemble (2022).
- **Data:** [CDC WNV forecasting challenge: Forecasts/ (2020) and data-forecasts/ (2022), one file per team and submission month](https://github.com/cdcepi/WNV-forecast-project-2020) · 2020: 14 teams, 3,108 counties, binned probabilities, about 4 MB per team file; 2022: 12 teams and an ensemble · free, on request
- **Paper:** Holcomb et al. (2023). Evaluation of an open forecasting challenge to assess skill of West Nile virus neuroinvasive disease prediction. *Parasites &amp; Vectors 16(1)*. [doi:10.1186/s13071-022-05630-y](https://doi.org/10.1186/s13071-022-05630-y)
- **Measure:** Log score of the binned forecast and discriminatory power, as in the evaluation; ours: the same, plus the ranked probability score over the bins
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The forecasts are public, but the truth (ArboNET county counts by year) is released only to teams that sign CDC's data-use agreement; CDC's public pages give multi-year average incidence per county, not counts per year. Blocked until the counts can be obtained. The paper found that simple models on historical cases beat the more complex ones.
- **Tier:** 2
- **Folder:** `projects/Biology/MED-43_west_nile_virus_neuroinvasive_disease_co` (not run yet)

## Robotics

Subdomains: Navigation; Fault diagnosis; Robot dynamics and control; Terrain and surface sensing; Human activity and gesture recognition; Indoor localization.

Multi-step projects that belong here too: MS-07 (Indoor position: building, floor, then coordinates).

#### ROB-01 · Wall-following robot navigation

- **Predict:** Next move (forward, slight right, sharp right, slight left) from 24 ultrasound readings (multiclass (4))
- **Data:** [UCI 194: Wall-Following Robot Navigation Data](https://archive.ics.uci.edu/dataset/194/wall+following+robot+navigation+data) · 5,456 rows · open download
- **Paper:** Freire et al. (2009). Short-term memory mechanisms in neural network learning of robot navigation tasks: A case study. *2009 6th Latin American Robotics Symposium (LARS 2009)*. [doi:10.1109/lars.2009.5418323](https://doi.org/10.1109/lars.2009.5418323)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A SCITOS G5 robot following a wall clockwise; the paper studies short-term memory in neural controllers.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-01_wall_following_robot_navigation`](projects/Robotics/ROB-01_wall_following_robot_navigation/RESULTS.md) (results written)

#### ROB-02 · Robot execution failures

- **Predict:** Failure type after a grasp or motion, from force and torque traces (multiclass (per problem LP1-LP5))
- **Data:** [UCI 138: Robot Execution Failures](https://archive.ics.uci.edu/dataset/138/robot+execution+failures) · 463 rows x 90 features · open download
- **Paper:** Lopes and Camarinha-Matos (1998). Feature Transformation Strategies for a Robot Learning Problem. *Feature Extraction, Construction and Selection, 375-391*. [doi:10.1007/978-1-4615-5725-8_23](https://doi.org/10.1007/978-1-4615-5725-8_23)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 463 short force-torque recordings in five learning problems; very small classes.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-02_robot_execution_failures`](projects/Robotics/ROB-02_robot_execution_failures/RESULTS.md) (results written)

#### ROB-03 · Collaborative-robot faults (UR3 CobotOps)

- **Predict:** Protective stop (and grip loss) from joint currents, temperatures and speeds (binary)
- **Data:** [UCI 963: UR3 CobotOps](https://archive.ics.uci.edu/dataset/963/ur3+cobotops) · 7,409 rows x 20 features · open download
- **Paper:** Tyrovolas et al. (2024). Leveraging Information Flow-Based Fuzzy Cognitive Maps for Interpretable Fault Diagnosis in Industrial Robotics. *IFIP Advances in Information and Communication Technology, 98-110*. [doi:10.1007/978-3-031-63851-0_6](https://doi.org/10.1007/978-3-031-63851-0_6)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 7,409 time steps of a UR3 arm; the paper uses interpretable fuzzy cognitive maps.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-03_collaborative_robot_faults_ur3_cobotops`](projects/Robotics/ROB-03_collaborative_robot_faults_ur3_cobotops/RESULTS.md) (results written)

#### ROB-04 · Robot-arm inverse dynamics (SARCOS)

- **Predict:** Torque of joint 1 from joint positions, velocities and accelerations (regression)
- **Data:** [SARCOS anthropomorphic arm](http://gaussianprocess.org/gpml/data/) · 44,484 train + 4,449 test x 21 · open download
- **Paper:** Vijayakumar et al. (2005). Incremental Online Learning in High Dimensions. *Neural Computation 17(12), 2602-2634*. [doi:10.1162/089976605774320557](https://doi.org/10.1162/089976605774320557)
- **Measure:** Normalised mean squared error (official test set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A seven-degree-of-freedom arm; a standard test for locally weighted and Gaussian-process regression.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-04_robot_arm_inverse_dynamics_sarcos`](projects/Robotics/ROB-04_robot_arm_inverse_dynamics_sarcos/RESULTS.md) (results written)

#### ROB-05 · Floor surface from robot IMU (CareerCon 2019)

- **Predict:** Floor type (tiles, carpet, concrete, ...) from 128-step IMU windows (multiclass (9))
- **Data:** [CareerCon 2019 - Help Navigate Robots (Kaggle)](https://www.kaggle.com/c/career-con-2019) · 3,810 labelled series · free account needed
- **Paper:** Lomio et al. (2019). Surface Type Classification for Autonomous Robot Indoor Navigation. *arXiv preprint arXiv:1905.00252*. [arXiv:1905.00252](https://arxiv.org/abs/1905.00252)
- **Measure:** Accuracy (series grouped by recording)
- **Paper reports:** "The baseline achieves an accuracy of over 68% with our nine-category dataset."
- **About:** Orientation, angular velocity and acceleration from a small mobile robot.
- **Tier:** 2
- **Folder:** `projects/Robotics/ROB-05_floor_surface_from_robot_imu_careercon_2` (not run yet)

#### ROB-06 · Human activity recognition (smartphone)

- **Predict:** Walking, upstairs, downstairs, sitting, standing or lying from 561 signal features (multiclass (6))
- **Data:** [UCI 240: Human Activity Recognition Using Smartphones](https://archive.ics.uci.edu/dataset/240/human+activity+recognition+using+smartphones) · 10,299 rows · open download
- **Reference:** Anguita D., Ghio A., Oneto L., Parra X., Reyes-Ortiz J.L. (2013). A public domain dataset for human activity recognition using smartphones. ESANN 2013, 437-442.
- **Measure:** Accuracy (official split by person: 21 train, 9 test)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 30 volunteers with a waist-mounted phone; useful for human-robot interaction.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-06_human_activity_recognition_smartphone`](projects/Robotics/ROB-06_human_activity_recognition_smartphone/RESULTS.md) (results written)

#### ROB-07 · Hand gestures from forearm EMG

- **Predict:** Gesture from eight-channel surface EMG windows (multiclass (7))
- **Data:** [UCI 481: EMG Data for Gestures](https://archive.ics.uci.edu/dataset/481/emg+data+for+gestures) · 30,000 rows · open download
- **Paper:** Lobov et al. (2018). Latent Factors Limiting the Performance of sEMG-Interfaces. *Sensors 18(4), 1122*. [doi:10.3390/s18041122](https://doi.org/10.3390/s18041122)
- **Measure:** Accuracy (split by person)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 36 people wearing a MYO armband; windows are summarised into features first.
- **Tier:** 2
- **Folder:** `projects/Robotics/ROB-07_hand_gestures_from_forearm_emg` (not run yet)

#### ROB-08 · Building and floor from Wi-Fi fingerprints (UJIIndoorLoc)

- **Predict:** Building and floor from the strength of 520 Wi-Fi access points (multiclass (13))
- **Data:** [UCI 310: UJIIndoorLoc](https://archive.ics.uci.edu/dataset/310/ujiindoorloc) · 21,048 rows · open download
- **Paper:** Torres-Sospedra et al. (2014). UJIIndoorLoc: A new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. *2014 International Conference on Indoor Positioning and Indoor Navigation (IPIN), 261-270*. [doi:10.1109/ipin.2014.7275492](https://doi.org/10.1109/ipin.2014.7275492)
- **Measure:** Building-floor hit rate (official validation set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Three university buildings; the coordinates are predicted in multi-step project MS-07.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-08_building_and_floor_from_wi_fi_fingerprin`](projects/Robotics/ROB-08_building_and_floor_from_wi_fi_fingerprin/RESULTS.md) (results written)

#### ROB-09 · Daily and sports activities from five body-worn sensor units

- **Predict:** Which of 19 activities a 5-second window shows (multiclass)
- **Scoring systems:** One model per sensor unit: torso, right arm, left arm, right leg, left leg (accelerometer, gyroscope and magnetometer in each). The same movement seen from five places.
- **Data:** [UCI 256: Daily and Sports Activities](https://archive.ics.uci.edu/dataset/256/daily+and+sports+activities) · 9,120 windows (19 activities x 8 people x 60); 5 units x 9 sensors x 125 samples · open download
- **Paper:** Altun et al. (2010). Comparative study on classifying human activities with miniature inertial and magnetic sensors. *Pattern Recognition 43(10), 3605-3620*. [doi:10.1016/j.patcog.2010.04.019](https://doi.org/10.1016/j.patcog.2010.04.019)
- **Measure:** Accuracy (the paper uses several validation schemes, including leaving one person out)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper compares classifiers on all units together; per-unit models and their fusion test whether sensor placement gives useful diversity.
- **Tier:** 1
- **Folder:** [`projects/Robotics/ROB-09_daily_and_sports_activities_from_five_bo`](projects/Robotics/ROB-09_daily_and_sports_activities_from_five_bo/RESULTS.md) (results written)

#### ROB-10 · Physical activities from three body-worn sensors and a heart-rate monitor (PAMAP2)

- **Predict:** Which activity (of up to 18) a window of sensor data shows (multiclass)
- **Scoring systems:** One model per sensor: the wrist, chest and ankle IMUs, and the heart-rate monitor.
- **Data:** [UCI 231: PAMAP2 Physical Activity Monitoring](https://archive.ics.uci.edu/dataset/231/pamap2+physical+activity+monitoring) · 9 people, 18 activities; IMUs on the wrist, chest and ankle at 100 Hz, heart rate at about 9 Hz · open download
- **Paper:** Reiss and Stricker (2012). Introducing a New Benchmarked Dataset for Activity Monitoring. *2012 16th International Symposium on Wearable Computers, 108-109*. [doi:10.1109/ISWC.2012.13](https://doi.org/10.1109/ISWC.2012.13)
- **Measure:** Accuracy and F1, with and without the test person in training, as in the paper
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Harder than ROB-09 (free-living activities, nine people); the paper's benchmark used five classifiers on all sensors together.
- **Tier:** 2
- **Folder:** [`projects/Robotics/ROB-10_physical_activities_from_three_body_worn`](projects/Robotics/ROB-10_physical_activities_from_three_body_worn/RESULTS.md) (results written)

#### ROB-11 · Daily activities and gestures from body-worn, object and ambient sensors (Opportunity)

- **Predict:** Mode of locomotion (4 classes), and which of 17 gestures (or none) a window of sensor data shows (multiclass)
- **Scoring systems:** One model per on-body sensor group of the challenge: the 12 accelerometers, the motion jacket's 5 inertial units, the 2 shoe units (the challenge's 113 channels). Sensors on objects and in the room are left out, as in the challenge.
- **Data:** [UCI 226: OPPORTUNITY Activity Recognition](https://archive.ics.uci.edu/dataset/226/opportunity+activity+recognition) · 4 people, 6 runs each; body: 7 inertial units, 12 accelerometers, 4 location tags; 12 objects with sensors; 13 switches and 8 accelerometers in the room · open download
- **Paper:** Chavarriaga et al. (2013). The Opportunity challenge: A benchmark database for on-body sensor-based activity recognition. *Pattern Recognition Letters 34(15), 2033-2042*. [doi:10.1016/j.patrec.2012.12.014](https://doi.org/10.1016/j.patrec.2012.12.014)
- **Paper:** Ordóñez and Roggen (2016). Deep Convolutional and LSTM Recurrent Neural Networks for Multimodal Wearable Activity Recognition. *Sensors 16(1), 115*. [doi:10.3390/s16010115](https://doi.org/10.3390/s16010115)
- **Measure:** Weighted F1 on the challenge's test runs, as in the challenge
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Sensors on objects and in the room see what the hands touch and open, not how the body moves. The challenge compared many teams' methods on fixed test runs.
- **Tier:** 2
- **Folder:** `projects/Robotics/ROB-11_daily_activities_and_gestures_from_body` (not run yet)

## Mathematics

Subdomains: Number theory (arithmetic curves, number fields); Algebraic geometry (Fano varieties, Calabi-Yau manifolds); Topology (knots); Algorithm selection.

Multi-step projects that belong here too: MS-08 (Algorithm selection for SAT solvers (ASlib)).

#### MAT-01 · Rank of elliptic curves from Frobenius traces

- **Predict:** Analytic rank of an elliptic curve over Q from its first a_p coefficients (multiclass (ranks 0-2))
- **Data:** [LMFDB elliptic curves over Q](https://www.lmfdb.org/EllipticCurve/Q/) · about 3 million curves (subsample) · open download
- **Paper:** He et al. (2023). Machine learning invariants of arithmetic curves. *Journal of Symbolic Computation 115, 478-491*. [doi:10.1016/j.jsc.2022.08.017](https://doi.org/10.1016/j.jsc.2022.08.017)
- **Measure:** Accuracy, MCC
- **Paper reports:** "a trained machine can efficiently classify curves according to these invariants with high accuracies (>0.97)"
- **About:** Pure-mathematics data: the label is a theorem-level invariant, the inputs are counts of points modulo primes.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-01_rank_of_elliptic_curves_from_frobenius_t` (not run yet)

#### MAT-02 · Class number of quadratic number fields

- **Predict:** Class number 1 vs 2 of real quadratic fields from Dedekind zeta coefficients (binary)
- **Data:** [LMFDB number fields](https://www.lmfdb.org/NumberField/) · tens of thousands of fields · open download
- **Paper:** He et al. (2022). Machine-learning number fields. *Mathematics, Computation and Geometry of Data 2(1), 49-66*. [doi:10.4310/mcgd.2022.v2.n1.a2](https://doi.org/10.4310/mcgd.2022.v2.n1.a2)
- **Measure:** Precision, accuracy
- **Paper reports:** "A random-forest classifier that is trained on finitely many Dedekind zeta coefficients is able to distinguish between real quadratic fields with class number 1 and 2, to 0.96 precision."
- **About:** The same authors also classify Galois groups and degrees.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-02_class_number_of_quadratic_number_fields` (not run yet)

#### MAT-03 · Sato-Tate group of genus-2 curves

- **Predict:** Sato-Tate group from the first Euler factors of the L-function (multiclass)
- **Data:** [LMFDB genus 2 curves over Q](https://www.lmfdb.org/Genus2Curve/Q/) · 66,158 curves · open download
- **Paper:** He et al. (2022). Machine-learning the Sato–Tate conjecture. *Journal of Symbolic Computation 111, 61-72*. [doi:10.1016/j.jsc.2021.11.002](https://doi.org/10.1016/j.jsc.2021.11.002)
- **Measure:** Accuracy, MCC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Very unequal classes (most curves have the generic group USp(4)).
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-03_sato_tate_group_of_genus_2_curves` (not run yet)

#### MAT-04 · Dimension of a Fano variety from its quantum period

- **Predict:** Dimension of a toric Fano variety from the growth of its period sequence (multiclass)
- **Data:** [Fano varieties data (paper's data availability statement)](https://doi.org/10.1038/s41467-023-41157-1) · about 140,000 varieties · free; link to confirm
- **Paper:** Coates et al. (2023). Machine learning the dimension of a Fano variety. *Nature Communications 14(1)*. [doi:10.1038/s41467-023-41157-1](https://doi.org/10.1038/s41467-023-41157-1)
- **Measure:** Accuracy
- **Paper reports:** "a simple feed-forward neural network can determine the dimension of X with 98% accuracy"
- **About:** Inputs are a few numbers fitted to the asymptotics of the period sequence.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-04_dimension_of_a_fano_variety_from_its_qua` (not run yet)

#### MAT-05 · Terminal singularities of toric varieties

- **Predict:** Whether an 8-dimensional toric variety of Picard rank 2 is Q-Fano (terminal) (binary)
- **Data:** [Weight matrices (paper's data availability statement)](https://arxiv.org/abs/2310.20458) · about 10 million generated examples · free; link to confirm
- **Paper:** Coates et al. (2023). Machine learning detects terminal singularities. *arXiv preprint arXiv:2310.20458*. [arXiv:2310.20458](https://arxiv.org/abs/2310.20458)
- **Measure:** Accuracy
- **Paper reports:** "develop a neural network classifier that predicts with 95% accuracy whether or not such an algebraic variety is Q-Fano"
- **About:** Inputs are the integer weight matrix; labels come from an exact but slow algorithm.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-05_terminal_singularities_of_toric_varietie` (not run yet)

#### MAT-06 · Hodge number h11 of Calabi-Yau threefolds (CICY)

- **Predict:** Hodge number h^(1,1) from the configuration matrix (multiclass (or regression))
- **Data:** [CICY threefold list (Oxford)](http://www-thphys.physics.ox.ac.uk/projects/CalabiYau/cicylist/index.html) · 7,890 matrices up to 12 x 15 · open download
- **Paper:** Bull et al. (2018). Machine learning CICY threefolds. *Physics Letters B 785, 65-72*. [doi:10.1016/j.physletb.2018.08.008](https://doi.org/10.1016/j.physletb.2018.08.008)
- **Paper:** Erbin and Finotello (2021). Machine learning for complete intersection Calabi-Yau manifolds: A methodological study. *Physical Review D 103(12)*. [doi:10.1103/physrevd.103.126014](https://doi.org/10.1103/physrevd.103.126014)
- **Measure:** Accuracy (rounded prediction equals the true value)
- **Paper reports:** "we obtain 97% (resp. 99%) accuracy for h^(1,1) using a neural network inspired by the inception model ... using only 30% (resp. 70%) of the data for training" (Erbin and Finotello)
- **About:** A string-theory data set; matrices are padded to a fixed size.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-06_hodge_number_h11_of_calabi_yau_threefold` (not run yet)

#### MAT-07 · Knot signature from hyperbolic invariants

- **Predict:** Signature of a knot from geometric invariants (volume, cusp shape, ...) (regression (even integers))
- **Data:** [DeepMind mathematics_conjectures knot data](https://github.com/google-deepmind/mathematics_conjectures) · about 2 million knots · open download
- **Paper:** Davies et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature 600(7887), 70-74*. [doi:10.1038/s41586-021-04086-x](https://doi.org/10.1038/s41586-021-04086-x)
- **Measure:** Accuracy of the rounded signature
- **Paper reports:** The authors' own notebook states about 80% test accuracy for the network on the geometric invariants, about the same when only the three salient invariants are given, and above 70% for the natural-slope rule they proved (signature is about half the slope).
- **About:** The study that led to a new theorem linking signature and slope.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MAT-07_knot_signature_from_hyperbolic_invariant` (not run yet)

## Retail

Subdomains: Purchase prediction; Customer churn; Recommendation and advertising; Hospitality and bookings; Demand forecasting; Customer value.

Multi-step projects that belong here too: MS-10 (Hierarchical retail sales forecasting (M5)), MS-15 (Customer value: will they buy, then how much), MS-22 (Hotel cancellations, then overbooking).

#### RET-01 · Online shoppers' purchase intention

- **Predict:** Whether a browsing session ends in a purchase (binary)
- **Data:** [UCI 468: Online Shoppers Purchasing Intention Dataset](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset) · 12,330 rows x 17 features · open download
- **Paper:** Sakar et al. (2018). Real-time prediction of online shoppers’ purchasing intention using multilayer perceptron and LSTM recurrent neural networks. *Neural Computing and Applications 31(10), 6893-6908*. [doi:10.1007/s00521-018-3523-0](https://doi.org/10.1007/s00521-018-3523-0)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 12,330 sessions of an online store with page counts, durations and Google Analytics measures.
- **Tier:** 1
- **Folder:** [`projects/Retail/RET-01_online_shoppers_purchase_intention`](projects/Retail/RET-01_online_shoppers_purchase_intention/RESULTS.md) (results written)

#### RET-02 · In-vehicle coupon acceptance

- **Predict:** Whether a driver accepts a coupon offered in a driving scenario (binary)
- **Data:** [UCI 603: In-Vehicle Coupon Recommendation](https://archive.ics.uci.edu/dataset/603/in+vehicle+coupon+recommendation) · 12,684 rows x 25 features · open download
- **Reference:** Wang T., Rudin C., Doshi-Velez F., Liu Y., Klampfl E., MacNeille P. (2017). A Bayesian framework for learning rule sets for interpretable classification. Journal of Machine Learning Research 18(70), 1-37.
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 12,684 Mechanical Turk answers about restaurants, bars and coffee houses; all inputs are categorical.
- **Tier:** 1
- **Folder:** [`projects/Retail/RET-02_in_vehicle_coupon_acceptance`](projects/Retail/RET-02_in_vehicle_coupon_acceptance/RESULTS.md) (results written)

#### RET-03 · Hotel booking cancellation

- **Predict:** Whether a booking is cancelled (binary)
- **Data:** [Hotel booking demand (Data in Brief)](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11) · 119,390 x 32 · open download
- **Paper:** Antonio et al. (2019). Hotel booking demand datasets. *Data in Brief 22, 41-49*. [doi:10.1016/j.dib.2018.11.126](https://doi.org/10.1016/j.dib.2018.11.126)
- **Paper:** ISCTE, Instituto Universitário de Lisboa et al. (2017). Predicting hotel booking cancellations to decrease uncertainty and increase revenue. *Tourism & Management Studies 13(2), 25-39*. [doi:10.18089/tms.2017.13203](https://doi.org/10.18089/tms.2017.13203)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A city hotel and a resort hotel in Portugal, 2015-2017; leaking columns (reservation status) must be removed.
- **Tier:** 1
- **Folder:** [`projects/Retail/RET-03_hotel_booking_cancellation`](projects/Retail/RET-03_hotel_booking_cancellation/RESULTS.md) (results written)

#### RET-04 · Music-subscription churn (KKBox, WSDM Cup 2018)

- **Predict:** Whether a subscriber renews within 30 days after expiry (binary)
- **Data:** [KKBox churn prediction (Kaggle)](https://www.kaggle.com/c/kkbox-churn-prediction-challenge) · about 1 million users, transaction and listening logs · free account needed
- **Paper:** Chen et al. (2018). WSDM Cup 2018. *Proceedings of the Eleventh ACM International Conference on Web Search and Data Mining, 8-9*. [doi:10.1145/3159652.3160605](https://doi.org/10.1145/3159652.3160605)
- **Measure:** Log loss
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Users' transactions and daily listening are aggregated into features first.
- **Tier:** 2
- **Folder:** `projects/Retail/RET-04_music_subscription_churn_kkbox_wsdm_cup` (not run yet)

#### RET-05 · Movie ratings (MovieLens 1M)

- **Predict:** Star rating a user gives a movie (regression)
- **Data:** [MovieLens 1M](https://grouplens.org/datasets/movielens/1m/) · 1,000,209 ratings, 6,040 users, 3,706 movies · open download
- **Paper:** Harper and Konstan (2015). The MovieLens Datasets. *ACM Transactions on Interactive Intelligent Systems 5(4), 1-19*. [doi:10.1145/2827872](https://doi.org/10.1145/2827872)
- **Measure:** RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Recommenders (matrix factorisation, neighbourhood, baseline, factorisation machine) as scoring systems: the classic setting for rank fusion.
- **Tier:** 2
- **Folder:** `projects/Retail/RET-05_movie_ratings_movielens_1m` (not run yet)

#### RET-06 · Display-ad click-through (Criteo)

- **Predict:** Whether an ad impression is clicked (binary)
- **Data:** [Criteo Display Advertising Challenge](https://ailab.criteo.com/ressources/) · 45 million impressions x 39 · free; link to confirm
- **Paper:** Juan et al. (2016). Field-aware Factorization Machines for CTR Prediction. *Proceedings of the 10th ACM Conference on Recommender Systems, 43-50*. [doi:10.1145/2959100.2959134](https://doi.org/10.1145/2959100.2959134)
- **Measure:** Log loss, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Field-aware factorisation machines won this challenge; logistic regression, GBDT and neural nets are natural partners.
- **Tier:** 3
- **Folder:** `projects/Retail/RET-06_display_ad_click_through_criteo` (not run yet)

## Transportation

Subdomains: Shared mobility demand; Parking; Vehicle efficiency and failures; Air traffic; Road safety; Traffic signs and traffic flow.

Multi-step projects that belong here too: MS-31 (Traffic speed at three horizons (METR-LA)).

#### TRN-01 · Bike-sharing demand (Seoul)

- **Predict:** Hourly number of rented bikes (regression)
- **Data:** [UCI 560: Seoul Bike Sharing Demand](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand) · 8,760 rows x 13 features · open download
- **Paper:** E et al. (2020). Using data mining techniques for bike sharing demand prediction in metropolitan city. *Computer Communications 153, 353-366*. [doi:10.1016/j.comcom.2020.02.007](https://doi.org/10.1016/j.comcom.2020.02.007)
- **Measure:** RMSE, R2
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 8,760 hours of 2018 with weather and holiday information.
- **Tier:** 1
- **Folder:** [`projects/Transportation/TRN-01_bike_sharing_demand_seoul`](projects/Transportation/TRN-01_bike_sharing_demand_seoul/RESULTS.md) (results written)

#### TRN-02 · Car-park occupancy (Birmingham)

- **Predict:** Occupancy rate of a car park in the next half hour (regression)
- **Data:** [UCI 482: Parking Birmingham](https://archive.ics.uci.edu/dataset/482/parking+birmingham) · 35,717 rows x 4 features · open download
- **Paper:** Stolfi et al. (2017). Predicting Car Park Occupancy Rates in Smart Cities. *Lecture Notes in Computer Science, 107-117*. [doi:10.1007/978-3-319-59513-9_11](https://doi.org/10.1007/978-3-319-59513-9_11)
- **Measure:** MSE, MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 30 car parks every half hour for 11 weeks; a time-ordered split.
- **Tier:** 1
- **Folder:** [`projects/Transportation/TRN-02_car_park_occupancy_birmingham`](projects/Transportation/TRN-02_car_park_occupancy_birmingham/RESULTS.md) (results written)

#### TRN-03 · Fuel economy (Auto MPG)

- **Predict:** Miles per gallon from engine and body features (regression)
- **Data:** [UCI 9: Auto MPG](https://archive.ics.uci.edu/dataset/9/auto+mpg) · 398 rows x 7 features · open download
- **Paper:** Quinlan (1993). Combining Instance-Based and Model-Based Learning. *Machine Learning Proceedings 1993, 236-243*. [doi:10.1016/b978-1-55860-307-3.50037-x](https://doi.org/10.1016/b978-1-55860-307-3.50037-x)
- **Measure:** MAE, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 398 cars from 1970-1982; Quinlan combines instance-based and model-based learning.
- **Tier:** 1
- **Folder:** [`projects/Transportation/TRN-03_fuel_economy_auto_mpg`](projects/Transportation/TRN-03_fuel_economy_auto_mpg/RESULTS.md) (results written)

#### TRN-04 · Air-pressure system failures (Scania trucks)

- **Predict:** Whether a failure is in the air-pressure system (binary (cost-sensitive))
- **Data:** [UCI 421: APS Failure at Scania Trucks](https://archive.ics.uci.edu/dataset/421/aps+failure+at+scania+trucks) · 60,000 rows x 171 features · open download
- **Paper:** Gondek et al. (2016). Prediction of Failures in the Air Pressure System of Scania Trucks Using a Random Forest and Feature Engineering. *Lecture Notes in Computer Science, 398-402*. [doi:10.1007/978-3-319-46349-0_36](https://doi.org/10.1007/978-3-319-46349-0_36)
- **Measure:** Total cost = 10 x false alarms + 500 x missed failures (official test set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 60,000 trucks with 171 anonymised operational counters; IDA 2016 challenge.
- **Tier:** 1
- **Folder:** [`projects/Transportation/TRN-04_air_pressure_system_failures_scania_truc`](projects/Transportation/TRN-04_air_pressure_system_failures_scania_truc/RESULTS.md) (results written)

#### TRN-05 · Flight departure delays (US)

- **Predict:** Whether a departure is delayed by more than 60 minutes, 2 hours ahead (binary)
- **Data:** [BTS Airline On-Time Performance](https://www.transtats.bts.gov/) · millions of flights per year · open download
- **Paper:** Rebollo and Balakrishnan (2014). Characterization and prediction of air traffic delays. *Transportation Research Part C: Emerging Technologies 44, 231-241*. [doi:10.1016/j.trc.2014.04.007](https://doi.org/10.1016/j.trc.2014.04.007)
- **Measure:** Classification error
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Network-wide delay states are built as features from the flight records first.
- **Tier:** 2
- **Folder:** `projects/Transportation/TRN-05_flight_departure_delays_us` (not run yet)

#### TRN-06 · Traffic accident risk (US Accidents)

- **Predict:** Whether an accident happens in a region and time window (binary)
- **Data:** [US Accidents](https://www.kaggle.com/datasets/sobhanmoosavi/us-accidents) · about 7.7 million accident records · free account needed
- **Paper:** Moosavi et al. (2019). Accident Risk Prediction based on Heterogeneous Sparse Data. *Proceedings of the 27th ACM SIGSPATIAL International Conference on Advances in Geographic Information Systems, 33-42*. [doi:10.1145/3347146.3359078](https://doi.org/10.1145/3347146.3359078)
- **Measure:** F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Accidents joined with weather, points of interest and time; the samples are built per region and 15-minute window.
- **Tier:** 3
- **Folder:** `projects/Transportation/TRN-06_traffic_accident_risk_us_accidents` (not run yet)

#### TRN-07 · German traffic signs (GTSRB)

- **Predict:** Traffic-sign class of a cropped image (multiclass (43))
- **Data:** [GTSRB](https://benchmark.ini.rub.de/gtsrb_dataset.html) · 39,209 train + 12,630 test images · open download
- **Paper:** Stallkamp et al. (2012). Man vs. computer: Benchmarking machine learning algorithms for traffic sign recognition. *Neural Networks 32, 323-332*. [doi:10.1016/j.neunet.2012.02.016](https://doi.org/10.1016/j.neunet.2012.02.016)
- **Measure:** Accuracy (official test set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper compares people with machine-learning methods; small images train fast on the GPU.
- **Tier:** 2
- **Folder:** `projects/Transportation/TRN-07_german_traffic_signs_gtsrb` (not run yet)

## Cybersecurity

Subdomains: Network intrusion detection; IoT security; Phishing; Malware; Spam; Authentication; Insider threat; Anomaly detection (no labels).

Multi-step projects that belong here too: MS-19 (Insider threat from logs (CERT r4.2)), MS-20 (Two-stage intrusion detection (UNSW-NB15)).

#### CYB-01 · Network intrusion (NSL-KDD)

- **Predict:** Normal vs attack connection (and attack category) (binary (and 5-class))
- **Data:** [NSL-KDD](https://www.unb.ca/cic/datasets/nsl.html) · 125,973 train + 22,544 test x 41 · open download
- **Paper:** Tavallaee et al. (2009). A detailed analysis of the KDD CUP 99 data set. *2009 IEEE Symposium on Computational Intelligence for Security and Defense Applications, 1-6*. [doi:10.1109/CISDA.2009.5356528](https://doi.org/10.1109/CISDA.2009.5356528)
- **Measure:** Accuracy on KDDTest+ (official split)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The cleaned KDD Cup 99 data; the test set contains attack types not in training.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-01_network_intrusion_nsl_kdd`](projects/Cybersecurity/CYB-01_network_intrusion_nsl_kdd/RESULTS.md) (results written)

#### CYB-02 · Network intrusion (UNSW-NB15)

- **Predict:** Normal vs attack flow (and attack family) (binary (and 10-class))
- **Data:** [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) · 175,341 train + 82,332 test x 42 · open download
- **Paper:** Moustafa and Slay (2015). UNSW-NB15: a comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set). *2015 Military Communications and Information Systems Conference (MilCIS), 1-6*. [doi:10.1109/milcis.2015.7348942](https://doi.org/10.1109/milcis.2015.7348942)
- **Measure:** Accuracy, false-alarm rate (official partitions)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Owusu et al. (2025). Robust Intrusion Detection With Combinatorial Fusion and Generative Artificial Intelligence. *Computer 58(4), 46-57*. [doi:10.1109/mc.2024.3524302](https://doi.org/10.1109/mc.2024.3524302)
- **About:** Modern synthetic traffic with nine attack families; the lab's intrusion paper fused models with generative AI.
- **Tier:** 2
- **Folder:** `projects/Cybersecurity/CYB-02_network_intrusion_unsw_nb15` (not run yet)

#### CYB-03 · DoS and DDoS attack type (CIC-IDS2017)

- **Predict:** Benign or which DoS/DDoS attack, from flow features (multiclass)
- **Data:** [CIC-IDS2017](https://www.unb.ca/cic/datasets/ids-2017.html) · about 2.8 million flows x 78 · open download
- **Paper:** Sharafaldin et al. (2018). Toward Generating a New Intrusion Detection Dataset and Intrusion Traffic Characterization. *Proceedings of the 4th International Conference on Information Systems Security and Privacy, 108-116*. [doi:10.5220/0006639801080116](https://doi.org/10.5220/0006639801080116)
- **Measure:** Macro F1, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Owusu et al. (2023). Enhancing ML-Based DoS Attack Detection Through Combinatorial Fusion Analysis. *2023 IEEE Conference on Communications and Network Security (CNS), 1-6*. [doi:10.1109/cns59707.2023.10288981](https://doi.org/10.1109/cns59707.2023.10288981); Owusu et al. (2025). Generalizable Multi-Model Fusion for Multi-Class DoS Detection Using Cognitive Diversity and Rank-Score Analysis. *ACM Transactions on Privacy and Security 28(3), 1-37*. [doi:10.1145/3749374](https://doi.org/10.1145/3749374); Alfatemi et al. (2024). Identifying Distributed Denial of Service Attacks through Multi-Model Deep Learning Fusion and Combinatorial Analysis. *Journal of Network and Systems Management 33(1)*. [doi:10.1007/s10922-024-09882-0](https://doi.org/10.1007/s10922-024-09882-0)
- **About:** Five days of labelled traffic; the lab's DoS papers used CFA with cognitive diversity here (to confirm which days and classes).
- **Tier:** 2
- **Folder:** `projects/Cybersecurity/CYB-03_dos_and_ddos_attack_type_cic_ids2017` (not run yet)

#### CYB-04 · IoT attacks (CICIoT2023)

- **Predict:** Benign or attack family from IoT network flows (multiclass (8 families))
- **Data:** [CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html) · about 46 million flows x 46 (subsample) · open download
- **Paper:** Neto et al. (2023). CICIoT2023: A Real-Time Dataset and Benchmark for Large-Scale Attacks in IoT Environment. *Sensors 23(13), 5941*. [doi:10.3390/s23135941](https://doi.org/10.3390/s23135941)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 105 real IoT devices and 33 attacks; the paper benchmarks 2-, 8- and 34-class versions.
- **Tier:** 2
- **Folder:** `projects/Cybersecurity/CYB-04_iot_attacks_ciciot2023` (not run yet)

#### CYB-05 · IoT botnet traffic (N-BaIoT)

- **Predict:** Benign, Mirai or BASHLITE attack type from 115 traffic statistics (multiclass (11))
- **Data:** [UCI 442: detection_of_IoT_botnet_attacks_N_BaIoT](https://archive.ics.uci.edu/dataset/442/detection+of+iot+botnet+attacks+n+baiot) · 7,062,606 rows · open download
- **Paper:** Meidan et al. (2018). N-BaIoT—Network-Based Detection of IoT Botnet Attacks Using Deep Autoencoders. *IEEE Pervasive Computing 17(3), 12-22*. [doi:10.1109/mprv.2018.03367731](https://doi.org/10.1109/mprv.2018.03367731)
- **Measure:** Accuracy, false-positive rate
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Nine infected commercial IoT devices; the paper detects attacks with deep autoencoders.
- **Tier:** 2
- **Folder:** `projects/Cybersecurity/CYB-05_iot_botnet_traffic_n_baiot` (not run yet)

#### CYB-06 · IoT network anomalies (RT-IoT2022)

- **Predict:** Normal device traffic or attack type (multiclass (12))
- **Data:** [UCI 942: RT-IoT2022 ](https://archive.ics.uci.edu/dataset/942/rt-iot2022) · 123,117 rows x 83 features · open download
- **Paper:** Sharmila and Nagapadma (2023). Quantized autoencoder (QAE) intrusion detection system for anomaly detection in resource-constrained IoT devices using RT-IoT2022 dataset. *Cybersecurity 6(1)*. [doi:10.1186/s42400-023-00178-5](https://doi.org/10.1186/s42400-023-00178-5)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 123,117 flows from real IoT devices with simulated attacks.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-06_iot_network_anomalies_rt_iot2022`](projects/Cybersecurity/CYB-06_iot_network_anomalies_rt_iot2022/RESULTS.md) (results written)

#### CYB-07 · Phishing websites

- **Predict:** Phishing vs legitimate website from 30 URL and page features (binary)
- **Data:** [UCI 327: Phishing Websites](https://archive.ics.uci.edu/dataset/327/phishing+websites) · 11,055 rows x 30 features · open download
- **Paper:** Mohammad et al. (2014). Intelligent rule‐based phishing websites classification. *IET Information Security 8(3), 153-160*. [doi:10.1049/iet-ifs.2013.0202](https://doi.org/10.1049/iet-ifs.2013.0202)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 11,055 websites with features coded -1, 0, 1.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-07_phishing_websites`](projects/Cybersecurity/CYB-07_phishing_websites/RESULTS.md) (results written)

#### CYB-08 · Phishing URLs (PhiUSIIL)

- **Predict:** Phishing vs legitimate URL from URL and page features (binary)
- **Data:** [UCI 967: PhiUSIIL Phishing URL (Website)](https://archive.ics.uci.edu/dataset/967/phiusiil+phishing+url+dataset) · 235,795 rows x 54 features · open download
- **Paper:** Prasad and Chandra (2024). PhiUSIIL: A diverse security profile empowered phishing URL detection framework based on similarity index and incremental learning. *Computers & Security 136, 103545*. [doi:10.1016/j.cose.2023.103545](https://doi.org/10.1016/j.cose.2023.103545)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 235,795 URLs; near the ceiling, so it checks that CFA does no harm.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-08_phishing_urls_phiusiil`](projects/Cybersecurity/CYB-08_phishing_urls_phiusiil/RESULTS.md) (results written)

#### CYB-09 · Android malware from permissions (NATICUSdroid)

- **Predict:** Malicious vs benign app from 86 native and custom permissions (binary)
- **Data:** [UCI 722: NATICUSdroid (Android Permissions)](https://archive.ics.uci.edu/dataset/722/naticusdroid+android+permissions+dataset) · 29,333 rows x 86 features · open download
- **Paper:** Mathur et al. (2021). NATICUSdroid: A malware detection framework for Android using native and custom permissions. *Journal of Information Security and Applications 58, 102696*. [doi:10.1016/j.jisa.2020.102696](https://doi.org/10.1016/j.jisa.2020.102696)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 29,333 apps; all inputs are binary.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-09_android_malware_from_permissions_naticus`](projects/Cybersecurity/CYB-09_android_malware_from_permissions_naticus/RESULTS.md) (results written)

#### CYB-10 · Windows malware (EMBER 2018)

- **Predict:** Malicious vs benign Windows executable from 2,381 static features (binary)
- **Data:** [EMBER](https://github.com/elastic/ember) · 800,000 labelled train/test files · open download
- **Paper:** Anderson and Roth (2018). EMBER: An Open Dataset for Training Static PE Malware Machine Learning Models. *arXiv preprint arXiv:1804.04637*. [arXiv:1804.04637](https://arxiv.org/abs/1804.04637)
- **Measure:** AUC, detection rate at 0.1% false positives
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A large open malware benchmark with a LightGBM baseline.
- **Tier:** 3
- **Folder:** `projects/Cybersecurity/CYB-10_windows_malware_ember_2018` (not run yet)

#### CYB-11 · Spam e-mail (Spambase)

- **Predict:** Spam vs not from 57 word and character frequencies (binary)
- **Data:** [UCI 94: Spambase](https://archive.ics.uci.edu/dataset/94/spambase) · 4,601 rows x 57 features · open download
- **Paper:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **Measure:** Accuracy (as in Xu et al.)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **About:** 4,601 e-mails from Hewlett-Packard; one of the four benchmarks of the selection paper this project copies.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-11_spam_e_mail_spambase`](projects/Cybersecurity/CYB-11_spam_e_mail_spambase/RESULTS.md) (results written)

#### CYB-12 · SMS spam

- **Predict:** Spam vs ham text message (binary)
- **Data:** [UCI 228: SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection) · 5,574 rows · open download
- **Paper:** Almeida et al. (2011). Contributions to the study of SMS spam filtering. *Proceedings of the 11th ACM symposium on Document engineering, 259-262*. [doi:10.1145/2034691.2034742](https://doi.org/10.1145/2034691.2034742)
- **Measure:** Accuracy, MCC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 5,574 English SMS; text features (bag of words, embeddings) feed the models.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-12_sms_spam`](projects/Cybersecurity/CYB-12_sms_spam/RESULTS.md) (results written)

#### CYB-13 · Keystroke-dynamics user verification

- **Predict:** Whether a typed password comes from the genuine user (anomaly detection (per user))
- **Data:** [CMU keystroke benchmark](https://www.cs.cmu.edu/~keystroke/) · 51 users x 400 repetitions x 31 timings · open download
- **Paper:** Killourhy and Maxion (2009). Comparing anomaly-detection algorithms for keystroke dynamics. *2009 IEEE/IFIP International Conference on Dependable Systems & Networks, 125-134*. [doi:10.1109/dsn.2009.5270346](https://doi.org/10.1109/dsn.2009.5270346)
- **Measure:** Equal-error rate (each detector trained on the genuine user only)
- **Paper reports:** "The three top-performing detectors achieve equal-error rates between 9.6% and 10.2%."
- **About:** The paper compares 14 anomaly detectors on the same data: the scoring systems are already defined.
- **Tier:** 1
- **Folder:** `projects/Cybersecurity/CYB-13_keystroke_dynamics_user_verification` (not run yet)

#### CYB-14 · Face and fingerprint score fusion (NIST BSSR1)

- **Predict:** Whether a pair of biometric samples comes from the same person (genuine) or not (impostor) (binary)
- **Scoring systems:** Four ready-made matchers: two face matchers (C and G) and one fingerprint matcher on the left and on the right index finger. Nothing is trained: their scores are the scoring systems.
- **Data:** [NIST Biometric Scores Set Release 1 (BSSR1)](https://www.nist.gov/itl/iad/image-group/nist-biometric-scores-set-bssr1) · Set 1: 517 people compared with each other, 4 scores per comparison; 178 MB · open download
- **Paper:** Nandakumar et al. (2008). Likelihood Ratio-Based Biometric Score Fusion. *IEEE Transactions on Pattern Analysis and Machine Intelligence 30(2), 342-347*. [doi:10.1109/TPAMI.2007.70796](https://doi.org/10.1109/TPAMI.2007.70796)
- **Measure:** Paper: genuine accept rate at a fixed false accept rate (ROC); ours: the same, and AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Raw similarity scores released by NIST for score-fusion research; the paper fuses them with a likelihood ratio test on Gaussian-mixture densities.
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-14_face_and_fingerprint_score_fusion_nist_b`](projects/Cybersecurity/CYB-14_face_and_fingerprint_score_fusion_nist_b/RESULTS.md) (results written)

#### CYB-15 · Anomaly detection without labels (ADBench classical sets)

- **Predict:** Whether an item is an anomaly, on each of ADBench's classical data sets (binary)
- **Scoring systems:** Unsupervised detectors built on different ideas: isolation (Isolation Forest), local density (LOF), distance (nearest neighbours), boundary (one-class SVM), histograms (HBOS), tail probabilities (ECOD, COPOD), projection (PCA). Average and diversity-strength weights need no labels; performance weights need a labelled training part.
- **Data:** [ADBench data sets (Classical)](https://github.com/Minqi824/ADBench) · 47 classical data sets (and 10 built from images and text) · open download
- **Paper:** Han et al. (2022). ADBench: Anomaly Detection Benchmark. *arXiv preprint arXiv:2206.09426*. [arXiv:2206.09426](https://arxiv.org/abs/2206.09426)
- **Measure:** AUC-ROC (and AUC-PR)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 30 detectors on 57 sets, with every detector's AUC per data set in the paper's open results. Also the design for CYB-13 (one class).
- **Tier:** 1
- **Folder:** [`projects/Cybersecurity/CYB-15_anomaly_detection_without_labels_adbench`](projects/Cybersecurity/CYB-15_anomaly_detection_without_labels_adbench/RESULTS.md) (results written)

## Manufacturing & Supply Chain

Subdomains: Predictive maintenance; Remaining useful life; Quality control and defects; Process monitoring; Industrial energy and emissions; Workforce productivity; Logistics and delivery.

Multi-step projects that belong here too: MS-05 (Hydraulic rig: four components and stability), MS-06 (Turbofan health state, then remaining life), MS-23 (Supply chain: late-delivery risk, then shipping days), MS-27 (Machine failure, then failure mode (AI4I 2020)), MS-34 (Wafer maps: defect or not, then which pattern).

#### MFG-01 · Machine failure (AI4I 2020)

- **Predict:** Whether a milling machine fails, from temperatures, speed, torque and tool wear (binary)
- **Data:** [UCI 601: AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) · 10,000 rows x 6 features · open download
- **Paper:** Matzka (2020). Explainable Artificial Intelligence for Predictive Maintenance Applications. *2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74*. [doi:10.1109/ai4i49448.2020.00023](https://doi.org/10.1109/ai4i49448.2020.00023)
- **Measure:** Accuracy, F1, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 10,000 synthetic but realistic records with five failure modes (see MS-27 for the modes).
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-01_machine_failure_ai4i_2020`](projects/Manufacturing_and_Supply_Chain/MFG-01_machine_failure_ai4i_2020/RESULTS.md) (results written)

#### MFG-02 · Turbofan remaining useful life (C-MAPSS FD001)

- **Predict:** Remaining cycles before failure of a jet engine (regression)
- **Data:** [NASA C-MAPSS turbofan degradation](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) · 100 train + 100 test engines (FD001) · open download
- **Paper:** Saxena et al. (2008). Damage propagation modeling for aircraft engine run-to-failure simulation. *2008 International Conference on Prognostics and Health Management, 1-9*. [doi:10.1109/phm.2008.4711414](https://doi.org/10.1109/phm.2008.4711414)
- **Measure:** RMSE and the PHM08 asymmetric score (official test engines)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Simulated run-to-failure sensor series; windows of sensor readings become features.
- **Tier:** 2
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MFG-02_turbofan_remaining_useful_life_c_mapss_f` (not run yet)

#### MFG-03 · Hydraulic valve condition

- **Predict:** Valve switching condition (100%, 90%, 80%, 73%) (multiclass (4))
- **Data:** [UCI 447: Condition monitoring of hydraulic systems](https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems) · 2,205 rows x 43680 features · open download
- **Paper:** Helwig et al. (2015). Condition monitoring of a complex hydraulic system using multivariate statistics. *2015 IEEE International Instrumentation and Measurement Technology Conference (I2MTC) Proceedings, 210-215*. [doi:10.1109/i2mtc.2015.7151267](https://doi.org/10.1109/i2mtc.2015.7151267)
- **Measure:** Accuracy
- **Paper reports:** Helwig et al. 2015: the data's own documentation records 'perfect classification achieved' for the cooler and valve conditions; the accumulator was the hard target (9.6% error, reduced to 0.35% by Schneider et al. 2017)
- **About:** 2,205 one-minute cycles of 17 sensors; the other components are in MS-05.
- **Tier:** 2
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-03_hydraulic_valve_condition`](projects/Manufacturing_and_Supply_Chain/MFG-03_hydraulic_valve_condition/RESULTS.md) (results written)

#### MFG-04 · Semiconductor pass/fail (SECOM)

- **Predict:** Whether a wafer lot fails in-house testing (binary)
- **Data:** [UCI 179: SECOM](https://archive.ics.uci.edu/dataset/179/secom) · 1,567 rows x 591 features · open download
- **Paper:** Munirathinam and Ramadoss (2016). Predictive Models for Equipment Fault Detection in the Semiconductor Manufacturing Process. *International Journal of Engineering and Technology 8(4), 273-285*. [doi:10.7763/ijet.2016.v8.898](https://doi.org/10.7763/ijet.2016.v8.898)
- **Measure:** Balanced accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,567 runs with 590 process signals, many missing, 7% failures.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-04_semiconductor_pass_fail_secom`](projects/Manufacturing_and_Supply_Chain/MFG-04_semiconductor_pass_fail_secom/RESULTS.md) (results written)

#### MFG-05 · Steel-plate fault type

- **Predict:** Fault type of a steel plate from 27 geometric and luminosity features (multiclass (7))
- **Data:** [UCI 198: Steel Plates Faults](https://archive.ics.uci.edu/dataset/198/steel+plates+faults) · 1,941 rows x 27 features · open download
- **Paper:** Tian et al. (2015). Steel plates fault diagnosis on the basis of support vector machines. *Neurocomputing 151, 296-303*. [doi:10.1016/j.neucom.2014.09.036](https://doi.org/10.1016/j.neucom.2014.09.036)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,941 plates (Semeion research centre).
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-05_steel_plate_fault_type`](projects/Manufacturing_and_Supply_Chain/MFG-05_steel_plate_fault_type/RESULTS.md) (results written)

#### MFG-06 · Gas-turbine NOx emissions

- **Predict:** Hourly NOx emission of a gas turbine from ambient and process variables (regression)
- **Data:** [UCI 551: Gas Turbine CO and NOx Emission Data Set](https://archive.ics.uci.edu/dataset/551/gas+turbine+co+and+nox+emission+data+set) · 36,733 rows x 12 features · open download
- **Paper:** KAYA et al. (2019). Predicting CO and NOxemissions from gas turbines: novel data and abenchmark PEMS. *TURKISH JOURNAL OF ELECTRICAL ENGINEERING & COMPUTER SCIENCES 27(6), 4783-4796*. [doi:10.3906/elk-1807-87](https://doi.org/10.3906/elk-1807-87)
- **Measure:** MAE, R2 (train 2011-2013, test 2014-2015 as in the paper)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 36,733 hours from a Turkish power plant; CO is a second target.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-06_gas_turbine_nox_emissions`](projects/Manufacturing_and_Supply_Chain/MFG-06_gas_turbine_nox_emissions/RESULTS.md) (results written)

#### MFG-07 · Steel-plant energy consumption

- **Predict:** Electricity use (kWh) of a steel plant every 15 minutes (regression)
- **Data:** [UCI 851: Steel Industry Energy Consumption](https://archive.ics.uci.edu/dataset/851/steel+industry+energy+consumption) · 35,040 rows x 9 features · open download
- **Paper:** V E et al. (2020). Efficient energy consumption prediction model for a data analytic-enabled industry building in a smart city. *Building Research & Information 49(1), 127-143*. [doi:10.1080/09613218.2020.1809983](https://doi.org/10.1080/09613218.2020.1809983)
- **Measure:** RMSE, MAE, CV
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A year of DAEWOO Steel data with reactive power, CO2 and load type.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-07_steel_plant_energy_consumption`](projects/Manufacturing_and_Supply_Chain/MFG-07_steel_plant_energy_consumption/RESULTS.md) (results written)

#### MFG-08 · Garment team productivity

- **Predict:** Actual productivity of a sewing team (regression)
- **Data:** [UCI 597: Productivity Prediction of Garment Employees](https://archive.ics.uci.edu/dataset/597/productivity+prediction+of+garment+employees) · 1,197 rows x 14 features · open download
- **Paper:** Imran et al. (2019). Deep Neural Network Approach for Predicting the Productivity of Garment Employees. *2019 6th International Conference on Control, Decision and Information Technologies (CoDIT), 1402-1407*. [doi:10.1109/codit.2019.8820486](https://doi.org/10.1109/codit.2019.8820486)
- **Measure:** MAE
- **Paper reports:** "the proposed model yields a promising prediction performance with a minimal Mean Absolute Error (=0.086) which is less than the baseline performance error (=0.15)"
- **About:** 1,197 team-days in a Bangladeshi factory.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-08_garment_team_productivity`](projects/Manufacturing_and_Supply_Chain/MFG-08_garment_team_productivity/RESULTS.md) (results written)

#### MFG-09 · Naval propulsion decay

- **Predict:** Gas-turbine compressor decay coefficient (regression)
- **Data:** [UCI 316: Condition Based Maintenance of Naval Propulsion Plants](https://archive.ics.uci.edu/dataset/316/condition+based+maintenance+of+naval+propulsion+plants) · 11,934 rows · open download
- **Paper:** Coraddu et al. (2014). Machine learning approaches for improving condition-based maintenance of naval propulsion plants. *Proceedings of the Institution of Mechanical Engineers, Part M: Journal of Engineering for the Maritime Environment 230(1), 136-153*. [doi:10.1177/1475090214540874](https://doi.org/10.1177/1475090214540874)
- **Measure:** MAE, R2
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 11,934 simulated states of a frigate's propulsion plant; near the ceiling for trees.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-09_naval_propulsion_decay`](projects/Manufacturing_and_Supply_Chain/MFG-09_naval_propulsion_decay/RESULTS.md) (results written)

#### MFG-10 · Bearing faults (CWRU)

- **Predict:** Fault location and size from vibration signals (multiclass (10))
- **Data:** [Case Western Reserve University bearing data](https://engineering.case.edu/bearingdatacenter) · about 160 recordings, windowed · open download
- **Paper:** Smith and Randall (2015). Rolling element bearing diagnostics using the Case Western Reserve University data: A benchmark study. *Mechanical Systems and Signal Processing 64-65, 100-131*. [doi:10.1016/j.ymssp.2015.04.021](https://doi.org/10.1016/j.ymssp.2015.04.021)
- **Measure:** Accuracy (split by recording to avoid leakage)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Smith and Randall's benchmark explains which recordings are clean; features come from signal windows.
- **Tier:** 2
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MFG-10_bearing_faults_cwru` (not run yet)

#### MFG-11 · Chemical-process faults (Tennessee Eastman)

- **Predict:** Which process fault is active, from 52 process variables (multiclass (21))
- **Data:** [Additional Tennessee Eastman simulation data (Rieth et al.)](https://doi.org/10.7910/DVN/6C3JR1) · millions of rows (500 runs per fault) · open download
- **Paper:** Downs and Vogel (1993). A plant-wide industrial process control problem. *Computers & Chemical Engineering 17(3), 245-255*. [doi:10.1016/0098-1354(93)80018-i](https://doi.org/10.1016/0098-1354(93)80018-i)
- **Paper:** Rieth et al. (2017). Additional Tennessee Eastman Process Simulation Data for Anomaly Detection Evaluation. *Harvard Dataverse*. [doi:10.7910/DVN/6C3JR1](https://doi.org/10.7910/DVN/6C3JR1)
- **Measure:** Accuracy, detection rate
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The standard benchmark plant; time windows become features.
- **Tier:** 2
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MFG-11_chemical_process_faults_tennessee_eastma` (not run yet)

#### MFG-12 · Wafer-map defect patterns (WM-811K)

- **Predict:** Defect pattern of a wafer map (center, donut, edge-ring, scratch, ...) (multiclass (9))
- **Data:** [WM-811K](http://mirlab.org/dataSet/public/) · 811,457 maps (172,950 labelled) · open download
- **Paper:** Ming-Ju Wu et al. (2015). Wafer Map Failure Pattern Recognition and Similarity Ranking for Large-Scale Data Sets. *IEEE Transactions on Semiconductor Manufacturing 28(1), 1-12*. [doi:10.1109/tsm.2014.2364237](https://doi.org/10.1109/tsm.2014.2364237)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Real fab data; the paper uses radon and geometry features with an SVM.
- **Tier:** 3
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MFG-12_wafer_map_defect_patterns_wm_811k` (not run yet)

#### MFG-13 · Late-delivery risk (DataCo supply chain)

- **Predict:** Whether an order is delivered late (binary)
- **Data:** [DataCo Smart Supply Chain (Mendeley Data)](https://doi.org/10.17632/8gx2fvg2k6.5) · 180,519 orders x 53 · open download
- **Paper:** Constante (2019). DataCo SMART SUPPLY CHAIN FOR BIG DATA ANALYSIS. *Mendeley*. [doi:10.17632/8gx2fvg2k6.5](https://doi.org/10.17632/8gx2fvg2k6.5)
- **Paper:** Dwivedi et al. (2025). Supply Chain Analytics: A Performance Evaluation of Machine Learning, Statistical and Time-Series Models. *Baltic Journal of Modern Computing 13(2)*. [doi:10.22364/bjmc.2025.13.2.09](https://doi.org/10.22364/bjmc.2025.13.2.09)
- **Measure:** Accuracy, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Orders, shipping modes and customers of a global retailer; columns that reveal the answer must be removed.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MFG-13_late_delivery_risk_dataco_supply_chain`](projects/Manufacturing_and_Supply_Chain/MFG-13_late_delivery_risk_dataco_supply_chain/RESULTS.md) (results written)

## Agriculture

Subdomains: Seed and grain classification; Crop mapping (remote sensing); Livestock monitoring; Plant health and weeds; Food quality.

#### AGR-01 · Dry-bean variety from images

- **Predict:** Bean variety from 16 shape features of a grain image (multiclass (7))
- **Data:** [UCI 602: Dry Bean](https://archive.ics.uci.edu/dataset/602/dry+bean+dataset) · 13,611 rows x 16 features · open download
- **Paper:** Koklu and Ozkan (2020). Multiclass classification of dry beans using computer vision and machine learning techniques. *Computers and Electronics in Agriculture 174, 105507*. [doi:10.1016/j.compag.2020.105507](https://doi.org/10.1016/j.compag.2020.105507)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 13,611 grains of seven registered Turkish varieties; the paper compares MLP, SVM, kNN and decision trees.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-01_dry_bean_variety_from_images`](projects/Agriculture/AGR-01_dry_bean_variety_from_images/RESULTS.md) (results written)

#### AGR-02 · Rice variety (Cammeo vs Osmancik)

- **Predict:** Rice variety from seven morphological features (binary)
- **Data:** [UCI 545: Rice (Cammeo and Osmancik)](https://archive.ics.uci.edu/dataset/545/rice+cammeo+and+osmancik) · 3,810 rows x 7 features · open download
- **Paper:** Cinar and Koklu (2019). Classification of Rice Varieties Using Artificial Intelligence Methods. *International Journal of Intelligent Systems and Applications in Engineering 7(3), 188-194*. [doi:10.18201/ijisae.2019355381](https://doi.org/10.18201/ijisae.2019355381)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 3,810 grains photographed and measured automatically.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-02_rice_variety_cammeo_vs_osmancik`](projects/Agriculture/AGR-02_rice_variety_cammeo_vs_osmancik/RESULTS.md) (results written)

#### AGR-03 · Raisin variety (Kecimen vs Besni)

- **Predict:** Raisin variety from seven shape features (binary)
- **Data:** [UCI 850: Raisin](https://archive.ics.uci.edu/dataset/850/raisin) · 900 rows x 7 features · open download
- **Paper:** ÇINAR et al. (2020). Kuru Üzüm Tanelerinin Makine Görüşü ve Yapay Zeka Yöntemleri Kullanılarak Sınıflandırılması. *Gazi Journal of Engineering Sciences 6(3), 200-209*. [doi:10.30855/gmbd.2020.03.03](https://doi.org/10.30855/gmbd.2020.03.03)
- **Measure:** Accuracy
- **Paper reports:** "The classification achieved 85.22% with LR, 86.33% with MLP and 86.44% ... with SVM."
- **About:** 900 raisins; the three published models are close, so it is a natural CFA test.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-03_raisin_variety_kecimen_vs_besni`](projects/Agriculture/AGR-03_raisin_variety_kecimen_vs_besni/RESULTS.md) (results written)

#### AGR-04 · Pumpkin-seed variety

- **Predict:** Urgup Sivrisi vs Cercevelik seed from 12 shape features (binary)
- **Data:** [Pumpkin Seeds Dataset (Koklu)](https://www.muratkoklu.com/datasets/) · 2,500 x 12 · open download
- **Paper:** Koklu et al. (2021). The use of machine learning methods in classification of pumpkin seeds (Cucurbita pepo L.). *Genetic Resources and Crop Evolution 68(7), 2713-2726*. [doi:10.1007/s10722-021-01226-0](https://doi.org/10.1007/s10722-021-01226-0)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Another image-measured seed set from the same group, with five published models.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-04_pumpkin_seed_variety`](projects/Agriculture/AGR-04_pumpkin_seed_variety/RESULTS.md) (results written)

#### AGR-05 · Wheat-kernel variety (Seeds)

- **Predict:** Kama, Rosa or Canadian wheat from seven X-ray kernel measurements (multiclass (3))
- **Data:** [UCI 236: Seeds](https://archive.ics.uci.edu/dataset/236/seeds) · 210 rows · open download
- **Paper:** Charytanowicz et al. (2010). Complete Gradient Clustering Algorithm for Features Analysis of X-Ray Images. *Advances in Intelligent and Soft Computing, 15-24*. [doi:10.1007/978-3-642-13105-9_2](https://doi.org/10.1007/978-3-642-13105-9_2)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 210 kernels; very small, so the bootstrap intervals will be wide.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-05_wheat_kernel_variety_seeds`](projects/Agriculture/AGR-05_wheat_kernel_variety_seeds/RESULTS.md) (results written)

#### AGR-06 · Crop type from optical and radar time series

- **Predict:** Crop of a field pixel (corn, soy, wheat, canola, oats, broadleaf, peas) (multiclass (7))
- **Data:** [UCI 525: Crop mapping using fused optical-radar data set](https://archive.ics.uci.edu/dataset/525/crop+mapping+using+fused+optical+radar+data+set) · 325,834 rows x 175 features · open download
- **Paper:** Khosravi and Alavipanah (2019). A random forest-based framework for crop mapping using temporal, spectral, textural and polarimetric observations. *International Journal of Remote Sensing 40(18), 7221-7251*. [doi:10.1080/01431161.2019.1601285](https://doi.org/10.1080/01431161.2019.1601285)
- **Measure:** Overall accuracy, per-crop F-score
- **Paper reports:** "only the proposed methodology could achieve standard accuracy (F-score >=85%) for all crop types in the study area"
- **About:** 325,834 pixels near Winnipeg with RapidEye and UAVSAR features.
- **Tier:** 2
- **Folder:** `projects/Agriculture/AGR-06_crop_type_from_optical_and_radar_time_se` (not run yet)

#### AGR-07 · Cattle behaviour from collar sensors

- **Predict:** Behaviour (feeding, lying, standing, walking, ruminating, ...) from accelerometer and gyroscope windows (multiclass)
- **Data:** [Japanese Black Beef Cow Behavior Classification Dataset (Zenodo)](https://doi.org/10.5281/zenodo.5849025) · 6 cows, labelled video-synchronised IMU · open download
- **Paper:** Li et al. (2021). Data Augmentation for Inertial Sensor Data in CNNs for Cattle Behavior Classification. *IEEE Sensors Letters 5(11), 1-4*. [doi:10.1109/lsens.2021.3119056](https://doi.org/10.1109/lsens.2021.3119056)
- **Paper:** Ito et al. (2022). Japanese Black Beef Cow Behavior Classification Dataset. *Zenodo*. [doi:10.5281/zenodo.5849025](https://doi.org/10.5281/zenodo.5849025)
- **Measure:** Accuracy, macro F1 (split by cow)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Wearable IMU data; the paper studies data augmentation for CNNs.
- **Tier:** 2
- **Folder:** `projects/Agriculture/AGR-07_cattle_behaviour_from_collar_sensors` (not run yet)

#### AGR-08 · Plant disease from leaf images (PlantVillage)

- **Predict:** Crop-disease pair of a leaf photograph (multiclass (38))
- **Data:** [PlantVillage](https://github.com/spMohanty/PlantVillage-Dataset) · 54,306 images · open download
- **Paper:** Mohanty et al. (2016). Using Deep Learning for Image-Based Plant Disease Detection. *Frontiers in Plant Science 7*. [doi:10.3389/fpls.2016.01419](https://doi.org/10.3389/fpls.2016.01419)
- **Measure:** Accuracy
- **Paper reports:** "The trained model achieves an accuracy of 99.35% on a held-out test set"
- **About:** Lab images of 14 crops; near the ceiling.
- **Tier:** 3
- **Folder:** `projects/Agriculture/AGR-08_plant_disease_from_leaf_images_plantvill` (not run yet)

#### AGR-09 · Weed species (DeepWeeds)

- **Predict:** Weed species (or none) in a field photograph (multiclass (9))
- **Data:** [DeepWeeds](https://github.com/AlexOlsen/DeepWeeds) · 17,509 images · open download
- **Paper:** Olsen et al. (2019). DeepWeeds: A Multiclass Weed Species Image Dataset for Deep Learning. *Scientific Reports 9(1)*. [doi:10.1038/s41598-018-38343-3](https://doi.org/10.1038/s41598-018-38343-3)
- **Measure:** Accuracy
- **Paper reports:** "These models achieved an average classification accuracy of 95.1% and 95.7%, respectively." (Inception-v3, ResNet-50)
- **About:** Photographs from northern Australia; two published CNNs that CFA can fuse.
- **Tier:** 3
- **Folder:** `projects/Agriculture/AGR-09_weed_species_deepweeds` (not run yet)

#### AGR-10 · Wine quality from lab tests

- **Predict:** Sensory quality score of a Vinho Verde wine (regression (scores 0-10))
- **Data:** [UCI 186: Wine Quality](https://archive.ics.uci.edu/dataset/186/wine+quality) · 4,898 rows x 11 features · open download
- **Paper:** Cortez et al. (2009). Modeling wine preferences by data mining from physicochemical properties. *Decision Support Systems 47(4), 547-553*. [doi:10.1016/j.dss.2009.05.016](https://doi.org/10.1016/j.dss.2009.05.016)
- **Measure:** MAD and accuracy within 0.5 / 1.0 points
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,599 red and 4,898 white wines with 11 physicochemical measurements; the paper compares SVM, neural nets and multiple regression.
- **Tier:** 1
- **Folder:** [`projects/Agriculture/AGR-10_wine_quality_from_lab_tests`](projects/Agriculture/AGR-10_wine_quality_from_lab_tests/RESULTS.md) (results written)

#### AGR-11 · Crop yields from fourteen global crop models (GGCMI phase 1)

- **Predict:** Annual yield of maize, wheat, rice or soybean in a grid cell or country, 1981-2010 (regression)
- **Scoring systems:** Each crop model (EPIC-IIASA, GEPIC, LPJ-GUESS, LPJmL, pDSSAT, PEGASUS, CLM-Crop, ORCHIDEE-crop and others) is a ready-made scoring system for the same cells and years; the paper's own ensemble mean is the benchmark.
- **Data:** [AgMIP Global Gridded Crop Model Intercomparison phase 1 output (one Zenodo record per model and crop)](https://doi.org/10.5281/zenodo.1403203) · 14 crop models, up to 11 weather inputs, 0.5 degree global grid; 0.7 to 2 GB per model and crop · open download
- **Paper:** Müller et al. (2019). The Global Gridded Crop Model Intercomparison phase 1 simulation dataset. *Scientific Data 6(1)*. [doi:10.1038/s41597-019-0023-8](https://doi.org/10.1038/s41597-019-0023-8)
- **Measure:** Correlation and RMSE of simulated against reported yields (FAOSTAT and the Iizumi gridded yields), as in the paper's evaluation
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Process-based models that differ in their physics rather than their training data, the clearest 'different information' case in agriculture. One crop across all models is about 20 GB, so a subset (one crop, one weather input) is the practical start.
- **Tier:** 3
- **Folder:** `projects/Agriculture/AGR-11_crop_yields_from_fourteen_global_crop_mo` (not run yet)

## Others: Energy

Subdomains: Power generation; Building energy; Smart grid; Occupancy sensing; Batteries; Appliance identification (NILM); Electricity markets and load.

Multi-step projects that belong here too: MS-11 (Electricity load: forecasts fed back as inputs), MS-21 (Battery life: early warning, then cycle count).

#### ENR-01 · Combined-cycle power-plant output

- **Predict:** Full-load electrical output from temperature, pressure, humidity and exhaust vacuum (regression)
- **Data:** [UCI 294: Combined Cycle Power Plant](https://archive.ics.uci.edu/dataset/294/combined+cycle+power+plant) · 9,568 rows x 4 features · open download
- **Paper:** Tüfekci (2014). Prediction of full load electrical power output of a base load operated combined cycle power plant using machine learning methods. *International Journal of Electrical Power & Energy Systems 60, 126-140*. [doi:10.1016/j.ijepes.2014.02.027](https://doi.org/10.1016/j.ijepes.2014.02.027)
- **Measure:** MAE, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 9,568 hourly averages from a Turkish plant over six years.
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-01_combined_cycle_power_plant_output`](projects/Others/ENR-01_combined_cycle_power_plant_output/RESULTS.md) (results written)

#### ENR-02 · Building heating load

- **Predict:** Heating load (and cooling load) from eight building-shape parameters (regression)
- **Data:** [UCI 242: Energy Efficiency](https://archive.ics.uci.edu/dataset/242/energy+efficiency) · 768 rows x 8 features · open download
- **Paper:** Tsanas and Xifara (2012). Accurate quantitative estimation of energy performance of residential buildings using statistical machine learning tools. *Energy and Buildings 49, 560-567*. [doi:10.1016/j.enbuild.2012.03.003](https://doi.org/10.1016/j.enbuild.2012.03.003)
- **Measure:** MAE, MSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 768 simulated buildings; the paper compares iteratively reweighted least squares with random forests.
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-02_building_heating_load`](projects/Others/ENR-02_building_heating_load/RESULTS.md) (results written)

#### ENR-03 · Appliance energy use in a house

- **Predict:** Appliance energy (Wh) every 10 minutes from room sensors and weather (regression)
- **Data:** [UCI 374: Appliances Energy Prediction](https://archive.ics.uci.edu/dataset/374/appliances+energy+prediction) · 19,735 rows x 28 features · open download
- **Paper:** Candanedo et al. (2017). Data driven prediction models of energy use of appliances in a low-energy house. *Energy and Buildings 140, 81-97*. [doi:10.1016/j.enbuild.2017.01.083](https://doi.org/10.1016/j.enbuild.2017.01.083)
- **Measure:** RMSE, R2, MAE, MAPE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 4.5 months of a low-energy house in Belgium; a time-ordered split.
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-03_appliance_energy_use_in_a_house`](projects/Others/ENR-03_appliance_energy_use_in_a_house/RESULTS.md) (results written)

#### ENR-04 · Smart-grid stability

- **Predict:** Stable vs unstable four-node grid from reaction times, power and price elasticity (binary)
- **Data:** [UCI 471: Electrical Grid Stability Simulated Data ](https://archive.ics.uci.edu/dataset/471/electrical+grid+stability+simulated+data) · 10,000 rows x 12 features · open download
- **Paper:** Arzamasov et al. (2018). Towards Concise Models of Grid Stability. *2018 IEEE International Conference on Communications, Control, and Computing Technologies for Smart Grids (SmartGridComm), 1-6*. [doi:10.1109/smartgridcomm.2018.8587498](https://doi.org/10.1109/smartgridcomm.2018.8587498)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 10,000 simulated grids (decentral smart-grid control).
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-04_smart_grid_stability`](projects/Others/ENR-04_smart_grid_stability/RESULTS.md) (results written)

#### ENR-05 · Office occupancy detection

- **Predict:** Whether an office is occupied from light, temperature, humidity and CO2 (binary)
- **Data:** [UCI 357: Occupancy Detection ](https://archive.ics.uci.edu/dataset/357/occupancy+detection) · 20,560 rows x 6 features · open download
- **Paper:** Candanedo and Feldheim (2016). Accurate occupancy detection of an office room from light, temperature, humidity and CO 2 measurements using statistical learning models. *Energy and Buildings 112, 28-39*. [doi:10.1016/j.enbuild.2015.11.071](https://doi.org/10.1016/j.enbuild.2015.11.071)
- **Measure:** Accuracy (official training set and two test sets)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Minute-level sensor data; near the ceiling.
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-05_office_occupancy_detection`](projects/Others/ENR-05_office_occupancy_detection/RESULTS.md) (results written)

#### ENR-06 · Room occupant count

- **Predict:** Number of occupants (0-3) from light, sound, CO2, temperature and motion sensors (multiclass (4))
- **Data:** [UCI 864: Room Occupancy Estimation](https://archive.ics.uci.edu/dataset/864/room+occupancy+estimation) · 10,129 rows x 18 features · open download
- **Paper:** Singh et al. (2018). Machine Learning-Based Occupancy Estimation Using Multivariate Sensor Nodes. *2018 IEEE Globecom Workshops (GC Wkshps), 1-6*. [doi:10.1109/glocomw.2018.8644432](https://doi.org/10.1109/glocomw.2018.8644432)
- **Measure:** Accuracy, macro F1
- **Paper reports:** "Experimental results demonstrate a maximum accuracy of 98.4% and a high F1 score of 0.953 for estimating the number of occupants in the room."
- **About:** 10,129 readings over four days.
- **Tier:** 1
- **Folder:** [`projects/Others/ENR-06_room_occupant_count`](projects/Others/ENR-06_room_occupant_count/RESULTS.md) (results written)

#### ENR-07 · Battery cycle life from early cycles

- **Predict:** Number of cycles until 80% capacity, from the first 100 cycles (regression)
- **Data:** [Toyota Research Institute battery data](https://data.matr.io/1/) · 124 LFP/graphite cells · open download
- **Paper:** Severson et al. (2019). Data-driven prediction of battery cycle life before capacity degradation. *Nature Energy 4(5), 383-391*. [doi:10.1038/s41560-019-0356-8](https://doi.org/10.1038/s41560-019-0356-8)
- **Measure:** RMSE, mean percent error (official primary and secondary test sets)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Discharge-curve features from early cycles predict life before degradation shows.
- **Tier:** 2
- **Folder:** `projects/Others/ENR-07_battery_cycle_life_from_early_cycles` (not run yet)

#### ENR-08 · Appliance identification from plug-load signatures (PLAID)

- **Predict:** Appliance type from a voltage-current trajectory (multiclass (11))
- **Data:** [PLAID](https://doi.org/10.1145/2674061.2675032) · 1,074 instances of 235 appliances (2014 release) · free; link to confirm
- **Paper:** Gao et al. (2014). PLAID: a public dataset of high-resoultion electrical appliance measurements for load identification research. *Proceedings of the 1st ACM Conference on Embedded Systems for Energy-Efficient Buildings, 198-199*. [doi:10.1145/2674061.2675032](https://doi.org/10.1145/2674061.2675032)
- **Measure:** Accuracy, macro F1 (split by house)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Mitra et al. (2024). Appliance Identification via Combinatorial Fusion Analysis-Assisted Bayesian-Optimized Classifier. *IEEE Transactions on Smart Grid 15(1), 1165-1176*. [doi:10.1109/tsg.2023.3286949](https://doi.org/10.1109/tsg.2023.3286949)
- **About:** High-rate current and voltage; the lab's NILM paper fused classifiers on load-signature features.
- **Tier:** 2
- **Folder:** `projects/Others/ENR-08_appliance_identification_from_plug_load` (not run yet)

#### ENR-09 · Day-ahead electricity prices

- **Predict:** Tomorrow's 24 hourly prices from past prices and load and generation forecasts (regression (24 hourly prices))
- **Data:** [EPF benchmark (Nord Pool, PJM, EPEX BE, FR, DE)](https://github.com/jeslago/epftoolbox) · six years per market · open download
- **Paper:** Lago et al. (2021). Forecasting day-ahead electricity prices: A review of state-of-the-art algorithms, best practices and an open-access benchmark. *Applied Energy 293, 116983*. [doi:10.1016/j.apenergy.2021.116983](https://doi.org/10.1016/j.apenergy.2021.116983)
- **Measure:** MAE, rMAE, sMAPE, Diebold-Mariano tests (official test years)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The open benchmark compares LEAR and deep neural nets and their averages.
- **Tier:** 2
- **Folder:** `projects/Others/ENR-09_day_ahead_electricity_prices` (not run yet)

#### ENR-10 · Building meter readings (BDG2)

- **Predict:** Hourly electricity, chilled water, steam or hot-water meter reading (regression)
- **Data:** [Building Data Genome 2](https://github.com/buds-lab/building-data-genome-project-2) · 3,053 meters in 1,636 buildings, two years · open download
- **Paper:** Miller et al. (2020). The Building Data Genome Project 2, energy meter data from the ASHRAE Great Energy Predictor III competition. *Scientific Data 7(1)*. [doi:10.1038/s41597-020-00712-x](https://doi.org/10.1038/s41597-020-00712-x)
- **Measure:** RMSLE (as in the ASHRAE competition)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The open release of the ASHRAE Great Energy Predictor III data.
- **Tier:** 3
- **Folder:** `projects/Others/ENR-10_building_meter_readings_bdg2` (not run yet)

## Others: Environment & Climate

Subdomains: Air quality; Wildfires; Natural hazards; Land use (remote sensing); Weather forecasting; Hydrology (river flow).

#### ENV-01 · Benzene from low-cost gas sensors

- **Predict:** True benzene concentration from five metal-oxide sensor responses and weather (regression)
- **Data:** [UCI 360: Air Quality](https://archive.ics.uci.edu/dataset/360/air+quality) · 9,358 rows x 15 features · open download
- **Paper:** De Vito et al. (2008). On field calibration of an electronic nose for benzene estimation in an urban pollution monitoring scenario. *Sensors and Actuators B: Chemical 129(2), 750-757*. [doi:10.1016/j.snb.2007.09.060](https://doi.org/10.1016/j.snb.2007.09.060)
- **Measure:** MAE, RMSE (time-ordered split)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 9,358 hours of an Italian roadside station; a sensor-calibration problem.
- **Tier:** 1
- **Folder:** [`projects/Others/ENV-01_benzene_from_low_cost_gas_sensors`](projects/Others/ENV-01_benzene_from_low_cost_gas_sensors/RESULTS.md) (results written)

#### ENV-02 · Beijing PM2.5

- **Predict:** Hourly PM2.5 at the US Embassy from weather (regression)
- **Data:** [UCI 381: Beijing PM2.5](https://archive.ics.uci.edu/dataset/381/beijing+pm2+5+data) · 43,824 rows x 11 features · open download
- **Paper:** Liang et al. (2015). Assessing Beijing's PM
                    <sub>2.5</sub>
                    pollution: severity, weather impact, APEC and winter heating. *Proceedings of the Royal Society A: Mathematical, Physical and Engineering Sciences 471(2182), 20150257*. [doi:10.1098/rspa.2015.0257](https://doi.org/10.1098/rspa.2015.0257)
- **Measure:** RMSE, MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Five years of hourly data; the paper is a statistical analysis, so ours is the first predictive number on this exact set.
- **Tier:** 1
- **Folder:** [`projects/Others/ENV-02_beijing_pm2_5`](projects/Others/ENV-02_beijing_pm2_5/RESULTS.md) (results written)

#### ENV-03 · Ozone days

- **Predict:** Whether the eight-hour ozone level exceeds the limit (binary)
- **Data:** [UCI 172: Ozone Level Detection](https://archive.ics.uci.edu/dataset/172/ozone+level+detection) · 2,536 rows x 72 features · open download
- **Paper:** Zhang and Fan (2007). Forecasting skewed biased stochastic ozone days: analyses, solutions and beyond. *Knowledge and Information Systems 14(3), 299-326*. [doi:10.1007/s10115-007-0095-1](https://doi.org/10.1007/s10115-007-0095-1)
- **Measure:** AUC, F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Seven years of Houston weather; rare positive days and many inputs.
- **Tier:** 1
- **Folder:** [`projects/Others/ENV-03_ozone_days`](projects/Others/ENV-03_ozone_days/RESULTS.md) (results written)

#### ENV-04 · Forest-fire burned area (Portugal)

- **Predict:** Burned area (log scale) from weather and fire-weather indices (regression)
- **Data:** [UCI 162: Forest Fires](https://archive.ics.uci.edu/dataset/162/forest+fires) · 517 rows x 12 features · open download
- **Reference:** Cortez P., Morais A. (2007). A data mining approach to predict forest fires using meteorological data. EPIA 2007, 512-523.
- **Measure:** MAD, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 517 fires in Montesinho park; most fires are tiny, so errors are dominated by a few large ones.
- **Tier:** 1
- **Folder:** [`projects/Others/ENV-04_forest_fire_burned_area_portugal`](projects/Others/ENV-04_forest_fire_burned_area_portugal/RESULTS.md) (results written)

#### ENV-05 · Algerian forest fires

- **Predict:** Fire vs no fire on a day from weather and FWI indices (binary)
- **Data:** [UCI 547: Algerian Forest Fires](https://archive.ics.uci.edu/dataset/547/algerian+forest+fires+dataset) · 244 rows x 14 features · open download
- **Paper:** Abid and Izeboudjen (2020). Predicting Forest Fire in Algeria Using Data Mining Techniques: Case Study of the Decision Tree Algorithm. *Advances in Intelligent Systems and Computing, 363-370*. [doi:10.1007/978-3-030-36674-2_37](https://doi.org/10.1007/978-3-030-36674-2_37)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 244 days in two Algerian regions in summer 2012.
- **Tier:** 1
- **Folder:** [`projects/Others/ENV-05_algerian_forest_fires`](projects/Others/ENV-05_algerian_forest_fires/RESULTS.md) (results written)

#### ENV-06 · Earthquake building damage (Nepal 2015)

- **Predict:** Damage class (green, amber, red tag) of a building (multiclass (3))
- **Data:** [2015 Nepal earthquake building survey](https://eq2015.npc.gov.np/) · about 762,000 buildings · free; link to confirm
- **Paper:** Ghimire et al. (2022). Testing machine learning models for seismic damage prediction at a regional scale using building‐damage dataset compiled after the 2015 Gorkha Nepal earthquake. *Earthquake Spectra 38(4), 2970-2993*. [doi:10.1177/87552930221106495](https://doi.org/10.1177/87552930221106495)
- **Measure:** Accuracy, macro F1
- **Paper reports:** "For traffic-light-based damage classification (three classes ...), a mean accuracy of 0.68 is obtained."
- **About:** Building structure, age, area and location; room for CFA to help.
- **Tier:** 2
- **Folder:** `projects/Others/ENV-06_earthquake_building_damage_nepal_2015` (not run yet)

#### ENV-07 · Land use from satellite images (EuroSAT)

- **Predict:** Land-use class of a Sentinel-2 patch (multiclass (10))
- **Data:** [EuroSAT](https://github.com/phelber/EuroSAT) · 27,000 images (RGB and 13 bands) · open download
- **Paper:** Helber et al. (2019). EuroSAT: A Novel Dataset and Deep Learning Benchmark for Land Use and Land Cover Classification. *IEEE Journal of Selected Topics in Applied Earth Observations and Remote Sensing 12(7), 2217-2226*. [doi:10.1109/jstars.2019.2918242](https://doi.org/10.1109/jstars.2019.2918242)
- **Measure:** Accuracy
- **Paper reports:** "An overall classification accuracy of 98.57% was achieved with the proposed novel dataset."
- **About:** Small multispectral patches; tree models on band statistics and CNNs give very different scorers.
- **Tier:** 3
- **Folder:** `projects/Others/ENV-07_land_use_from_satellite_images_eurosat` (not run yet)

#### ENV-08 · Medium-range weather: physical and machine-learned forecasts (WeatherBench 2)

- **Predict:** 500 hPa geopotential and 850 hPa temperature 1 to 10 days ahead on a global grid (regression)
- **Scoring systems:** Forecasts of ECMWF's physical model (IFS HRES) and of machine-learned models (GraphCast, Pangu-Weather and others) for the same times and places.
- **Data:** [WeatherBench 2 (public Google Cloud bucket)](https://sites.research.google/weatherbench) · Zarr stores per model; 2020 test year; 64x32 or 240x121 grids · open download
- **Paper:** Rasp et al. (2024). WeatherBench 2: A Benchmark for the Next Generation of Data‐Driven Global Weather Models. *Journal of Advances in Modeling Earth Systems 16(6)*. [doi:10.1029/2023MS004019](https://doi.org/10.1029/2023MS004019)
- **Measure:** RMSE and anomaly correlation, area-weighted (the paper's headline scores)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Large; the coarse grid and two variables keep it to a few gigabytes.
- **Tier:** 3
- **Folder:** `projects/Others/ENV-08_medium_range_weather_physical_and_machin` (not run yet)

#### ENV-09 · River flow from five hydrological models (CAMELS basins)

- **Predict:** Daily streamflow of US catchments over 1989-1999 (the models' validation period) (regression)
- **Scoring systems:** Hydrological models built on different assumptions: SAC-SMA with Snow-17, VIC and mHM (each calibrated per basin and regionally), FUSE (three runs) and HBV (the mean of 1,000 uncalibrated runs, and of 100 calibrated runs). All use the same weather data and calibration years (1999-2008), and each was calibrated by its own group. Ready-made simulations.
- **Data:** [CAMELS benchmark model outputs (HydroShare) with observed flow](https://www.hydroshare.org/resource/474ecc37e7db45baa425cdb4fc1b61e1/) · One archive of per-basin netCDF files, 119 MB; each file holds the observed flow and every model that was calibrated for that basin · open download
- **Paper:** Kratzert et al. (2019). Towards learning universal, regional, and local hydrological behaviors via machine learning applied to large-sample datasets. *Hydrology and Earth System Sciences 23(12), 5089-5110*. [doi:10.5194/hess-23-5089-2019](https://doi.org/10.5194/hess-23-5089-2019)
- **Measure:** Nash-Sutcliffe efficiency per basin, summarised over basins, as in the paper
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper chose existing model runs so as not to bias the benchmarks; choices on each basin's earlier years, tested on the later years. Not every model was calibrated for every basin.
- **Tier:** 2
- **Folder:** [`projects/Others/ENV-09_river_flow_from_five_hydrological_models`](projects/Others/ENV-09_river_flow_from_five_hydrological_models/RESULTS.md) (results written)

#### ENV-10 · Hurricane intensity and track from many forecast models (NHC guidance)

- **Predict:** A storm's maximum wind (and its position) 24 to 120 hours ahead, against the post-season best track (regression)
- **Scoring systems:** Dozens of guidance models built differently: global and regional dynamical models (GFS, ECMWF, UKMET, HWRF and others), statistical-dynamical intensity models (SHIPS, LGEM), and NHC's consensus aids. Ready-made forecasts.
- **Data:** [National Hurricane Center ATCF archive: every guidance model's forecasts (a-decks) and the best tracks (b-decks), one file each per storm](https://ftp.nhc.noaa.gov/atcf/archive/) · Compressed text, up to a few MB per storm and season folders from the 1990s on · open download
- **Paper:** Simon et al. (2018). A Description of the Real-Time HFIP Corrected Consensus Approach (HCCA) for Tropical Cyclone Track and Intensity Guidance. *Weather and Forecasting 33(1), 37-57*. [doi:10.1175/WAF-D-17-0068.1](https://doi.org/10.1175/WAF-D-17-0068.1)
- **Measure:** Mean absolute intensity error (kt) and mean track error (km) per lead time, as in NHC verification
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** NHC's consensus aids (averages of chosen models) and the corrected consensus HCCA (weights fitted on past seasons) are the benchmarks. Choices on earlier seasons, tested on later ones.
- **Tier:** 2
- **Folder:** [`projects/Others/ENV-10_hurricane_intensity_and_track_from_many`](projects/Others/ENV-10_hurricane_intensity_and_track_from_many/RESULTS.md) (results written)

#### ENV-11 · Air pollution from several European forecast models (CAMS regional ensemble)

- **Predict:** Ozone, NO2 and PM10 at European monitoring stations, one to four days ahead (regression)
- **Scoring systems:** Chemistry-transport models from different European centres, each with its own chemistry and set-up (seven in the paper: CHIMERE, EMEP, EURAD-IM, LOTOS-EUROS, MATCH, MOCAGE, SILAM; more today). Ready-made forecasts.
- **Data:** [CAMS European air quality forecasts (Atmosphere Data Store), with the European Environment Agency's station measurements](https://ads.atmosphere.copernicus.eu/) · Gridded hourly forecasts per model and day, to be read at the stations · free account needed
- **Paper:** Marécal et al. (2015). A regional air quality forecasting system over Europe: the MACC-II daily ensemble production. *Geoscientific Model Development 8(9), 2777-2813*. [doi:10.5194/gmd-8-2777-2015](https://doi.org/10.5194/gmd-8-2777-2015)
- **Measure:** RMSE and bias at the stations, against the ensemble median
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Free account needed. The service's ensemble median is the benchmark; choices on earlier months, tested on later ones.
- **Tier:** 3
- **Folder:** `projects/Others/ENV-11_air_pollution_from_several_european_fore` (not run yet)

#### ENV-12 · Next-day earthquake forecasts from 25 models (CSEP California)

- **Predict:** Whether an earthquake of magnitude 3.95 or more occurs in a 0.1 degree cell on the next day (binary per cell and day (counts of M >= 3.95 events))
- **Scoring systems:** Each of the 25 automated models (ETAS variants, smoothed seismicity, STEP, and others from nine groups) gives a forecast rate for every cell and day; the forecasts are already in the target's units, so cfa/units.py applies.
- **Data:** [Benchmark database of ten years of prospective next-day forecasts, Collaboratory for the Study of Earthquake Predictability (Zenodo)](https://zenodo.org/records/15076187) · 25 models from 9 research groups, over 50,000 daily forecasts, August 2007 to August 2018; one 56 GB archive · open download
- **Paper:** Serafini et al. (2025). A benchmark database of ten years of prospective next-day earthquake forecasts in California from the Collaboratory for the Study of Earthquake Predictability. *Scientific Data 12(1)*. [doi:10.1038/s41597-025-05766-3](https://doi.org/10.1038/s41597-025-05766-3)
- **Measure:** The CSEP consistency and comparison tests (log likelihood per cell, information gain per earthquake); ours: the same information gain, and AUC over cells
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Prospective, not retrospective: every forecast was filed before the day it covers. The archive is a single 56 GB zip, so the project needs a decision on how much to download (one year is about 5 GB).
- **Tier:** 3
- **Folder:** `projects/Others/ENV-12_next_day_earthquake_forecasts_from_25_mo` (not run yet)

## Others: Chemistry & Materials

Subdomains: Construction materials; Materials discovery; QSAR and toxicity; Chemical sensing.

#### CHM-01 · Concrete compressive strength

- **Predict:** Compressive strength (MPa) from mix proportions and age (regression)
- **Data:** [UCI 165: Concrete Compressive Strength](https://archive.ics.uci.edu/dataset/165/concrete+compressive+strength) · 1,030 rows x 8 features · open download
- **Paper:** Yeh (1998). Modeling of strength of high-performance concrete using artificial neural networks. *Cement and Concrete Research 28(12), 1797-1808*. [doi:10.1016/s0008-8846(98)00165-3](https://doi.org/10.1016/s0008-8846(98)00165-3)
- **Measure:** RMSE, R2
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,030 high-performance concrete samples; the paper uses neural networks.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-01_concrete_compressive_strength`](projects/Others/CHM-01_concrete_compressive_strength/RESULTS.md) (results written)

#### CHM-02 · Superconductor critical temperature

- **Predict:** Critical temperature (K) from 81 composition-derived features (regression)
- **Data:** [UCI 464: Superconductivty Data](https://archive.ics.uci.edu/dataset/464/superconductivty+data) · 21,263 rows x 81 features · open download
- **Paper:** Hamidieh (2018). A data-driven statistical model for predicting the critical temperature of a superconductor. *Computational Materials Science 154, 346-354*. [doi:10.1016/j.commatsci.2018.07.052](https://doi.org/10.1016/j.commatsci.2018.07.052)
- **Measure:** RMSE, R2
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 21,263 superconductors from NIMS SuperCon; the paper uses multiple regression and XGBoost.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-02_superconductor_critical_temperature`](projects/Others/CHM-02_superconductor_critical_temperature/RESULTS.md) (results written)

#### CHM-03 · Ready biodegradability (QSAR)

- **Predict:** Readily vs not readily biodegradable chemical from 41 molecular descriptors (binary)
- **Data:** [UCI 254: QSAR biodegradation](https://archive.ics.uci.edu/dataset/254/qsar+biodegradation) · 1,055 rows · open download
- **Paper:** Mansouri et al. (2013). Quantitative Structure–Activity Relationship Models for Ready Biodegradability of Chemicals. *Journal of Chemical Information and Modeling 53(4), 867-878*. [doi:10.1021/ci4000213](https://doi.org/10.1021/ci4000213)
- **Measure:** Balanced accuracy, sensitivity, specificity
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,055 chemicals; the paper builds consensus models from several classifiers.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-03_ready_biodegradability_qsar`](projects/Others/CHM-03_ready_biodegradability_qsar/RESULTS.md) (results written)

#### CHM-04 · Fish acute toxicity (LC50)

- **Predict:** LC50 for the fathead minnow from six molecular descriptors (regression)
- **Data:** [UCI 504: QSAR fish toxicity](https://archive.ics.uci.edu/dataset/504/qsar+fish+toxicity) · 908 rows · open download
- **Paper:** Cassotti et al. (2015). A similarity-based QSAR model for predicting acute toxicity towards the fathead minnow (<i>Pimephales promelas</i>). *SAR and QSAR in Environmental Research 26(3), 217-243*. [doi:10.1080/1062936x.2015.1018938](https://doi.org/10.1080/1062936x.2015.1018938)
- **Measure:** R2, RMSE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 908 chemicals; the paper uses a similarity-based (kNN) QSAR model.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-04_fish_acute_toxicity_lc50`](projects/Others/CHM-04_fish_acute_toxicity_lc50/RESULTS.md) (results written)

#### CHM-05 · Gas identity under sensor drift

- **Predict:** Which of six gases from 128 features of a 16-sensor array (multiclass (6))
- **Data:** [UCI 224: Gas Sensor Array Drift Dataset](https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset) · 13,910 rows · open download
- **Paper:** Vergara et al. (2012). Chemical gas sensor drift compensation using classifier ensembles. *Sensors and Actuators B: Chemical 166-167, 320-329*. [doi:10.1016/j.snb.2012.01.074](https://doi.org/10.1016/j.snb.2012.01.074)
- **Measure:** Accuracy on later batches (train on earlier ones)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 36 months of measurements in 10 batches; the paper's answer to drift is a classifier ensemble.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-05_gas_identity_under_sensor_drift`](projects/Others/CHM-05_gas_identity_under_sensor_drift/RESULTS.md) (results written)

#### CHM-06 · Experimental band gap from composition

- **Predict:** Measured band gap (eV) of an inorganic compound from its formula (regression)
- **Data:** [Matbench matbench_expt_gap](https://matbench.materialsproject.org/) · 4,604 compositions · open download
- **Paper:** Zhuo et al. (2018). Predicting the Band Gaps of Inorganic Solids by Machine Learning. *The Journal of Physical Chemistry Letters 9(7), 1668-1673*. [doi:10.1021/acs.jpclett.8b00124](https://doi.org/10.1021/acs.jpclett.8b00124)
- **Paper:** Dunn et al. (2020). Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm. *npj Computational Materials 6(1)*. [doi:10.1038/s41524-020-00406-3](https://doi.org/10.1038/s41524-020-00406-3)
- **Measure:** MAE (Matbench five-fold protocol)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Composition features (element statistics) feed the models; Matbench keeps a public leaderboard.
- **Tier:** 2
- **Folder:** `projects/Others/CHM-06_experimental_band_gap_from_composition` (not run yet)

#### CHM-07 · Steel yield strength from composition

- **Predict:** Yield strength (MPa) of a steel from its alloying elements (regression)
- **Data:** [Matbench matbench_steels](https://matbench.materialsproject.org/) · 312 alloys · open download
- **Paper:** Dunn et al. (2020). Benchmarking materials property prediction methods: the Matbench test set and Automatminer reference algorithm. *npj Computational Materials 6(1)*. [doi:10.1038/s41524-020-00406-3](https://doi.org/10.1038/s41524-020-00406-3)
- **Measure:** MAE (Matbench five-fold protocol)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The smallest Matbench task; strong variance between folds.
- **Tier:** 2
- **Folder:** `projects/Others/CHM-07_steel_yield_strength_from_composition` (not run yet)

#### CHM-08 · Aqueous solubility (ESOL)

- **Predict:** Log solubility in water from molecular structure (regression)
- **Data:** [ESOL / Delaney (MoleculeNet)](https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/delaney-processed.csv) · 1,128 molecules · open download
- **Paper:** Delaney (2004). ESOL:  Estimating Aqueous Solubility Directly from Molecular Structure. *Journal of Chemical Information and Computer Sciences 44(3), 1000-1005*. [doi:10.1021/ci034243x](https://doi.org/10.1021/ci034243x)
- **Paper:** Wu et al. (2018). MoleculeNet: a benchmark for molecular machine learning. *Chemical Science 9(2), 513-530*. [doi:10.1039/c7sc02664a](https://doi.org/10.1039/c7sc02664a)
- **Measure:** RMSE (MoleculeNet random and scaffold splits)
- **Paper reports:** Wu et al. 2018 (MoleculeNet) Table 8, ESOL test RMSE on an 80/10/10 random split averaged over three runs: MPNN 0.58, Weave 0.61, DAG 0.82, graph convolution 0.97, XGBoost 0.99 (best conventional), random forest 1.07, multitask 1.12, kernel ridge 1.53; Delaney 2004 quotes 0.52 for his own equation under cross-validation
- **About:** Delaney's simple linear model is the classic baseline.
- **Tier:** 2
- **Folder:** `projects/Others/CHM-08_aqueous_solubility_esol` (not run yet)

#### CHM-09 · Perovskite crystal formation

- **Predict:** Whether a metal-halide perovskite forms large crystals from synthesis conditions (binary)
- **Data:** [ESCALATE / RAPID high-throughput perovskite data](https://doi.org/10.1021/acs.jcim.0c01307) · several thousand experiments · free; link to confirm
- **Paper:** Tang et al. (2021). Improving Data and Prediction Quality of High-Throughput Perovskite Synthesis with Model Fusion. *Journal of Chemical Information and Modeling 61(4), 1593-1602*. [doi:10.1021/acs.jcim.0c01307](https://doi.org/10.1021/acs.jcim.0c01307)
- **Measure:** Precision, accuracy
- **Paper reports:** "The best combination models outperform the best individual models by 3.9 percentage points in precision." (lab CFA paper)
- **CFA already published:** Tang et al. (2021). Improving Data and Prediction Quality of High-Throughput Perovskite Synthesis with Model Fusion. *Journal of Chemical Information and Modeling 61(4), 1593-1602*. [doi:10.1021/acs.jcim.0c01307](https://doi.org/10.1021/acs.jcim.0c01307)
- **About:** The lab's CFA paper on robotic synthesis data; access to the exact data must be confirmed.
- **Tier:** 3
- **Folder:** `projects/Others/CHM-09_perovskite_crystal_formation` (not run yet)

#### CHM-10 · Crystal stability from many machine-learned energy models (Matbench Discovery)

- **Predict:** Formation energy per atom (eV/atom) of a WBM candidate crystal, and whether it is on the convex hull (regression)
- **Scoring systems:** 82 published model variants, retrained and submitted by their own authors: universal interatomic potentials relaxed to a structure (MACE, CHGNet, M3GNet, SevenNet, GRACE, MatterSim, eSEN, EquiformerV2, Orb, DPA-3, ALIGNN-FF and more), graph networks on the unrelaxed structure (CGCNN, MEGNet, ALIGNN), a Bayesian optimiser (BOWSR), a random forest on Voronoi fingerprints, and a composition-only transformer (Wrenformer). Each submitted one predicted energy per material.
- **Data:** [Matbench Discovery: every submitted model's predicted formation energy for each of the WBM test materials, with the DFT ground truth](https://figshare.com/articles/dataset/Matbench_Discovery_-_Model_Predictions_for_Discovery/28187990) · 248,466 materials x 82 model variants (20 million predictions), 129 MB gzipped; ground truth 13 MB · open download
- **Paper:** Anon. (2025). A framework to evaluate machine learning crystal stability predictions. **. [doi:10.1038/s42256-025-01055-1](https://doi.org/10.1038/s42256-025-01055-1)
- **Measure:** The benchmark's own: F1 of the stability decision (predicted energy above the hull below zero) and MAE of the formation energy in eV/atom; ours: MAE, with the stability F1 and the discovery acceleration factor beside it
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The largest set of ready-made scoring systems in the catalogue after ProteinGym: 82 systems, all predicting the same physical quantity in the same units, with a live leaderboard to compare against. The models differ in kind, not only in training data, so cognitive diversity should be real. Three models have diverged relaxations (19 predictions beyond 100 eV/atom out of 20 million), which is itself a test of whether the selection drops a broken system.
- **Tier:** 1
- **Folder:** [`projects/Others/CHM-10_crystal_stability_from_many_machine_lear`](projects/Others/CHM-10_crystal_stability_from_many_machine_lear/RESULTS.md) (results written)

## Others: Physics & Astronomy

Subdomains: Particle physics; Astroparticle and radio astronomy; Optical astronomy; Gravitational waves.

#### PHY-01 · Higgs boson signal vs background

- **Predict:** Signal process vs background from 21 low-level and 7 high-level kinematic features (binary)
- **Data:** [UCI 280: HIGGS](https://archive.ics.uci.edu/dataset/280/higgs) · 11,000,000 rows · open download
- **Paper:** Baldi et al. (2014). Searching for exotic particles in high-energy physics with deep learning. *Nature Communications 5(1)*. [doi:10.1038/ncomms5308](https://doi.org/10.1038/ncomms5308)
- **Measure:** AUC (last 500,000 events as test, as in the paper)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 11 million simulated collisions; GPU models (XGBoost, MLP) make it fast.
- **Tier:** 2
- **Folder:** `projects/Others/PHY-01_higgs_boson_signal_vs_background` (not run yet)

#### PHY-02 · Gamma vs hadron showers (MAGIC telescope)

- **Predict:** Gamma-ray vs hadron shower from 10 image parameters (binary)
- **Data:** [UCI 159: MAGIC Gamma Telescope](https://archive.ics.uci.edu/dataset/159/magic+gamma+telescope) · 19,020 rows x 10 features · open download
- **Paper:** Bock et al. (2004). Methods for multidimensional event classification: a case study using images from a Cherenkov gamma-ray telescope. *Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment 516(2-3), 511-528*. [doi:10.1016/j.nima.2003.08.157](https://doi.org/10.1016/j.nima.2003.08.157)
- **Measure:** AUC; hadron acceptance at fixed gamma acceptance
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 19,020 simulated Cherenkov-telescope images; the paper compares many classifiers.
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-02_gamma_vs_hadron_showers_magic_telescope`](projects/Others/PHY-02_gamma_vs_hadron_showers_magic_telescope/RESULTS.md) (results written)

#### PHY-03 · Pulsar candidates (HTRU2)

- **Predict:** Real pulsar vs noise from eight profile and DM-curve statistics (binary)
- **Data:** [UCI 372: HTRU2](https://archive.ics.uci.edu/dataset/372/htru2) · 17,898 rows x 8 features · open download
- **Paper:** Lyon et al. (2016). Fifty years of pulsar candidate selection: from simple filters to a new principled real-time classification approach. *Monthly Notices of the Royal Astronomical Society 459(1), 1104-1123*. [doi:10.1093/mnras/stw656](https://doi.org/10.1093/mnras/stw656)
- **Measure:** Recall, false-positive rate, G-mean
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 17,898 candidates, 9% real; the paper proposes a fast tree for streams.
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-03_pulsar_candidates_htru2`](projects/Others/PHY-03_pulsar_candidates_htru2/RESULTS.md) (results written)

#### PHY-04 · Radar returns from the ionosphere

- **Predict:** Good vs bad radar return from 34 pulse features (binary)
- **Data:** [UCI 52: Ionosphere](https://archive.ics.uci.edu/dataset/52/ionosphere) · 351 rows x 34 features · open download
- **Paper:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **Reference:** Sigillito V.G., Wing S.P., Hutton L.V., Baker K.B. (1989). Classification of radar returns from the ionosphere using neural networks. Johns Hopkins APL Technical Digest 10(3), 262-266.
- **Measure:** Accuracy (as in Xu et al.)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)
- **About:** 351 returns from Goose Bay, Labrador; one of the four benchmarks of the selection paper.
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-04_radar_returns_from_the_ionosphere`](projects/Others/PHY-04_radar_returns_from_the_ionosphere/RESULTS.md) (results written)

#### PHY-05 · Neutrino events (MiniBooNE)

- **Predict:** Electron-neutrino signal vs background from 50 particle-ID variables (binary)
- **Data:** [UCI 199: MiniBooNE particle identification](https://archive.ics.uci.edu/dataset/199/miniboone+particle+identification) · 130,065 rows · open download
- **Paper:** Roe et al. (2005). Boosted decision trees as an alternative to artificial neural networks for particle identification. *Nuclear Instruments and Methods in Physics Research Section A: Accelerators, Spectrometers, Detectors and Associated Equipment 543(2-3), 577-584*. [doi:10.1016/j.nima.2004.12.018](https://doi.org/10.1016/j.nima.2004.12.018)
- **Measure:** Background kept at fixed signal efficiency; AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 130,065 events; the paper shows boosted trees beating neural nets.
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-05_neutrino_events_miniboone`](projects/Others/PHY-05_neutrino_events_miniboone/RESULTS.md) (results written)

#### PHY-06 · Star, galaxy or quasar (SDSS)

- **Predict:** Object class from five-band photometry and redshift (multiclass (3))
- **Data:** [SDSS DR17 stellar classification](https://skyserver.sdss.org/) · 100,000 objects (Kaggle extract of DR17) · free; link to confirm
- **Paper:** Clarke et al. (2020). Identifying galaxies, quasars, and stars with machine learning: A new catalogue of classifications for 111 million SDSS sources without spectra. *Astronomy & Astrophysics 639, A84*. [doi:10.1051/0004-6361/201936770](https://doi.org/10.1051/0004-6361/201936770)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Clarke et al. classify 111 million SDSS sources with random forests; comparisons are approximate (different release).
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-06_star_galaxy_or_quasar_sdss`](projects/Others/PHY-06_star_galaxy_or_quasar_sdss/RESULTS.md) (results written)

#### PHY-07 · Kepler planet candidates

- **Predict:** Planet candidate vs false positive from transit and stellar parameters (binary)
- **Data:** [NASA Exoplanet Archive, Kepler cumulative KOI table](https://exoplanetarchive.ipac.caltech.edu/) · about 9,500 objects of interest · open download
- **Paper:** McCauliff et al. (2015). AUTOMATIC CLASSIFICATION OF
                    <i>KEPLER</i>
                    PLANETARY TRANSIT CANDIDATES. *The Astrophysical Journal 806(1), 6*. [doi:10.1088/0004-637x/806/1/6](https://doi.org/10.1088/0004-637x/806/1/6)
- **Measure:** Error rate
- **Paper reports:** "We are able to achieve an overall error rate of 5.85% and an error rate for classifying exoplanets candidates of 2.81%."
- **About:** The Autovetter paper used a random forest; vetting labels from the Kepler team.
- **Tier:** 1
- **Folder:** [`projects/Others/PHY-07_kepler_planet_candidates`](projects/Others/PHY-07_kepler_planet_candidates/RESULTS.md) (results written)

#### PHY-08 · Galaxy morphology (Galaxy10 DECaLS)

- **Predict:** Morphology class of a galaxy image (multiclass (10))
- **Data:** [Galaxy10 DECaLS (astroNN)](https://astronn.readthedocs.io/en/latest/galaxy10.html) · 17,736 images of 256 x 256 · open download
- **Paper:** Walmsley et al. (2021). Galaxy Zoo DECaLS: Detailed visual morphology measurements from volunteers and deep learning for 314 000 galaxies. *Monthly Notices of the Royal Astronomical Society 509(3), 3966-3988*. [doi:10.1093/mnras/stab2093](https://doi.org/10.1093/mnras/stab2093)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Labels from Galaxy Zoo volunteers; CNNs of different families are the scorers.
- **Tier:** 3
- **Folder:** `projects/Others/PHY-08_galaxy_morphology_galaxy10_decals` (not run yet)

#### PHY-09 · Top-quark jet tagging

- **Predict:** Top-quark jet vs QCD jet from constituent four-momenta (binary)
- **Data:** [Top Quark Tagging Reference Dataset](https://zenodo.org/records/2603256) · 1.2 million train + 400,000 test jets · open download
- **Paper:** Kasieczka et al. (2019). The Machine Learning landscape of top taggers. *SciPost Physics 7(1)*. [doi:10.21468/scipostphys.7.1.014](https://doi.org/10.21468/scipostphys.7.1.014)
- **Measure:** AUC, background rejection at 30% signal efficiency
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper compares many taggers and finds that combining them helps: a direct test for CFA.
- **Tier:** 3
- **Folder:** `projects/Others/PHY-09_top_quark_jet_tagging` (not run yet)

#### PHY-10 · LIGO glitch classes (Gravity Spy)

- **Predict:** Glitch class of a detector time-frequency image (multiclass (22))
- **Data:** [Gravity Spy training set](https://zenodo.org/records/1476551) · about 8,000 labelled glitches · free; link to confirm
- **Paper:** Zevin et al. (2017). Gravity Spy: integrating advanced LIGO detector characterization, machine learning, and citizen science. *Classical and Quantum Gravity 34(6), 064003*. [doi:10.1088/1361-6382/aa5cea](https://doi.org/10.1088/1361-6382/aa5cea)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Citizen-science labels of noise transients in LIGO.
- **Tier:** 3
- **Folder:** `projects/Others/PHY-10_ligo_glitch_classes_gravity_spy` (not run yet)

## Others: Education

Subdomains: Student performance; Dropout and retention; Online learning; Knowledge tracing.

Multi-step projects that belong here too: MS-30 (Weekly early warning in online courses (OULAD)).

#### EDU-01 · Secondary-school final grade (Portugal)

- **Predict:** Final mathematics grade G3 (0-20) (regression (and pass/fail))
- **Data:** [UCI 320: Student Performance](https://archive.ics.uci.edu/dataset/320/student+performance) · 649 rows x 30 features · open download
- **Reference:** Cortez P., Silva A. (2008). Using data mining to predict secondary school student performance. FUBUTEC 2008, 5-12.
- **Measure:** RMSE (regression), PCC (pass/fail and five-level)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Two schools, demographic, social and school features; with and without the earlier grades G1 and G2.
- **Tier:** 1
- **Folder:** [`projects/Others/EDU-01_secondary_school_final_grade_portugal`](projects/Others/EDU-01_secondary_school_final_grade_portugal/RESULTS.md) (results written)

#### EDU-02 · University dropout and academic success

- **Predict:** Dropout, still enrolled or graduate at the end of the normal course length (multiclass (3))
- **Data:** [UCI 697: Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success) · 4,424 rows x 36 features · open download
- **Paper:** Martins et al. (2021). Early Prediction of student’s Performance in Higher Education: A Case Study. *Advances in Intelligent Systems and Computing, 166-175*. [doi:10.1007/978-3-030-72657-7_16](https://doi.org/10.1007/978-3-030-72657-7_16)
- **Measure:** F1, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 4,424 students of a Portuguese polytechnic with enrolment and first-year results.
- **Tier:** 1
- **Folder:** [`projects/Others/EDU-02_university_dropout_and_academic_success`](projects/Others/EDU-02_university_dropout_and_academic_success/RESULTS.md) (results written)

#### EDU-03 · Online course outcome (OULAD)

- **Predict:** Pass vs fail or withdraw in an Open University module (binary)
- **Data:** [Open University Learning Analytics Dataset](https://analyse.kmi.open.ac.uk/open_dataset) · 32,593 students, 10 million clickstream rows · open download
- **Paper:** Kuzilek et al. (2017). Open University Learning Analytics dataset. *Scientific Data 4(1)*. [doi:10.1038/sdata.2017.171](https://doi.org/10.1038/sdata.2017.171)
- **Measure:** AUC, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Demographics, assessments and virtual-learning clicks are joined into features first.
- **Tier:** 2
- **Folder:** `projects/Others/EDU-03_online_course_outcome_oulad` (not run yet)

#### EDU-04 · Student performance level (xAPI-Edu)

- **Predict:** Low, middle or high performance from behaviour in a learning platform (multiclass (3))
- **Data:** [xAPI-Edu-Data (Kaggle)](https://www.kaggle.com/datasets/aljarah/xAPI-Edu-Data) · 480 x 16 · free account needed
- **Paper:** Amrieh et al. (2016). Mining Educational Data to Predict Student’s academic Performance using Ensemble Methods. *International Journal of Database Theory and Application 9(8), 119-136*. [doi:10.14257/ijdta.2016.9.8.13](https://doi.org/10.14257/ijdta.2016.9.8.13)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Raised hands, resources visited, discussions and absences; the paper uses ensembles.
- **Tier:** 1
- **Folder:** `projects/Others/EDU-04_student_performance_level_xapi_edu` (not run yet)

#### EDU-05 · Next answer correctness (ASSISTments 2009)

- **Predict:** Whether a student answers the next problem correctly (binary)
- **Data:** [ASSISTments 2009-2010 skill builder](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data) · about 340,000 answers of 4,200 students · open download
- **Paper:** Feng et al. (2009). Addressing the assessment challenge with an online system that tutors as it assesses. *User Modeling and User-Adapted Interaction 19(3), 243-266*. [doi:10.1007/s11257-009-9063-7](https://doi.org/10.1007/s11257-009-9063-7)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Sequences of answers per skill; models range from logistic (PFA-style) to recurrent nets.
- **Tier:** 2
- **Folder:** `projects/Others/EDU-05_next_answer_correctness_assistments_2009` (not run yet)

## Others: Social Science & Public Policy

Subdomains: Income and census; Crime and justice; Social behaviour; Media popularity.

#### SOC-01 · Income above $50K (Adult census)

- **Predict:** Whether a person earns more than $50,000 a year (binary)
- **Data:** [UCI 2: Adult](https://archive.ics.uci.edu/dataset/2/adult) · 48,842 rows x 14 features · open download
- **Reference:** Kohavi R. (1996). Scaling up the accuracy of naive-Bayes classifiers: a decision-tree hybrid. Proc. KDD-96, 202-207.
- **Measure:** Accuracy (official train/test files)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 48,842 people from the 1994 US census.
- **Tier:** 1
- **Folder:** [`projects/Others/SOC-01_income_above_50k_adult_census`](projects/Others/SOC-01_income_above_50k_adult_census/RESULTS.md) (results written)

#### SOC-02 · Violent crime rate of US communities

- **Predict:** Violent crimes per population of a community (regression)
- **Data:** [UCI 183: Communities and Crime](https://archive.ics.uci.edu/dataset/183/communities+and+crime) · 1,994 rows x 127 features · open download
- **Paper:** Redmond and Baveja (2002). A data-driven software tool for enabling cooperative information sharing among police departments. *European Journal of Operational Research 141(3), 660-678*. [doi:10.1016/s0377-2217(01)00264-8](https://doi.org/10.1016/s0377-2217(01)00264-8)
- **Measure:** RMSE, MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,994 communities with 122 socio-economic and policing features (normalised).
- **Tier:** 1
- **Folder:** [`projects/Others/SOC-02_violent_crime_rate_of_us_communities`](projects/Others/SOC-02_violent_crime_rate_of_us_communities/RESULTS.md) (results written)

#### SOC-03 · Two-year recidivism (COMPAS)

- **Predict:** Re-arrest within two years of a defendant in Broward County (binary)
- **Data:** [ProPublica COMPAS analysis data](https://github.com/propublica/compas-analysis) · 7,214 defendants · open download
- **Paper:** Dressel and Farid (2018). The accuracy, fairness, and limits of predicting recidivism. *Science Advances 4(1)*. [doi:10.1126/sciadv.aao5580](https://doi.org/10.1126/sciadv.aao5580)
- **Measure:** Accuracy, AUC, false-positive rates by race
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Dressel and Farid compare COMPAS with untrained people and a two-feature logistic model.
- **Tier:** 1
- **Folder:** [`projects/Others/SOC-03_two_year_recidivism_compas`](projects/Others/SOC-03_two_year_recidivism_compas/RESULTS.md) (results written)

#### SOC-04 · Speed-dating decisions

- **Predict:** Whether a speed-dating pair matches (binary)
- **Data:** [OpenML 40536](https://www.openml.org/d/40536) · open download
- **Paper:** Fisman et al. (2006). Gender Differences in Mate Selection: Evidence From a Speed Dating Experiment. *The Quarterly Journal of Economics 121(2), 673-697*. [doi:10.1162/qjec.2006.121.2.673](https://doi.org/10.1162/qjec.2006.121.2.673)
- **Measure:** AUC, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Columbia University experiment, 2002-2004, with ratings of attributes and preferences.
- **Tier:** 1
- **Folder:** [`projects/Others/SOC-04_speed_dating_decisions`](projects/Others/SOC-04_speed_dating_decisions/RESULTS.md) (results written)

#### SOC-05 · Online news popularity (Mashable)

- **Predict:** Whether an article gets at least 1,400 shares (binary)
- **Data:** [UCI 332: Online News Popularity](https://archive.ics.uci.edu/dataset/332/online+news+popularity) · 39,797 rows x 58 features · open download
- **Paper:** Fernandes et al. (2015). A Proactive Intelligent Decision Support System for Predicting the Popularity of Online News. *Lecture Notes in Computer Science, 535-546*. [doi:10.1007/978-3-319-23485-4_53](https://doi.org/10.1007/978-3-319-23485-4_53)
- **Measure:** Accuracy, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 39,644 articles with keyword, topic, sentiment and timing features.
- **Tier:** 1
- **Folder:** [`projects/Others/SOC-05_online_news_popularity_mashable`](projects/Others/SOC-05_online_news_popularity_mashable/RESULTS.md) (results written)

#### SOC-06 · Income from the American Community Survey (Folktables)

- **Predict:** Whether income exceeds $50,000 (ACSIncome, California 2018) (binary)
- **Data:** [Folktables ACSIncome](https://github.com/socialfoundations/folktables) · 195,665 people (California) · open download
- **Paper:** Ding et al. (2021). Retiring Adult: New Datasets for Fair Machine Learning. *arXiv preprint arXiv:2108.04884*. [arXiv:2108.04884](https://arxiv.org/abs/2108.04884)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The modern replacement for Adult, built from census microdata; useful to see whether a CFA gain on Adult carries over.
- **Tier:** 2
- **Folder:** `projects/Others/SOC-06_income_from_the_american_community_surve` (not run yet)

## Others: Language & Text

Subdomains: Sentiment; Topic classification; Misinformation and hate speech; Emotion; Sustainable Development Goals text; Information retrieval (ranking); Machine translation evaluation; Question answering (language models).

Multi-step projects that belong here too: MS-26 (Rank fusion of passage retrievers (MS MARCO)).

#### TXT-01 · Movie-review sentiment (IMDb)

- **Predict:** Positive vs negative movie review (binary)
- **Data:** [Large Movie Review Dataset](https://ai.stanford.edu/~amaas/data/sentiment/) · 25,000 train + 25,000 test reviews · open download
- **Paper:** Patten et al. (2025). Enhancing Sentiment Classification with Machine Learning and Combinatorial Fusion. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 74-81*. [doi:10.1109/picom68402.2025.00016](https://doi.org/10.1109/picom68402.2025.00016)
- **Reference:** Maas A.L., Daly R.E., Pham P.T., Huang D., Ng A.Y., Potts C. (2011). Learning word vectors for sentiment analysis. ACL-HLT 2011, 142-150.
- **Measure:** Accuracy (official test set)
- **Paper reports:** Lab CFA paper: "achieving state-of-the-art accuracy on the IMDB sentiment analysis dataset of 97.072%"
- **CFA already published:** Patten et al. (2025). Enhancing Sentiment Classification with Machine Learning and Combinatorial Fusion. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 74-81*. [doi:10.1109/picom68402.2025.00016](https://doi.org/10.1109/picom68402.2025.00016)
- **About:** The lab's Patten et al. paper (figure style used in our plots) fused diverse models here.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-01_movie_review_sentiment_imdb` (not run yet)

#### TXT-02 · Tweet sentiment (Sentiment140)

- **Predict:** Positive vs negative tweet (labels from emoticons) (binary)
- **Data:** [Sentiment140](http://help.sentiment140.com/for-students) · 1.6 million tweets + 498 hand-labelled test tweets · open download
- **Paper:** Ho et al. (2019). Sentiment Analysis on Tweets Using Machine Learning and Combinatorial Fusion. *2019 IEEE Intl Conf on Dependable, Autonomic and Secure Computing, Intl Conf on Pervasive Intelligence and Computing, Intl Conf on Cloud and Big Data Computing, Intl Conf on Cyber Science and Technology Congress (DASC/PiCom/CBDCom/CyberSciTech), 1066-1071*. [doi:10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191](https://doi.org/10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191)
- **Reference:** Go A., Bhayani R., Huang L. (2009). Twitter sentiment classification using distant supervision. CS224N project report, Stanford University.
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Ho et al. (2019). Sentiment Analysis on Tweets Using Machine Learning and Combinatorial Fusion. *2019 IEEE Intl Conf on Dependable, Autonomic and Secure Computing, Intl Conf on Pervasive Intelligence and Computing, Intl Conf on Cloud and Big Data Computing, Intl Conf on Cyber Science and Technology Congress (DASC/PiCom/CBDCom/CyberSciTech), 1066-1071*. [doi:10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191](https://doi.org/10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191)
- **About:** The lab's 2019 paper fused logistic regression, naive Bayes, perceptron, random forest and SVM on tweets (data set to confirm).
- **Tier:** 2
- **Folder:** `projects/Others/TXT-02_tweet_sentiment_sentiment140` (not run yet)

#### TXT-03 · News topic (AG News)

- **Predict:** World, sports, business or science/technology (multiclass (4))
- **Data:** [AG News](https://huggingface.co/datasets/fancyzhx/ag_news) · 120,000 train + 7,600 test · open download
- **Paper:** Zhang et al. (2015). Character-level Convolutional Networks for Text Classification. *arXiv preprint arXiv:1509.01626*. [arXiv:1509.01626](https://arxiv.org/abs/1509.01626)
- **Measure:** Test error
- **Paper reports:** Zhang et al. 2015 Table 4, test error on AG News: word n-grams with TF-IDF 7.64% (their best), n-grams 7.96%, best character network (large, lookup table) 8.55%, large word2vec convolutional 9.92%, bag of words with TF-IDF 10.36%, large character convolutional 12.82%, LSTM 13.94%
- **About:** Classical (TF-IDF) and neural text models give very different scorers.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-03_news_topic_ag_news` (not run yet)

#### TXT-04 · Truthfulness of political statements (LIAR)

- **Predict:** PolitiFact label from pants-on-fire to true (multiclass (6))
- **Data:** [LIAR](https://www.cs.ucsb.edu/~william/data/liar_dataset.zip) · 12,836 statements (official splits) · open download
- **Paper:** Wang (2017). "Liar, Liar Pants on Fire": A New Benchmark Dataset for
            Fake News Detection. *Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics (Volume 2: Short Papers), 422-426*. [doi:10.18653/v1/p17-2067](https://doi.org/10.18653/v1/p17-2067)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A hard task (published accuracies near 27%), so there is room for fusion to help.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-04_truthfulness_of_political_statements_lia` (not run yet)

#### TXT-05 · Drug-review sentiment

- **Predict:** Negative, neutral or positive rating of a patient's drug review (multiclass (3))
- **Data:** [UCI 461: Drug Reviews (Druglib.com)](https://archive.ics.uci.edu/dataset/461/drug+review+dataset+druglib+com) · 4,143 rows x 8 features · open download
- **Paper:** Gräßer et al. (2018). Aspect-Based Sentiment Analysis of Drug Reviews Applying Cross-Domain and Cross-Data Learning. *Proceedings of the 2018 International Conference on Digital Health, 121-125*. [doi:10.1145/3194658.3194677](https://doi.org/10.1145/3194658.3194677)
- **Measure:** Accuracy, Cohen's kappa
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 4,143 Druglib.com reviews; the paper's larger Drugs.com set (215,063 reviews, UCI 462) is no longer served by UCI.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-05_drug_review_sentiment` (not run yet)

#### TXT-06 · Sustainable Development Goal of a text (OSDG)

- **Predict:** Which SDG a paragraph is about (multiclass (16))
- **Data:** [OSDG Community Dataset](https://doi.org/10.5281/zenodo.5550238) · about 40,000 paragraphs · open download
- **Paper:** OSDG et al. (2021). OSDG Community Dataset (OSDG-CD). *Zenodo*. [doi:10.5281/zenodo.5550238](https://doi.org/10.5281/zenodo.5550238)
- **Paper:** Xu et al. (2025). Enhancing SDG-Text Classification with Combinatorial Fusion Analysis and Generative AI. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 58-65*. [doi:10.1109/picom68402.2025.00014](https://doi.org/10.1109/picom68402.2025.00014)
- **Paper:** Hsu et al. (2022). Improving SDG Classification Precision Using Combinatorial Fusion. *Sensors 22(3), 1067*. [doi:10.3390/s22031067](https://doi.org/10.3390/s22031067)
- **Measure:** Accuracy
- **Paper reports:** Lab CFA paper: "The CFA technique achieves 96.73% performance, outperforming the best individual model."
- **CFA already published:** Xu et al. (2025). Enhancing SDG-Text Classification with Combinatorial Fusion Analysis and Generative AI. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 58-65*. [doi:10.1109/picom68402.2025.00014](https://doi.org/10.1109/picom68402.2025.00014); Hsu et al. (2022). Improving SDG Classification Precision Using Combinatorial Fusion. *Sensors 22(3), 1067*. [doi:10.3390/s22031067](https://doi.org/10.3390/s22031067)
- **About:** Volunteer-validated SDG labels; the lab's SDG papers fused topic models and classifiers.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-06_sustainable_development_goal_of_a_text_o` (not run yet)

#### TXT-07 · Hate speech vs offensive language

- **Predict:** Hate speech, offensive only, or neither (multiclass (3))
- **Data:** [Davidson et al. tweets](https://github.com/t-davidson/hate-speech-and-offensive-language) · 24,783 tweets · open download
- **Paper:** Davidson et al. (2017). Automated Hate Speech Detection and the Problem of Offensive Language. *Proceedings of the International AAAI Conference on Web and Social Media 11(1), 512-515*. [doi:10.1609/icwsm.v11i1.14955](https://doi.org/10.1609/icwsm.v11i1.14955)
- **Measure:** Precision, recall, F1
- **Paper reports:** Davidson et al. 2017: overall precision 0.91, recall 0.90, F1 0.90 (5-fold cross-validation); for the hate class alone precision 0.44, recall 0.61
- **About:** Crowd-labelled tweets; the hate class is small and easily confused with offensive.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-07_hate_speech_vs_offensive_language` (not run yet)

#### TXT-08 · Emotion in tweets (CARER)

- **Predict:** Sadness, joy, love, anger, fear or surprise (multiclass (6))
- **Data:** [dair-ai emotion](https://huggingface.co/datasets/dair-ai/emotion) · 20,000 tweets (official splits) · open download
- **Paper:** Saravia et al. (2018). CARER: Contextualized Affect Representations for Emotion Recognition. *Proceedings of the 2018 Conference on Empirical Methods in Natural Language Processing, 3687-3697*. [doi:10.18653/v1/d18-1404](https://doi.org/10.18653/v1/d18-1404)
- **Measure:** Accuracy, macro F1
- **Paper reports:** Saravia et al. 2018 Table 5 (Ekman's six emotions, their own 2M-tweet collection, NOT this 20,000-tweet public split): CARER 0.81, word-vector CNN 0.69, BiGRNN 0.68, DeepMoji and character CNN 0.63, EmoNet 0.58, RNN on word2vec 0.53
- **About:** Hashtag-labelled English tweets.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-08_emotion_in_tweets_carer` (not run yet)

#### TXT-09 · Newsgroup topic (20 Newsgroups)

- **Predict:** Which of 20 Usenet groups a post comes from (multiclass (20))
- **Data:** [20 Newsgroups (by date)](http://qwone.com/~jason/20Newsgroups/) · 18,846 posts (official date split) · open download
- **Paper:** Lang (1995). NewsWeeder: Learning to Filter Netnews. *Machine Learning Proceedings 1995, 331-339*. [doi:10.1016/b978-1-55860-377-6.50048-7](https://doi.org/10.1016/b978-1-55860-377-6.50048-7)
- **Measure:** Accuracy
- **Paper reports:** Lang 1995 measures a different task (filtering one reader's interesting articles, reported as precision in the top 10%), not 20-way topic accuracy
- **About:** Headers, footers and quotes removed to avoid easy clues.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-09_newsgroup_topic_20_newsgroups` (not run yet)

#### TXT-10 · Fusing classic retrieval functions (LETOR 4.0)

- **Predict:** How relevant a web page is to a query (0, 1 or 2) (ranking)
- **Scoring systems:** 25 of the 46 features are complete retrieval functions on their own: BM25, TF-IDF and three language-model scores (LMIR.ABS, LMIR.DIR, LMIR.JM), each on the body, anchor, title, URL and whole page. CFA fuses these ready-made rankers per query.
- **Data:** [LETOR 4.0 (MQ2007 and MQ2008)](https://www.microsoft.com/en-us/research/project/letor-learning-rank-information-retrieval/letor-4-0/) · MQ2008: 784 queries and about 15,000 judged pages; MQ2007: about 1,700 queries; 46 features; 5 fixed folds · free; link to confirm
- **Paper:** Qin and Liu (2013). Introducing LETOR 4.0 Datasets. *arXiv preprint arXiv:1306.2597*. [arXiv:1306.2597](https://arxiv.org/abs/1306.2597)
- **Measure:** NDCG@k and MAP, as for LETOR's baselines (RankSVM, RankBoost, ListNet, AdaRank)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** CFA's home ground: Hsu and Taksa (2005, Information Retrieval 8:449-480) compared rank and score combination of retrieval systems. The files are on OneDrive links that need a browser.
- **Tier:** 1
- **Folder:** `projects/Others/TXT-10_fusing_classic_retrieval_functions_letor` (not run yet)

#### TXT-11 · Hybrid search: lexical and dense retrieval (BEIR)

- **Predict:** Which documents answer a query (graded relevance), on small BEIR sets such as SciFact, NFCorpus, FiQA, ArguAna, SCIDOCS and TREC-COVID (ranking)
- **Scoring systems:** BM25 (word counts) and two or three dense encoders (sentence embeddings, computed on the GPU): scorers that model relevance differently. CFA's score and rank combinations correspond to the paper's convex combination and reciprocal rank fusion.
- **Data:** [BEIR benchmark data sets](https://github.com/beir-cellar/beir) · SciFact: 5,183 documents and 300 test queries (the smallest); the others up to about 170,000 documents · open download
- **Paper:** Bruch et al. (2023). An Analysis of Fusion Functions for Hybrid Retrieval. *ACM Transactions on Information Systems 42(1), 1-35*. [doi:10.1145/3596512](https://doi.org/10.1145/3596512)
- **Paper:** Thakur et al. (2021). BEIR: A Heterogenous Benchmark for Zero-shot Evaluation of Information Retrieval Models. *arXiv preprint arXiv:2104.08663*. [arXiv:2104.08663](https://arxiv.org/abs/2104.08663)
- **Measure:** NDCG@10 (BEIR); Bruch et al. also NDCG@1000
- **Paper reports:** Bruch et al. (abstract): "convex combination outperforms RRF in in-domain and out-of-domain settings".
- **About:** Hsu and Taksa's rank-or-score question on modern search; the paper finds a tuned score combination beats rank fusion.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-11_hybrid_search_lexical_and_dense_retrieva` (not run yet)

#### TXT-12 · Translation quality from many automatic metrics (WMT23)

- **Predict:** Expert MQM quality score of each machine-translated segment (Chinese-English, English-German, Hebrew-English) (regression)
- **Scoring systems:** The shared task's metrics: string overlap (BLEU, chrF), embedding similarity (BERTScore), trained metrics (COMET, BLEURT, MetricX) and reference-free ones. Each is a ready-made scorer of every translation.
- **Data:** [MT Metrics Eval data (WMT23)](https://github.com/google-research/mt-metrics-eval) · Three language pairs; segment and system scores of every submitted metric · free; link to confirm
- **Paper:** Freitag et al. (2023). Results of WMT23 Metrics Shared Task: Metrics Might Be Guilty but References Are Not Innocent. *Proceedings of the Eighth Conference on Machine Translation, 578-628*. [doi:10.18653/v1/2023.wmt-1.51](https://doi.org/10.18653/v1/2023.wmt-1.51)
- **Measure:** Agreement with MQM at segment and system level (Kendall tau, pairwise accuracy), as in the shared task
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Blocked by access, and now with the reason: the 2 GB archive the README names (storage.googleapis.com/mt-metrics-eval/mt-metrics-eval-v2.tgz) answers every request, HEAD or ranged GET, with 403 AccessDenied - 'Anonymous caller does not have storage.objects.get access' - and the bucket refuses listing too (401). Checked again 2026-12-16; searched for a mirror of the per-segment metric scores and found none (the WMT findings papers point back to this same repository, and wmt-conference/wmt24-news-systems holds the translations and human judgements, not the metrics' scores). Needs Google credentials or a copy from the organisers.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-12_translation_quality_from_many_automatic` (not run yet)

#### TXT-13 · Multilingual news topics, one view per language (Reuters RCV1/RCV2)

- **Predict:** Topic of a news story (6 classes) (multiclass)
- **Scoring systems:** One classifier per language version of the same story (English, French, German, Italian, Spanish): five views of one document.
- **Data:** [UCI 259: Reuters RCV1 RCV2 Multilingual, Multiview Text Categorization Test collection](https://archive.ics.uci.edu/dataset/259/reuters+rcv1+rcv2+multilingual+multiview+text+categorization+test+collection) · 111,740 documents in 5 languages, each also machine-translated into the other 4 · open download
- **Reference:** Amini, M.-R., Usunier, N. & Goutte, C. (2009). Learning from multiple partially observed views - an application to multilingual text categorization. Advances in Neural Information Processing Systems 22, 28-36.
- **Measure:** Paper: accuracy and F1 per language; ours: macro F1, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Built by the paper's authors for multi-view learning; each view is a full bag of words.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-13_multilingual_news_topics_one_view_per_la` (not run yet)

#### TXT-14 · Answers to exam questions from many open language models (MMLU-Pro)

- **Predict:** Which of ten options is the right answer to an exam-style question (multiclass)
- **Scoring systems:** Open language models from different groups and families, trained on different data; each gives a log-likelihood to every option.
- **Data:** [Open LLM Leaderboard (Hugging Face): each evaluated model's per-question details on MMLU-Pro](https://huggingface.co/open-llm-leaderboard) · One details data set per model, thousands of models; per-question files · free account needed
- **Paper:** Wang et al. (2024). MMLU-Pro: A More Robust and Challenging Multi-Task Language Understanding Benchmark. *arXiv preprint arXiv:2406.01574*. [arXiv:2406.01574](https://arxiv.org/abs/2406.01574)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Needs a free Hugging Face account and accepting the terms (granted at once). Choices on some questions, tested on the others, kept apart by subject.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-14_answers_to_exam_questions_from_many_open` (not run yet)

#### TXT-15 · Exam answers from many language models (HELM public results)

- **Predict:** Which option answers an exam-style question (MMLU, OpenBookQA, MedQA and the other HELM scenarios) (multiclass (the answer options))
- **Scoring systems:** Each language model is a ready-made scoring system for the same questions. Open question: HELM's multiple-choice runs record the chosen option, not a score per option, so fusing them is weighted voting unless runs with per-option scores (the separate-calibrated method) are used.
- **Data:** [HELM public raw results: per-instance predictions of every evaluated model (Google Cloud Storage bucket crfm-helm-public)](https://storage.googleapis.com/storage/v1/b/crfm-helm-public/o?prefix=lite/benchmark_output/runs/&delimiter=/) · Dozens of models across releases v1.0.0 to v1.13.0, each on the same instances of each scenario · open download
- **Paper:** Liang et al. (2022). Holistic Evaluation of Language Models. *Transactions on Machine Learning Research (arXiv:2211.09110)*. [arXiv:2211.09110](https://arxiv.org/abs/2211.09110)
- **Measure:** Accuracy per scenario, as on the HELM leaderboard
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Replaces the blocked route to TXT-14 (the Open LLM Leaderboard's per-question details need a Hugging Face login). The bucket answers anonymous requests.
- **Tier:** 2
- **Folder:** `projects/Others/TXT-15_exam_answers_from_many_language_models_h` (not run yet)

#### TXT-16 · News stories told by three news sources, one model per source (3-Sources)

- **Predict:** Topic of a news story (business, entertainment, health, politics, sport, technology) (multiclass (6))
- **Scoring systems:** One model per news source: the same story written by three different newsrooms, so the views differ in wording rather than in sensor or feature type.
- **Data:** [3-Sources: 948 news stories from the BBC, Reuters and the Guardian, 169 of them covered by all three](http://mlg.ucd.ie/datasets/3sources.html) · 169 stories in all three sources, each with its own bag of words (about 3,000 terms per source) · open download
- **Paper:** Greene and Cunningham (2009). A Matrix Factorization Approach for Integrating Multiple Data Views. *Lecture Notes in Computer Science, 423-438*. [doi:10.1007/978-3-642-04180-8_45](https://doi.org/10.1007/978-3-642-04180-8_45)
- **Measure:** The paper measures clustering agreement (NMI); ours: accuracy over the stories covered by all three sources, one model per source against CFA over the three
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A compact test of the design that has won most often here. Companion sets from the same group (BBC and BBCSport with four synthetic views each) download from the same place and can be added as further data sets.
- **Tier:** 1
- **Folder:** [`projects/Others/TXT-16_news_stories_told_by_three_news_sources`](projects/Others/TXT-16_news_stories_told_by_three_news_sources/RESULTS.md) (results written)

#### TXT-17 · Fusing the TREC-COVID participants' own runs

- **Predict:** How relevant a CORD-19 article is to a COVID-19 topic (0, 1 or 2) (classification)
- **Scoring systems:** The 126 ranked lists the teams submitted: word-counting baselines (BM25 and variants), neural re-rankers, hybrids, query expansion with relevance feedback, and hand-built pipelines. A run's score for a document it did not return is the bottom of its own list, the usual convention in data fusion.
- **Data:** [Every run submitted to TREC-COVID round 5, with the round's official relevance judgements](https://ir.nist.gov/trec-covid/archive/archive-round5.html) · 126 runs from 28 teams, 50 topics, up to 1,000 documents a topic per run; a few MB a run · open download
- **Paper:** Voorhees et al. (2020). TREC-COVID. *ACM SIGIR Forum 54(1), 1-12*. [doi:10.1145/3451964.3451965](https://doi.org/10.1145/3451964.3451965)
- **Measure:** NDCG@10, P@5 and bpref per topic, as the round reports; ours: NDCG@10 inside each topic, averaged over topics
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Combinatorial fusion's first published use was on retrieval systems (Hsu and Taksa 2005), and this is that setting exactly: the competition's own entries, fused, against the best entry and against the fusion baselines the literature reports (CombSUM, CombMNZ, reciprocal rank fusion). TXT-11 fuses seven retrieval functions we run ourselves on six BEIR sets, including a BEIR version of TREC-COVID; here the systems are other people's finished runs and nothing is run by us.
- **Tier:** 1
- **Folder:** [`projects/Others/TXT-17_fusing_the_trec_covid_participants_own_r`](projects/Others/TXT-17_fusing_the_trec_covid_participants_own_r/RESULTS.md) (results written)

## Others: Computer Vision

Subdomains: Handwriting and characters; Object recognition; Emotion from face and voice.

#### VIS-01 · Letter recognition

- **Predict:** Capital letter from 16 statistical features of a distorted glyph (multiclass (26))
- **Data:** [UCI 59: Letter Recognition](https://archive.ics.uci.edu/dataset/59/letter+recognition) · 20,000 rows x 16 features · open download
- **Paper:** Frey and Slate (1991). Letter recognition using Holland-style adaptive classifiers. *Machine Learning 6(2), 161-182*. [doi:10.1007/bf00114162](https://doi.org/10.1007/bf00114162)
- **Measure:** Accuracy (first 16,000 train, last 4,000 test, as in the paper)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 20,000 letters from 20 fonts; tabular features, fast to run.
- **Tier:** 1
- **Folder:** [`projects/Others/VIS-01_letter_recognition`](projects/Others/VIS-01_letter_recognition/RESULTS.md) (results written)

#### VIS-02 · Handwritten digits (MNIST)

- **Predict:** Digit 0-9 of a 28x28 image (multiclass (10))
- **Data:** [MNIST](https://huggingface.co/datasets/ylecun/mnist) · 60,000 train + 10,000 test · open download
- **Paper:** Lecun et al. (1998). Gradient-based learning applied to document recognition. *Proceedings of the IEEE 86(11), 2278-2324*. [doi:10.1109/5.726791](https://doi.org/10.1109/5.726791)
- **Measure:** Test error
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Classic baselines (linear, kNN, SVM, CNNs) are in the paper itself.
- **Tier:** 2
- **Folder:** `projects/Others/VIS-02_handwritten_digits_mnist` (not run yet)

#### VIS-03 · Clothing images (Fashion-MNIST)

- **Predict:** Clothing class of a 28x28 image (multiclass (10))
- **Data:** [Fashion-MNIST](https://github.com/zalandoresearch/fashion-mnist) · 60,000 train + 10,000 test · open download
- **Paper:** Xiao et al. (2017). Fashion-MNIST: a Novel Image Dataset for Benchmarking Machine Learning Algorithms. *arXiv preprint arXiv:1708.07747*. [arXiv:1708.07747](https://arxiv.org/abs/1708.07747)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A harder drop-in for MNIST, with many classical baselines in the paper.
- **Tier:** 2
- **Folder:** `projects/Others/VIS-03_clothing_images_fashion_mnist` (not run yet)

#### VIS-04 · Small object images (CIFAR-10)

- **Predict:** Object class of a 32x32 colour image (multiclass (10))
- **Data:** [CIFAR-10](https://www.cs.toronto.edu/~kriz/cifar.html) · 50,000 train + 10,000 test · open download
- **Reference:** Krizhevsky A. (2009). Learning multiple layers of features from tiny images. Technical report, University of Toronto.
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** CNN families of different design are the scoring systems.
- **Tier:** 3
- **Folder:** `projects/Others/VIS-04_small_object_images_cifar_10` (not run yet)

#### VIS-05 · Handwritten digits from six feature sets (Multiple Features)

- **Predict:** Which digit (0-9) a handwritten numeral is (multiclass)
- **Scoring systems:** One model per feature set: Fourier coefficients, profile correlations, Karhunen-Loeve coefficients, pixel averages, Zernike moments and morphological features. The same digits, described six ways.
- **Data:** [UCI 72: Multiple Features](https://archive.ics.uci.edu/dataset/72/multiple+features) · 2,000 digits (200 per class); six feature sets of 76, 216, 64, 240, 47 and 6 values · open download
- **Paper:** Jain et al. (2000). Statistical pattern recognition: a review. *IEEE Transactions on Pattern Analysis and Machine Intelligence 22(1), 4-37*. [doi:10.1109/34.824819](https://doi.org/10.1109/34.824819)
- **Measure:** Error rate (paper); accuracy
- **Paper reports:** Section 6.4 (500 training and 1,000 test digits): combining one classifier over the six feature sets "frequently outperforms the best individual classifier result", while combining classifiers on one feature set "only slightly improves" it; best overall 1.5% error, from a trained combiner.
- **About:** The classic test of this batch's question: does fusing models that see different information gain more than fusing different models on the same information?
- **Tier:** 1
- **Folder:** [`projects/Others/VIS-05_handwritten_digits_from_six_feature_sets`](projects/Others/VIS-05_handwritten_digits_from_six_feature_sets/RESULTS.md) (results written)

#### VIS-06 · Pet breeds from differently trained image networks (Oxford-IIIT Pets)

- **Predict:** Which of 37 cat and dog breeds a photo shows (multiclass)
- **Scoring systems:** A linear classifier on the features of each pretrained network, each trained differently: on labels (ResNet-50), self-supervised (DINOv2), on image-text pairs (CLIP). Weights from the Hugging Face hub in safetensors format; features on the GPU.
- **Data:** [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/) · 7,349 images, 37 breeds; official train/test split · open download
- **Paper:** Radford et al. (2021). Learning Transferable Visual Models From Natural Language Supervision. *arXiv preprint arXiv:2103.00020*. [arXiv:2103.00020](https://arxiv.org/abs/2103.00020)
- **Paper:** Gontijo-Lopes et al. (2021). No One Representation to Rule Them All: Overlapping Features of Training Methods. *arXiv preprint arXiv:2110.12899*. [arXiv:2110.12899](https://arxiv.org/abs/2110.12899)
- **Measure:** Mean per-class accuracy (the CLIP paper's linear-probe measure for Pets)
- **Paper reports:** Gontijo-Lopes et al. (abstract): two models of about 76.5% ImageNet accuracy each, trained in different ways, ensemble to 83.4%.
- **About:** The diversity claim on images: networks trained in different ways make less correlated errors (Gontijo-Lopes et al.).
- **Tier:** 2
- **Folder:** `projects/Others/VIS-06_pet_breeds_from_differently_trained_imag` (not run yet)

#### VIS-07 · Emotion from voice and face (RAVDESS)

- **Predict:** Which of eight emotions an actor expresses in a short spoken sentence (multiclass)
- **Scoring systems:** Models of the voice (audio features, or embeddings from a pretrained audio network) and of the face (tracked facial landmarks): two senses of the same performance.
- **Data:** [RAVDESS on Zenodo: audio-visual recordings, and tracked facial landmarks](https://zenodo.org/records/1188976) · 24 actors, 1,440 speech clips; audio 0.2 GB; video 25.6 GB and tracked landmarks 10.6 GB · open download
- **Paper:** Luna-Jiménez et al. (2021). Multimodal Emotion Recognition on RAVDESS Dataset Using Transfer Learning. *Sensors 21(22), 7665*. [doi:10.3390/s21227665](https://doi.org/10.3390/s21227665)
- **Paper:** Livingstone and Russo (2018). The Ryerson Audio-Visual Database of Emotional Speech and Song (RAVDESS): A dynamic, multimodal set of facial and vocal expressions in North American English. *PLOS ONE 13(5), e0196391*. [doi:10.1371/journal.pone.0196391](https://doi.org/10.1371/journal.pone.0196391)
- **Measure:** Accuracy, cross-validation by actor (5 folds), as in Luna-Jimenez et al.
- **Paper reports:** Luna-Jimenez et al. (abstract): late fusion of speech and facial models "achieved 80.08% accuracy on the RAVDESS dataset on a subject-wise 5-CV evaluation, classifying eight emotions".
- **About:** Licence CC BY-NC-SA (non-commercial). Late fusion is the paper's own design, so CFA replaces its fusion step.
- **Tier:** 3
- **Folder:** `projects/Others/VIS-07_emotion_from_voice_and_face_ravdess` (not run yet)

#### VIS-08 · Animal class from six image descriptors (Animals with Attributes)

- **Predict:** Which of 50 animal classes an image shows (multiclass)
- **Scoring systems:** One model per descriptor: colour histograms, local self-similarity, PHOG, SIFT, colour SIFT (rgSIFT) and SURF; colour, shape and texture of the same image.
- **Data:** [Animals with Attributes (version 1): the six pre-extracted feature sets](https://cvml.ista.ac.at/AwA/) · 30,475 images; one archive per descriptor, 29 to 124 MB · open download
- **Paper:** Lampert et al. (2009). Learning to detect unseen object classes by between-class attribute transfer. *2009 IEEE Conference on Computer Vision and Pattern Recognition, 951-958*. [doi:10.1109/CVPR.2009.5206594](https://doi.org/10.1109/CVPR.2009.5206594)
- **Measure:** Accuracy and mean per-class accuracy (class sizes differ)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The images were withdrawn for copyright reasons and only the features are offered. The paper is about classes not seen in training, so the ordinary 50-class task has no published number here: the comparison is the pooled design, as in VIS-05.
- **Tier:** 2
- **Folder:** `projects/Others/VIS-08_animal_class_from_six_image_descriptors` (not run yet)

## Others: Sports

Subdomains: Match outcome prediction; Tournament forecasting.

#### SPT-01 · NCAA tournament games

- **Predict:** Winner of an NCAA men's tournament game (binary)
- **Data:** [March Machine Learning Mania (Kaggle)](https://www.kaggle.com/competitions/march-machine-learning-mania-2025) · tournament games since 1985 with season statistics · free account needed
- **Paper:** Wu et al. (2026). NCAA Bracket Prediction Using Machine Learning and Combinatorial Fusion Analysis. *arXiv preprint arXiv:2603.10916*. [arXiv:2603.10916](https://arxiv.org/abs/2603.10916)
- **Paper:** Alfatemi et al. (2024). Advancing NCAA March Madness Forecasts Through Deep Learning and Combinatorial Fusion Analysis. *Lecture Notes in Networks and Systems, 539-560*. [doi:10.1007/978-3-031-66431-1_38](https://doi.org/10.1007/978-3-031-66431-1_38)
- **Measure:** Accuracy, Brier score
- **Paper reports:** Lab CFA paper: "rank combination with respect to team ranking has an accuracy rate of 74.60%, which is higher than the best of the ten popular public ranking systems (73.02%)"
- **CFA already published:** Wu et al. (2026). NCAA Bracket Prediction Using Machine Learning and Combinatorial Fusion Analysis. *arXiv preprint arXiv:2603.10916*. [arXiv:2603.10916](https://arxiv.org/abs/2603.10916); Alfatemi et al. (2024). Advancing NCAA March Madness Forecasts Through Deep Learning and Combinatorial Fusion Analysis. *Lecture Notes in Networks and Systems, 539-560*. [doi:10.1007/978-3-031-66431-1_38](https://doi.org/10.1007/978-3-031-66431-1_38)
- **About:** The lab fused ranking systems and neural nets; the data comes from Kaggle's yearly competition.
- **Tier:** 2
- **Folder:** `projects/Others/SPT-01_ncaa_tournament_games` (not run yet)

#### SPT-02 · Football match results (Open International Soccer Database)

- **Predict:** Home win, draw or away win (multiclass (3))
- **Data:** [Open International Soccer Database](https://osf.io/kqcye/) · 216,743 matches in 52 leagues · free; link to confirm
- **Paper:** Dubitzky et al. (2018). The Open International Soccer Database for machine learning. *Machine Learning 108(1), 9-28*. [doi:10.1007/s10994-018-5726-0](https://doi.org/10.1007/s10994-018-5726-0)
- **Measure:** Ranked probability score (2017 Soccer Prediction Challenge test set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Only goals and dates, so features are ratings built from past results.
- **Tier:** 2
- **Folder:** `projects/Others/SPT-02_football_match_results_open_internationa` (not run yet)

#### SPT-03 · Tennis match winner (ATP)

- **Predict:** Winner of a men's professional tennis match (binary)
- **Data:** [tennis-data.co.uk ATP results and odds](http://www.tennis-data.co.uk/alldata.php) · about 2,600 matches per season since 2000 · free; link to confirm
- **Paper:** Kovalchik (2016). Searching for the GOAT of tennis win prediction. *Journal of Quantitative Analysis in Sports 12(3)*. [doi:10.1515/jqas-2015-0059](https://doi.org/10.1515/jqas-2015-0059)
- **Measure:** Accuracy, log loss, calibration (2014 season as test, as in the paper)
- **Paper reports:** "The FiveThirtyEight model predictions had an accuracy of 75% for matches of the most highly-ranked players, which was competitive with the bookmakers."
- **About:** Kovalchik compares 11 published forecasting models: ranking-based, Elo-based and point-based.
- **Tier:** 1
- **Folder:** `projects/Others/SPT-03_tennis_match_winner_atp` (not run yet)

#### SPT-04 · Football results from many bookmakers' odds

- **Predict:** Home win, draw or away win (probabilities) (multiclass)
- **Scoring systems:** Each bookmaker's odds turned into probabilities (basic normalisation or Shin's method), plus a ratings model built from past results only: different prices and different information.
- **Data:** [football-data.co.uk results and odds](https://www.football-data.co.uk/data.php) · One CSV per league and season; odds of several bookmakers per match · open download
- **Paper:** Štrumbelj (2014). On determining probability forecasts from betting odds. *International Journal of Forecasting 30(4), 934-943*. [doi:10.1016/j.ijforecast.2014.02.008](https://doi.org/10.1016/j.ijforecast.2014.02.008)
- **Measure:** Paper: how well probabilities from odds forecast results; ours: log loss, Brier score, ranked probability score
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Different data from SPT-02 (results only, no odds). Bookmakers' odds are hard to beat; the question is whether fusing several, plus a model, can.
- **Tier:** 1
- **Folder:** [`projects/Others/SPT-04_football_results_from_many_bookmakers_od`](projects/Others/SPT-04_football_results_from_many_bookmakers_od/RESULTS.md) (results written)

## Others: Telecommunications

Subdomains: Customer churn; Wireless localization; Traffic classification.

Multi-step projects that belong here too: MS-09 (Telecom churn, appetency and up-selling (Orange KDD Cup 2009)).

#### TEL-01 · Telco customer churn (IBM)

- **Predict:** Whether a customer leaves in the last month (binary)
- **Data:** [IBM Telco Customer Churn](https://github.com/IBM/telco-customer-churn-on-icp4d) · 7,043 x 20 · open download
- **Paper:** Lalwani et al. (2021). Customer churn prediction system: a machine learning approach. *Computing 104(2), 271-294*. [doi:10.1007/s00607-021-00908-y](https://doi.org/10.1007/s00607-021-00908-y)
- **Measure:** AUC, accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Services, contract, billing and demographics of a fictional telecom company.
- **Tier:** 1
- **Folder:** [`projects/Others/TEL-01_telco_customer_churn_ibm`](projects/Others/TEL-01_telco_customer_churn_ibm/RESULTS.md) (results written)

#### TEL-02 · Room from Wi-Fi signal strength

- **Predict:** Which room a phone is in, from seven Wi-Fi signal strengths (multiclass (4))
- **Data:** [UCI 422: Wireless Indoor Localization](https://archive.ics.uci.edu/dataset/422/wireless+indoor+localization) · 2,000 rows · open download
- **Paper:** Rohra et al. (2017). User Localization in an Indoor Environment Using Fuzzy Hybrid of Particle Swarm Optimization &amp; Gravitational Search Algorithm with Neural Networks. *Advances in Intelligent Systems and Computing, 286-295*. [doi:10.1007/978-981-10-3322-3_27](https://doi.org/10.1007/978-981-10-3322-3_27)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 2,000 readings in an office; near the ceiling.
- **Tier:** 1
- **Folder:** [`projects/Others/TEL-02_room_from_wi_fi_signal_strength`](projects/Others/TEL-02_room_from_wi_fi_signal_strength/RESULTS.md) (results written)

#### TEL-03 · Encrypted and VPN traffic classes (ISCX VPN-nonVPN)

- **Predict:** Application type (browsing, chat, streaming, VoIP, ...) of a flow, with or without VPN (multiclass)
- **Data:** [ISCX VPN-nonVPN 2016](https://www.unb.ca/cic/datasets/vpn.html) · flows from 28 GB of captures · open download
- **Paper:** Draper-Gil et al. (2016). Characterization of Encrypted and VPN Traffic using Time-related Features. *Proceedings of the 2nd International Conference on Information Systems Security and Privacy, 407-414*. [doi:10.5220/0005740704070414](https://doi.org/10.5220/0005740704070414)
- **Measure:** Precision, recall
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Time-related flow features only (no payload).
- **Tier:** 2
- **Folder:** `projects/Others/TEL-03_encrypted_and_vpn_traffic_classes_iscx_v` (not run yet)

## Others: Software Engineering

Subdomains: Defect prediction.

#### SWE-01 · Defective software modules (NASA MDP)

- **Predict:** Whether a module has at least one defect, from static code metrics (binary)
- **Data:** [NASA MDP (cleaned, PROMISE)](https://figshare.com/articles/dataset/MDP_data_sets_D_and_D_/6071675) · 12 projects, 125 to 17,186 modules · free; link to confirm
- **Paper:** Shepperd et al. (2013). Data Quality: Some Comments on the NASA Software Defect Datasets. *IEEE Transactions on Software Engineering 39(9), 1208-1215*. [doi:10.1109/tse.2013.11](https://doi.org/10.1109/tse.2013.11)
- **Measure:** AUC, MCC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Shepperd et al. show the original files contain duplicates and errors and give cleaned versions.
- **Tier:** 1
- **Folder:** [`projects/Others/SWE-01_defective_software_modules_nasa_mdp`](projects/Others/SWE-01_defective_software_modules_nasa_mdp/RESULTS.md) (results written)

#### SWE-02 · Defect-inducing commits (just-in-time)

- **Predict:** Whether a commit introduces a defect, from 14 change metrics (binary)
- **Data:** [Kamei et al. just-in-time data (six projects)](https://doi.org/10.1109/TSE.2012.70) · 227,417 changes · free; link to confirm
- **Paper:** Kamei et al. (2013). A large-scale empirical study of just-in-time quality assurance. *IEEE Transactions on Software Engineering 39(6), 757-773*. [doi:10.1109/tse.2012.70](https://doi.org/10.1109/tse.2012.70)
- **Measure:** AUC, recall at 20% effort
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Change size, diffusion, history and experience metrics of open-source and commercial projects.
- **Tier:** 1
- **Folder:** `projects/Others/SWE-02_defect_inducing_commits_just_in_time` (not run yet)

#### SWE-03 · Defect-prone classes from five families of metrics (bug prediction benchmark)

- **Predict:** Whether a Java class has a post-release defect (Eclipse JDT Core, PDE UI, Equinox, Lucene, Mylyn) (binary)
- **Scoring systems:** One model per family of predictors: process (change) metrics, previous defects, source-code metrics, entropy of changes, and churn and entropy of source-code metrics. Different histories of the same classes.
- **Data:** [Bug prediction data set (D'Ambros, Lanza and Robbes)](http://bug.inf.usi.ch/) · Five open-source systems, about 5,400 classes · open download
- **Paper:** D’Ambros et al. (2011). Evaluating defect prediction approaches: a benchmark and an extensive comparison. *Empirical Software Engineering 17(4-5), 531-577*. [doi:10.1007/s10664-011-9173-9](https://doi.org/10.1007/s10664-011-9173-9)
- **Measure:** Paper: classification and ranking, with and without review effort; ours: AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper compares these families one by one; fusing them is the natural next step.
- **Tier:** 1
- **Folder:** `projects/Others/SWE-03_defect_prone_classes_from_five_families` (not run yet)

## Others: Forecasting

Subdomains: Forecast competitions; Expert and crowd forecasts.

#### FCS-01 · Combining the M4 competition's forecasting methods

- **Predict:** The next 6 to 48 values of each of 100,000 time series (yearly to hourly) (regression)
- **Scoring systems:** Each submitted method: statistical (exponential smoothing, ARIMA, Theta), machine learning and hybrids. Ready-made forecasts.
- **Data:** [M4 competition data and submitted point forecasts](https://github.com/Mcompetitions/M4-methods) · 100,000 series; point forecasts of the 49 valid submissions, 10 benchmarks and 2 standards (RAR archives) · open download
- **Paper:** Makridakis et al. (2020). The M4 Competition: 100,000 time series and 61 forecasting methods. *International Journal of Forecasting 36(1), 54-74*. [doi:10.1016/j.ijforecast.2019.04.014](https://doi.org/10.1016/j.ijforecast.2019.04.014)
- **Measure:** sMAPE, MASE and their average relative to Naive 2 (OWA)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Selection and weights are chosen on 80% of the series and tested on the other 20%, within each frequency; only the score combinations apply (a rank within one series is not defined).
- **Tier:** 2
- **Folder:** [`projects/Others/FCS-01_combining_the_m4_competition_s_forecasti`](projects/Others/FCS-01_combining_the_m4_competition_s_forecasti/RESULTS.md) (results written)

#### FCS-02 · Geopolitical questions: combining forecasters (Good Judgment Project)

- **Predict:** Whether a geopolitical event happens by a deadline (probability) (binary)
- **Scoring systems:** Individual forecasters (or teams), each with their own information and judgement.
- **Data:** [Good Judgment Project data (Harvard Dataverse)](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/BPCDH5) · Forecasts by volunteers on geopolitical questions, 2011-2015: 25 files, 468 MB, licence CC0 (survey forecasts per year, question list, prediction-market trades) · open download
- **Paper:** Satopää et al. (2014). Combining multiple probability predictions using a simple logit model. *International Journal of Forecasting 30(2), 344-356*. [doi:10.1016/j.ijforecast.2013.09.009](https://doi.org/10.1016/j.ijforecast.2013.09.009)
- **Measure:** Brier score
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Aggregating people rather than models: the paper's logit aggregation with extremising is the benchmark.
- **Tier:** 2
- **Folder:** `projects/Others/FCS-02_geopolitical_questions_combining_forecas` (not run yet)

#### FCS-03 · US inflation, growth and unemployment from individual professional forecasters (Survey of Professional Forecasters)

- **Predict:** The realised value of a quarter's inflation, real GDP growth or unemployment rate, forecast one to four quarters ahead (regression)
- **Scoring systems:** Individual forecasters (anonymous ids), each with their own models, information and judgement. Forecasters join and leave, so the panel has gaps.
- **Data:** [Survey of Professional Forecasters, individual forecasts (Federal Reserve Bank of Philadelphia)](https://www.philadelphiafed.org/surveys-and-data/real-time-data-research/individual-forecasts) · One spreadsheet of every forecaster's answers since 1968 (25 MB), with documentation and caveats; realised values from the same bank's real-time data · open download
- **Paper:** Capistrán and Timmermann (2009). Forecast Combination With Entry and Exit of Experts. *Journal of Business & Economic Statistics 27(4), 428-440*. [doi:10.1198/jbes.2009.07211](https://doi.org/10.1198/jbes.2009.07211)
- **Measure:** Mean squared error, against the equal-weighted average of the forecasters
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The forecast-combination puzzle: the simple average is hard to beat. Choices on earlier quarters, tested on later ones; the paper's subject is how to combine when experts enter and exit.
- **Tier:** 2
- **Folder:** [`projects/Others/FCS-03_us_inflation_growth_and_unemployment_fro`](projects/Others/FCS-03_us_inflation_growth_and_unemployment_fro/RESULTS.md) (results written)

#### FCS-04 · Euro-area inflation, growth and unemployment from the ECB's individual forecasters

- **Predict:** The realised euro-area HICP inflation, real GDP growth or unemployment rate of a target period (regression)
- **Scoring systems:** The individual forecasters (FCT_SOURCE), each an institution forecasting the same target periods: banks, research institutes and consultancies, differing in models and judgement. The point forecast of each is a ready-made score.
- **Data:** [The ECB Survey of Professional Forecasters, individual (anonymised) forecasts, one CSV per survey round](https://www.ecb.europa.eu/stats/prices/indic/forecast/shared/files/SPF_individual_forecasts.zip) · 111 quarterly rounds from 1999Q1, 1.6 MB zipped; each round holds every forecaster's point forecast and probability bins for three variables and several horizons · open download
- **Paper:** Genre et al. (2013). Combining expert forecasts: Can anything beat the simple average?. *International Journal of Forecasting 29(1), 108-121*. [doi:10.1016/j.ijforecast.2012.06.004](https://doi.org/10.1016/j.ijforecast.2012.06.004)
- **Measure:** Mean squared error against the realised value, relative to the survey's equal-weighted average, exactly as Genre et al. (2013) report it
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The euro-area twin of FCS-03 (the Philadelphia Fed's US survey), where CFA beat the consensus on unemployment and matched it elsewhere. Downloaded and opened on 2026-12-16: 111 rounds parse, each a stack of per-variable sections (TARGET_PERIOD, FCT_SOURCE, POINT, then the probability bins). What is still needed is the realised values, which the ECB publishes separately (HICP, real GDP and unemployment from Eurostat), and a decision on which vintage counts as the outcome - the US project used the Philadelphia Fed's first, second and third releases, and the euro area has no equivalent real-time file, so the first release of each series is the natural choice. The paper is the point of the project: Genre, Kenny, Meyler and Timmermann asked whether any combination of these same forecasters beats their simple average, and found that very few do and none reliably, which makes it the strictest benchmark CFA has been set.
- **Tier:** 1
- **Folder:** `projects/Others/FCS-04_euro_area_inflation_growth_and_unemploym` (not run yet)

## Others: Machine-learning benchmarks

Subdomains: Stored predictions of many models.

#### MLB-01 · Every stored prediction of 27 model families on 51 tabular data sets (TabArena)

- **Predict:** Each data set's own target (51 curated data sets, 9 to 30 splits each) (binary, multiclass and regression)
- **Scoring systems:** Gradient-boosted trees, random forests, neural networks and tabular foundation models (pretrained on synthetic data), each tuned in its authors' search space; their stored predictions.
- **Data:** [TabArena artifacts: every configuration's validation (out-of-fold) and test predictions](https://github.com/autogluon/tabarena) · Processed predictions about 10 GB per model family, raw about 100 GB; result tables under 1 MB (public store, read by the package) · open download
- **Paper:** Erickson et al. (2025). TabArena: A Living Benchmark for Machine Learning on Tabular Data. *arXiv preprint arXiv:2506.16791*. [arXiv:2506.16791](https://arxiv.org/abs/2506.16791)
- **Paper:** Salinas and Erickson (2023). TabRepo: A Large Scale Repository of Tabular Model Evaluations and its AutoML Applications. *arXiv preprint arXiv:2311.02971*. [arXiv:2311.02971](https://arxiv.org/abs/2311.02971)
- **Paper:** Caruana et al. (2004). Ensemble selection from libraries of models. *Twenty-first international conference on Machine learning  - ICML '04, 18*. [doi:10.1145/1015330.1015432](https://doi.org/10.1145/1015330.1015432)
- **Measure:** Each data set's own measure (ROC AUC, log loss or RMSE), summarised by Elo and average rank, as on the leaderboard
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Choices on the stored validation predictions, then one look at the stored test predictions: CFA's own set-up. The benchmark is TabArena's post-hoc ensemble across models (greedy ensemble selection, Caruana et al. 2004), which the paper finds advances the state of the art.
- **Tier:** 2
- **Folder:** `projects/Others/MLB-01_every_stored_prediction_of_27_model_fami` (not run yet)

#### MLB-02 · Per-fold predictions of nine AutoML frameworks (AMLB)

- **Predict:** Each task's own target, on 104 OpenML tasks (classification)
- **Scoring systems:** AutoGluon, auto-sklearn, FLAML, GAMA, H2O AutoML, LightAutoML, MLJAR, TPOT and TunedRandomForest: nine pipelines built on different search strategies, each producing a prediction per item.
- **Data:** [The AutoML Benchmark's stored per-fold prediction files, one per framework, task and fold](https://openml.github.io/automlbenchmark/docs/using/result_analysis) · 9 frameworks x 104 tasks x 10 folds, if the prediction files are published · free; link to confirm
- **Paper:** Anon. (2024). AMLB: an AutoML Benchmark. **. [arXiv:2207.12560](https://arxiv.org/abs/2207.12560)
- **Measure:** Each task's own measure (AUC, log loss or RMSE), as the benchmark reports
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The documentation describes a predictions folder holding {framework}_{task}_{fold}.csv, but the published results pages expose only the scores table; the repository's reports folder holds nothing but an 'old' directory. Checked 2026-12-16: where the per-fold prediction files are hosted is not stated. TabArena (MLB-01) has the same shape and the same problem.
- **Tier:** 2
- **Folder:** `projects/Others/MLB-02_per_fold_predictions_of_nine_automl_fram` (not run yet)

## Multi-step projects

Subdomains: Prediction then a second model (stage 1 to stage 2); Several linked predictions; Several datasets (train on one, test on another); Prediction then a decision (portfolio, budget, ranking).

Each project runs in steps; the steps are listed in the order they run, with the data each uses.

#### MS-01 · Critical-illness survival: classifier scores into a Cox model (SUPPORT2)

- **Also belongs to:** MED: Prognosis and survival
- **Steps:**
  1. Stage 1: models (and CFA) predict hospital death from day-3 physiology
  2. Stage 2: Cox model of survival time with the Stage 1 score plus age, sex and disease group
  3. Judge: Harrell's C for survival, as in the thesis
- **Predict:** Survival time of seriously ill hospitalised adults (binary then survival)
- **Data:** [UCI 880: SUPPORT2](https://archive.ics.uci.edu/dataset/880/support2) · 9,105 rows x 42 features · open download
- **Paper:** Knaus et al. (1995). The SUPPORT Prognostic Model: Objective Estimates of Survival for Seriously Ill Hospitalized Adults. *Annals of Internal Medicine 122(3), 191-203*. [doi:10.7326/0003-4819-122-3-199502010-00007](https://doi.org/10.7326/0003-4819-122-3-199502010-00007)
- **Measure:** Harrell's C (the SUPPORT model is the published reference)
- **Paper reports:** "The area under the receiver-operating characteristics (ROC) curve for prediction of surviving 180 days was 0.79 in phase I, 0.78 in the phase II independent validation"
- **About:** 9,105 patients in five US hospitals; the closest copy of the thesis design on public data.
- **Tier:** 1
- **Folder:** [`projects/Biology/MS-01_critical_illness_survival_classifier_sco`](projects/Biology/MS-01_critical_illness_survival_classifier_sco/RESULTS.md) (results written)

#### MS-02 · Heart disease across four hospitals

- **Also belongs to:** MED: Diagnosis from clinical data
- **Steps:**
  1. Train and make every CFA choice on Cleveland
  2. Score Budapest, Zurich/Basel and Long Beach VA once each
  3. Judge: AUC per hospital (how far a CFA gain travels)
- **Predict:** Angiographic heart disease (>50% narrowing) (binary, train on one data set and test on others)
- **Data:** [UCI 45: Heart Disease](https://archive.ics.uci.edu/dataset/45/heart+disease) · 303 rows x 13 features · open download
- **Paper:** Detrano et al. (1989). International application of a new probability algorithm for the diagnosis of coronary artery disease. *The American Journal of Cardiology 64(5), 304-310*. [doi:10.1016/0002-9149(89)90524-9](https://doi.org/10.1016/0002-9149(89)90524-9)
- **Measure:** AUC per site
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Detrano et al. built the model in Cleveland and tested it in the other centres; we do the same with CFA.
- **Tier:** 1
- **Folder:** [`projects/Biology/MS-02_heart_disease_across_four_hospitals`](projects/Biology/MS-02_heart_disease_across_four_hospitals/RESULTS.md) (results written)

#### MS-03 · Paediatric appendicitis: diagnosis, then management, then severity

- **Also belongs to:** MED: Diagnosis from clinical data
- **Steps:**
  1. Step 1: appendicitis or not
  2. Step 2: surgical vs conservative management, with the Step 1 score as an input
  3. Step 3: complicated vs uncomplicated, with both earlier scores
- **Predict:** Diagnosis, management and severity (three linked binary predictions)
- **Data:** [UCI 938: Regensburg Pediatric Appendicitis](https://archive.ics.uci.edu/dataset/938/regensburg+pediatric+appendicitis) · 782 rows x 53 features · open download
- **Paper:** Marcinkevičs et al. (2024). Interpretable and intervenable ultrasonography-based machine learning models for pediatric appendicitis. *Medical Image Analysis 91, 103042*. [doi:10.1016/j.media.2023.103042](https://doi.org/10.1016/j.media.2023.103042)
- **Measure:** AUROC and AUPR per step
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper predicts all three targets; feeding earlier answers forward is the multi-step part.
- **Tier:** 1
- **Folder:** [`projects/Biology/MS-03_paediatric_appendicitis_diagnosis_then_m`](projects/Biology/MS-03_paediatric_appendicitis_diagnosis_then_m/RESULTS.md) (results written)

#### MS-04 · Myocardial-infarction complications over the first three days

- **Also belongs to:** MED: Prognosis and survival
- **Steps:**
  1. At admission: predict each complication
  2. At 24, 48, 72 hours: update with new information and the earlier scores
  3. Judge: AUC per complication and time point
- **Predict:** Atrial fibrillation, heart failure, relapse, death and other complications (several binary outcomes at several times)
- **Data:** [UCI 579: Myocardial infarction complications](https://archive.ics.uci.edu/dataset/579/myocardial+infarction+complications) · 1,700 rows x 111 features · open download
- **Paper:** Golovenkin et al. (2020). Trajectories, bifurcations, and pseudo-time in large clinical datasets: applications to myocardial infarction and diabetes data. *GigaScience 9(11)*. [doi:10.1093/gigascience/giaa128](https://doi.org/10.1093/gigascience/giaa128)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** 1,700 patients from Krasnoyarsk with 111 inputs recorded at fixed times.
- **Tier:** 1
- **Folder:** `projects/Biology/MS-04_myocardial_infarction_complications_over` (not run yet)

#### MS-05 · Hydraulic rig: four components and stability

- **Also belongs to:** MFG: Predictive maintenance
- **Steps:**
  1. Predict cooler, valve, pump-leak and accumulator states
  2. Feed the component scores into a model of the stable flag
  3. Judge: accuracy per component and for stability
- **Predict:** Condition of each component and whether the cycle is stable (four multiclass outputs and one binary)
- **Data:** [UCI 447: Condition monitoring of hydraulic systems](https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems) · 2,205 rows x 43680 features · open download
- **Paper:** Helwig et al. (2015). Condition monitoring of a complex hydraulic system using multivariate statistics. *2015 IEEE International Instrumentation and Measurement Technology Conference (I2MTC) Proceedings, 210-215*. [doi:10.1109/i2mtc.2015.7151267](https://doi.org/10.1109/i2mtc.2015.7151267)
- **Measure:** Accuracy
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The same sensors answer five questions; the components interact.
- **Tier:** 2
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MS-05_hydraulic_rig_four_components_and_stabil` (not run yet)

#### MS-06 · Turbofan health state, then remaining life

- **Also belongs to:** MFG: Remaining useful life
- **Steps:**
  1. Stage 1: classify near-failure vs healthy windows (CFA)
  2. Stage 2: regress remaining cycles with the Stage 1 health score as an input
- **Predict:** Remaining useful life of a jet engine (binary then regression)
- **Data:** [NASA C-MAPSS turbofan degradation](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) · four sub-sets, 100-260 engines each · open download
- **Paper:** Saxena et al. (2008). Damage propagation modeling for aircraft engine run-to-failure simulation. *2008 International Conference on Prognostics and Health Management, 1-9*. [doi:10.1109/phm.2008.4711414](https://doi.org/10.1109/phm.2008.4711414)
- **Measure:** RMSE and PHM08 score
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A health index from Stage 1 often helps the RUL model; compares with MFG-02 (single step).
- **Tier:** 2
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MS-06_turbofan_health_state_then_remaining_lif` (not run yet)

#### MS-07 · Indoor position: building, floor, then coordinates

- **Also belongs to:** ROB: Indoor localization
- **Steps:**
  1. Predict the building
  2. Predict the floor given the building score
  3. Regress latitude and longitude given both
- **Predict:** Building, floor and position in metres (two classifications then regression)
- **Data:** [UCI 310: UJIIndoorLoc](https://archive.ics.uci.edu/dataset/310/ujiindoorloc) · 21,048 rows · open download
- **Paper:** Torres-Sospedra et al. (2014). UJIIndoorLoc: A new multi-building and multi-floor database for WLAN fingerprint-based indoor localization problems. *2014 International Conference on Indoor Positioning and Indoor Navigation (IPIN), 261-270*. [doi:10.1109/ipin.2014.7275492](https://doi.org/10.1109/ipin.2014.7275492)
- **Measure:** Building hit rate, floor hit rate, mean position error in metres
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The hierarchy follows the paper's evaluation; position error is what a robot or phone needs.
- **Tier:** 1
- **Folder:** [`projects/Robotics/MS-07_indoor_position_building_floor_then_coor`](projects/Robotics/MS-07_indoor_position_building_floor_then_coor/RESULTS.md) (results written)

#### MS-08 · Algorithm selection for SAT solvers (ASlib)

- **Also belongs to:** MAT: Algorithm selection
- **Steps:**
  1. Predict the runtime of every solver on an instance
  2. Pick the solver with the best predicted (or fused) runtime
  3. Judge: PAR10 against the single best solver and the oracle
- **Predict:** Which solver to run on a SAT instance (several regressions then a choice)
- **Data:** [ASlib scenarios (e.g. SAT11-HAND, SAT12-ALL)](https://github.com/coseal/aslib_data) · hundreds to thousands of instances per scenario · open download
- **Paper:** Bischl et al. (2016). ASlib: A benchmark library for algorithm selection. *Artificial Intelligence 237, 41-58*. [doi:10.1016/j.artint.2016.04.003](https://doi.org/10.1016/j.artint.2016.04.003)
- **Measure:** PAR10, share of the gap closed between single best and oracle
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Selection by prediction, then a decision: CFA can fuse the runtime predictors per solver.
- **Tier:** 2
- **Folder:** `projects/Mathematics/MS-08_algorithm_selection_for_sat_solvers_asli` (not run yet)

#### MS-09 · Telecom churn, appetency and up-selling (Orange KDD Cup 2009)

- **Also belongs to:** TEL: Customer churn
- **Steps:**
  1. Predict churn, appetency and up-selling separately
  2. Feed each task's fused score into the other two
  3. Judge: AUC per task (the cup used the mean AUC)
- **Predict:** Churn, buying new products, buying upgrades (three binary outputs)
- **Data:** [KDD Cup 2009 (small version)](https://kdd.org/kdd-cup/view/kdd-cup-2009/Data) · 50,000 customers x 230 anonymised features · free; link to confirm
- **Reference:** Guyon I., Lemaire V., Boulle M., Dror G., Vogel D. (2009). Analysis of the KDD Cup 2009: fast scoring on a large Orange customer database. JMLR Workshop and Conference Proceedings 7, 1-22.
- **Measure:** AUC per task
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A real telecom database; the winning entries were ensembles.
- **Tier:** 2
- **Folder:** `projects/Others/MS-09_telecom_churn_appetency_and_up_selling_o` (not run yet)

#### MS-10 · Hierarchical retail sales forecasting (M5)

- **Also belongs to:** RET: Demand forecasting
- **Steps:**
  1. Forecast daily unit sales of each item in each store for 28 days
  2. Aggregate or reconcile across the 12 levels (item, department, store, state, total)
  3. Judge: WRMSSE
- **Predict:** Daily unit sales of 3,049 Walmart products in 10 stores (forecasting then reconciliation)
- **Data:** [M5 Forecasting - Accuracy (Kaggle)](https://www.kaggle.com/competitions/m5-forecasting-accuracy) · 30,490 series x 1,941 days · free account needed
- **Paper:** Makridakis et al. (2022). M5 accuracy competition: Results, findings, and conclusions. *International Journal of Forecasting 38(4), 1346-1364*. [doi:10.1016/j.ijforecast.2021.11.013](https://doi.org/10.1016/j.ijforecast.2021.11.013)
- **Measure:** WRMSSE (weighted root mean squared scaled error)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The winners combined many LightGBM models; CFA offers a principled combination.
- **Tier:** 3
- **Folder:** `projects/Retail/MS-10_hierarchical_retail_sales_forecasting_m5` (not run yet)

#### MS-11 · Electricity load: forecasts fed back as inputs

- **Also belongs to:** ENR: Electricity markets and load
- **Steps:**
  1. One-hour-ahead models
  2. Recursive forecasts: each hour's prediction becomes an input for the next
  3. Judge: error over a 24-hour and 7-day horizon
- **Predict:** Hourly electricity use of 370 Portuguese clients (recursive multi-horizon forecasting)
- **Data:** [UCI 321: ElectricityLoadDiagrams20112014](https://archive.ics.uci.edu/dataset/321/electricityloaddiagrams20112014) · 370 rows x 140256 features · open download
- **Paper:** Salinas et al. (2020). DeepAR: Probabilistic forecasting with autoregressive recurrent networks. *International Journal of Forecasting 36(3), 1181-1191*. [doi:10.1016/j.ijforecast.2019.07.001](https://doi.org/10.1016/j.ijforecast.2019.07.001)
- **Measure:** ND and NRMSE (as in DeepAR), MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Errors compound when outputs become inputs: a test of whether CFA's gains survive.
- **Tier:** 3
- **Folder:** `projects/Others/MS-11_electricity_load_forecasts_fed_back_as_i` (not run yet)

#### MS-12 · Industry rotation portfolio

- **Also belongs to:** FIN: Portfolio Management
- **Steps:**
  1. Stage 1: forecast next-month returns of 30 industry portfolios from lagged industry returns (CFA)
  2. Stage 2: go long the top and short the bottom industries
  3. Judge: out-of-sample R2, then Sharpe ratio and alpha of the portfolio
- **Predict:** Monthly industry returns and the portfolio built from them (regression then portfolio)
- **Data:** [Kenneth French data library (30 industry portfolios)](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) · monthly since 1926 · open download
- **Paper:** Rapach et al. (2019). Industry Return Predictability: <i>A Machine Learning Approach</i>. *The Journal of Financial Data Science 1(3), 9-28*. [doi:10.3905/jfds.2019.1.3.009](https://doi.org/10.3905/jfds.2019.1.3.009)
- **Measure:** Out-of-sample R2; Sharpe ratio; alpha
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Rapach et al. use the lasso with lagged returns of all industries; CFA adds other models and fuses.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-12_industry_rotation_portfolio` (not run yet)

#### MS-13 · Market timing with equity-premium forecasts

- **Also belongs to:** FIN: Portfolio Management
- **Steps:**
  1. Stage 1: forecast next-month equity premium from valuation and macro predictors (CFA)
  2. Stage 2: mean-variance investor splits money between stocks and T-bills
  3. Judge: out-of-sample R2 against the historical mean, then certainty-equivalent return
- **Predict:** Monthly excess return of the S&P 500 and the investor's utility (regression then portfolio)
- **Data:** [Welch-Goyal predictor data](https://sites.google.com/view/agoyal145) · monthly 1871-2023, about 15 predictors · open download
- **Paper:** Welch and Goyal (2007). A Comprehensive Look at The Empirical Performance of Equity Premium Prediction. *Review of Financial Studies 21(4), 1455-1508*. [doi:10.1093/rfs/hhm014](https://doi.org/10.1093/rfs/hhm014)
- **Measure:** Out-of-sample R2, certainty-equivalent return gain
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Welch and Goyal show single predictors fail out of sample; forecast combination is a known remedy.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-13_market_timing_with_equity_premium_foreca` (not run yet)

#### MS-14 · Stock movement from tweets and prices (StockNet)

- **Also belongs to:** FIN: Stock price prediction
- **Steps:**
  1. Stage 1: score each day's tweets about a stock with sentiment models
  2. Stage 2: predict up or down from the fused sentiment and recent prices
  3. Judge: accuracy and MCC on the official test period
- **Predict:** Whether a stock rises or falls over the next trading day (text scores then binary)
- **Data:** [StockNet dataset](https://github.com/yumoxu/stocknet-dataset) · 88 stocks, 2014-2016 · open download
- **Paper:** Xu and Cohen (2018). Stock Movement Prediction from Tweets and Historical Prices. *Proceedings of the 56th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), 1970-1979*. [doi:10.18653/v1/p18-1183](https://doi.org/10.18653/v1/p18-1183)
- **Measure:** Accuracy, MCC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Two data sources and two kinds of model.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-14_stock_movement_from_tweets_and_prices_st` (not run yet)

#### MS-15 · Customer value: will they buy, then how much

- **Also belongs to:** RET: Customer value
- **Steps:**
  1. Stage 1: probability each customer buys next quarter (CFA)
  2. Stage 2: spend given a purchase
  3. Combine: expected spend = probability x spend; judge with AUC, RMSE and top-decile capture
- **Predict:** Next-quarter spend of an online-retail customer (binary times regression)
- **Data:** [UCI 502: Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii) · 1,067,371 rows · open download
- **Paper:** Chen et al. (2012). Data mining for the online retail industry: A case study of RFM model-based customer segmentation using data mining. *Journal of Database Marketing & Customer Strategy Management 19(3), 197-208*. [doi:10.1057/dbm.2012.17](https://doi.org/10.1057/dbm.2012.17)
- **Measure:** AUC (stage 1), RMSE (stage 2 and combined), lift
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Recency-frequency-monetary features from transactions; a two-part (hurdle) model.
- **Tier:** 1
- **Folder:** [`projects/Retail/MS-15_customer_value_will_they_buy_then_how_mu`](projects/Retail/MS-15_customer_value_will_they_buy_then_how_mu/RESULTS.md) (results written)

#### MS-16 · Motor insurance pure premium: frequency x severity

- **Also belongs to:** FIN: Insurance
- **Steps:**
  1. Stage 1: claim frequency (Poisson, with exposure)
  2. Stage 2: claim size given a claim (gamma)
  3. Combine: pure premium = frequency x severity; judge with deviance and the Gini index of the premium
- **Predict:** Expected claim cost per policy-year (count model times severity model)
- **Data:** [freMTPL2freq + freMTPL2sev (OpenML 41214, 41215)](https://www.openml.org/d/41214) · 678,013 policies, 26,639 claims · open download
- **Paper:** Noll et al. (2018). Case Study: French Motor Third-Party Liability Claims. *SSRN Electronic Journal*. [doi:10.2139/ssrn.3164764](https://doi.org/10.2139/ssrn.3164764)
- **Measure:** Poisson and gamma deviance; Gini index
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The actuarial standard two-model design.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-16_motor_insurance_pure_premium_frequency_x` (not run yet)

#### MS-17 · Peer-to-peer lending: default, then profit

- **Also belongs to:** FIN: Credit risk and lending
- **Steps:**
  1. Stage 1: probability of default
  2. Stage 2: internal rate of return of a loan, with the default score as an input
  3. Judge: AUC, then the return of a portfolio of the top-scored loans
- **Predict:** Which loans to fund (binary then regression then choice)
- **Data:** [Lending Club loans (Kaggle mirror)](https://www.kaggle.com/datasets/wordsforthewise/lending-club) · about 2 million loans · free account needed
- **Paper:** Serrano-Cinca and Gutiérrez-Nieto (2016). The use of profit scoring as an alternative to credit scoring systems in peer-to-peer (P2P) lending. *Decision Support Systems 89, 113-122*. [doi:10.1016/j.dss.2016.06.014](https://doi.org/10.1016/j.dss.2016.06.014)
- **Measure:** AUC, IRR of the selected portfolio
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Serrano-Cinca and Gutierrez-Nieto argue profit scoring beats credit scoring.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-17_peer_to_peer_lending_default_then_profit` (not run yet)

#### MS-18 · Fraud alerts under an investigation budget

- **Also belongs to:** FIN: Fraud detection
- **Steps:**
  1. Score every transaction (CFA)
  2. Alert the top k per day (k = investigators' capacity)
  3. Judge: precision of the alerts and card precision per day
- **Predict:** Which transactions to send to investigators (binary then ranked alerts)
- **Data:** [OpenML 1597](https://www.openml.org/d/1597) · open download
- **Paper:** Dal Pozzolo et al. (2018). Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy. *IEEE Transactions on Neural Networks and Learning Systems 29(8), 3784-3797*. [doi:10.1109/tnnls.2017.2736643](https://doi.org/10.1109/tnnls.2017.2736643)
- **Measure:** Alert precision (Pk), card precision
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Dal Pozzolo et al. define these realistic measures; only the top of the ranking matters.
- **Tier:** 2
- **Folder:** `projects/Finance/MS-18_fraud_alerts_under_an_investigation_budg` (not run yet)

#### MS-19 · Insider threat from logs (CERT r4.2)

- **Also belongs to:** CYB: Insider threat
- **Steps:**
  1. Build user-day features from logon, device, file, e-mail and web logs
  2. Score each user-day with several anomaly detectors and fuse
  3. Rank users; judge with detection rate at a fixed number of investigations
- **Predict:** Which users are malicious insiders (feature building, anomaly scores, ranking)
- **Data:** [CERT Insider Threat Test Dataset](https://kilthub.cmu.edu/articles/dataset/Insider_Threat_Test_Dataset/12841247) · 1,000 users over 17 months · open download
- **Paper:** Glasser and Lindauer (2013). Bridging the Gap: A Pragmatic Approach to Generating Insider Threat Data. *2013 IEEE Security and Privacy Workshops, 98-104*. [doi:10.1109/spw.2013.37](https://doi.org/10.1109/spw.2013.37)
- **Measure:** Recall at k investigated users, AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Synthetic but rich; scoring systems are unsupervised detectors.
- **Tier:** 3
- **Folder:** `projects/Cybersecurity/MS-19_insider_threat_from_logs_cert_r4_2` (not run yet)

#### MS-20 · Two-stage intrusion detection (UNSW-NB15)

- **Also belongs to:** CYB: Network intrusion detection
- **Steps:**
  1. Stage 1: attack vs normal (CFA)
  2. Stage 2: attack family for flows flagged in Stage 1
  3. Judge: overall accuracy and per-family F1
- **Predict:** Normal or which attack family (binary then multiclass)
- **Data:** [UNSW-NB15](https://research.unsw.edu.au/projects/unsw-nb15-dataset) · 175,341 train + 82,332 test · open download
- **Paper:** Moustafa and Slay (2015). UNSW-NB15: a comprehensive data set for network intrusion detection systems (UNSW-NB15 network data set). *2015 Military Communications and Information Systems Conference (MilCIS), 1-6*. [doi:10.1109/milcis.2015.7348942](https://doi.org/10.1109/milcis.2015.7348942)
- **Measure:** Accuracy, macro F1, false-alarm rate
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Hierarchical detection, compared with the flat 10-class version in CYB-02.
- **Tier:** 2
- **Folder:** `projects/Cybersecurity/MS-20_two_stage_intrusion_detection_unsw_nb15` (not run yet)

#### MS-21 · Battery life: early warning, then cycle count

- **Also belongs to:** ENR: Batteries
- **Steps:**
  1. Stage 1: short vs long life from the first 5 cycles
  2. Stage 2: cycle life from 100 cycles with the Stage 1 score
  3. Judge: accuracy, then RMSE and percent error
- **Predict:** Cycle life of a lithium-ion cell (binary then regression)
- **Data:** [Toyota Research Institute battery data](https://data.matr.io/1/) · 124 cells · open download
- **Paper:** Severson et al. (2019). Data-driven prediction of battery cycle life before capacity degradation. *Nature Energy 4(5), 383-391*. [doi:10.1038/s41560-019-0356-8](https://doi.org/10.1038/s41560-019-0356-8)
- **Measure:** Accuracy (stage 1), RMSE and percent error (stage 2)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The paper reports both tasks; here the first feeds the second.
- **Tier:** 2
- **Folder:** `projects/Others/MS-21_battery_life_early_warning_then_cycle_co` (not run yet)

#### MS-22 · Hotel cancellations, then overbooking

- **Also belongs to:** RET: Hospitality and bookings
- **Steps:**
  1. Stage 1: cancellation probability of every booking (CFA)
  2. Stage 2: expected cancellations per arrival date set the overbooking level
  3. Judge: AUC, then revenue lost to empty rooms and walked guests
- **Predict:** How many rooms to overbook (binary then decision)
- **Data:** [Hotel booking demand (Data in Brief)](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-02-11) · 119,390 bookings · open download
- **Paper:** ISCTE, Instituto Universitário de Lisboa et al. (2017). Predicting hotel booking cancellations to decrease uncertainty and increase revenue. *Tourism & Management Studies 13(2), 25-39*. [doi:10.18089/tms.2017.13203](https://doi.org/10.18089/tms.2017.13203)
- **Measure:** AUC; revenue simulation
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Antonio et al. motivate prediction by overbooking decisions.
- **Tier:** 2
- **Folder:** `projects/Retail/MS-22_hotel_cancellations_then_overbooking` (not run yet)

#### MS-23 · Supply chain: late-delivery risk, then shipping days

- **Also belongs to:** MFG: Logistics and delivery
- **Steps:**
  1. Stage 1: probability an order is late
  2. Stage 2: actual shipping days, with the Stage 1 score
  3. Judge: F1, then MAE in days
- **Predict:** Lateness and shipping time of an order (binary then regression)
- **Data:** [DataCo Smart Supply Chain (Mendeley Data)](https://doi.org/10.17632/8gx2fvg2k6.5) · 180,519 orders · open download
- **Paper:** Dwivedi et al. (2025). Supply Chain Analytics: A Performance Evaluation of Machine Learning, Statistical and Time-Series Models. *Baltic Journal of Modern Computing 13(2)*. [doi:10.22364/bjmc.2025.13.2.09](https://doi.org/10.22364/bjmc.2025.13.2.09)
- **Measure:** F1, MAE
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Two linked predictions on the same orders.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MS-23_supply_chain_late_delivery_risk_then_shi`](projects/Manufacturing_and_Supply_Chain/MS-23_supply_chain_late_delivery_risk_then_shi/RESULTS.md) (results written)

#### MS-24 · Toxicity assays as a chain (Tox21)

- **Also belongs to:** BIO: Drug discovery (ADMET, molecules)
- **Steps:**
  1. Predict each of the 12 assays from fingerprints
  2. Feed the fused scores of related assays into each assay's model (classifier chain)
  3. Judge: mean AUC over assays
- **Predict:** Activity in nuclear-receptor and stress-response assays (12 linked binary outputs)
- **Data:** [Tox21 Data Challenge](https://tripod.nih.gov/tox21/challenge/data.jsp) · about 8,000 compounds x 12 assays · open download
- **Paper:** Mayr et al. (2016). DeepTox: Toxicity Prediction using Deep Learning. *Frontiers in Environmental Science 3*. [doi:10.3389/fenvs.2015.00080](https://doi.org/10.3389/fenvs.2015.00080)
- **Measure:** Mean AUC (official test set)
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** DeepTox won with multi-task deep nets; tree and linear models on fingerprints are diverse partners.
- **Tier:** 2
- **Folder:** `projects/Biology/MS-24_toxicity_assays_as_a_chain_tox21` (not run yet)

#### MS-25 · Consensus scoring in virtual screening (DUD-E)

- **Also belongs to:** BIO: Drug discovery (ADMET, molecules)
- **Steps:**
  1. Dock or score every ligand and decoy with several scoring functions
  2. Fuse the scores and ranks with CFA (the lab's consensus-scoring idea)
  3. Judge: enrichment factor at 1% and AUC per target
- **Predict:** Which compounds are true binders of a protein target (several scorers then fusion)
- **Data:** [DUD-E](https://dude.docking.org/) · 102 targets, 22,886 actives, 50 decoys each · open download
- **Paper:** Mysinger et al. (2012). Directory of Useful Decoys, Enhanced (DUD-E): Better Ligands and Decoys for Better Benchmarking. *Journal of Medicinal Chemistry 55(14), 6582-6594*. [doi:10.1021/jm300687e](https://doi.org/10.1021/jm300687e)
- **Paper:** Yang et al. (2005). Consensus Scoring Criteria for Improving Enrichment in Virtual Screening. *Journal of Chemical Information and Modeling 45(4), 1134-1146*. [doi:10.1021/ci050034w](https://doi.org/10.1021/ci050034w)
- **Measure:** EF1%, AUC, BEDROC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Yang et al. (2005). Consensus Scoring Criteria for Improving Enrichment in Virtual Screening. *Journal of Chemical Information and Modeling 45(4), 1134-1146*. [doi:10.1021/ci050034w](https://doi.org/10.1021/ci050034w)
- **About:** Yang et al. 2005 (with Hsu) is the lab's consensus-scoring paper: CFA on docking scores.
- **Tier:** 3
- **Folder:** `projects/Biology/MS-25_consensus_scoring_in_virtual_screening_d` (not run yet)

#### MS-26 · Rank fusion of passage retrievers (MS MARCO)

- **Also belongs to:** TXT: Topic classification
- **Steps:**
  1. Retrieve with BM25 and with dense and sparse neural retrievers
  2. Fuse ranked lists with CFA (rank vs score, Hsu and Taksa 2005)
  3. Judge: MRR@10 on the development queries
- **Predict:** Ranking of passages for a search query (several rankers then fusion)
- **Data:** [MS MARCO passage ranking](https://microsoft.github.io/msmarco/) · 8.8 million passages, 6,980 dev queries · open download
- **Paper:** Bajaj et al. (2016). MS MARCO: A Human Generated MAchine Reading COmprehension Dataset. *arXiv preprint arXiv:1611.09268*. [arXiv:1611.09268](https://arxiv.org/abs/1611.09268)
- **Paper:** Frank Hsu and Taksa (2005). Comparing Rank and Score Combination Methods for Data Fusion in Information Retrieval. *Information Retrieval 8(3), 449-480*. [doi:10.1007/s10791-005-6994-4](https://doi.org/10.1007/s10791-005-6994-4)
- **Measure:** MRR@10, recall@1000
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **CFA already published:** Frank Hsu and Taksa (2005). Comparing Rank and Score Combination Methods for Data Fusion in Information Retrieval. *Information Retrieval 8(3), 449-480*. [doi:10.1007/s10791-005-6994-4](https://doi.org/10.1007/s10791-005-6994-4)
- **About:** Information retrieval is where CFA's rank-versus-score question started.
- **Tier:** 3
- **Folder:** `projects/Others/MS-26_rank_fusion_of_passage_retrievers_ms_mar` (not run yet)

#### MS-27 · Machine failure, then failure mode (AI4I 2020)

- **Also belongs to:** MFG: Predictive maintenance
- **Steps:**
  1. Stage 1: failure vs no failure (CFA)
  2. Stage 2: which mode (tool wear, heat, power, overstrain, random) for predicted failures
- **Predict:** Failure and its cause (binary then multiclass)
- **Data:** [UCI 601: AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) · 10,000 rows x 6 features · open download
- **Paper:** Matzka (2020). Explainable Artificial Intelligence for Predictive Maintenance Applications. *2020 Third International Conference on Artificial Intelligence for Industries (AI4I), 69-74*. [doi:10.1109/ai4i49448.2020.00023](https://doi.org/10.1109/ai4i49448.2020.00023)
- **Measure:** F1 for failure; accuracy of the mode
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Matzka designed the data with five known failure mechanisms.
- **Tier:** 1
- **Folder:** [`projects/Manufacturing_and_Supply_Chain/MS-27_machine_failure_then_failure_mode_ai4i_2`](projects/Manufacturing_and_Supply_Chain/MS-27_machine_failure_then_failure_mode_ai4i_2/RESULTS.md) (results written)

#### MS-28 · Frogs: family, then genus, then species

- **Also belongs to:** BIO: Ecology and bioacoustics
- **Steps:**
  1. Predict family
  2. Predict genus given the family score
  3. Predict species given both
  4. Judge: accuracy at each level and hierarchical F1
- **Predict:** Taxonomy of an anuran from its call (three linked multiclass predictions)
- **Data:** [UCI 406: Anuran Calls (MFCCs)](https://archive.ics.uci.edu/dataset/406/anuran+calls+mfccs) · 7,195 rows · open download
- **Paper:** Colonna et al. (2016). Recognizing Family, Genus, and Species of Anuran Using a Hierarchical Classification Approach. *Lecture Notes in Computer Science, 198-212*. [doi:10.1007/978-3-319-46307-0_13](https://doi.org/10.1007/978-3-319-46307-0_13)
- **Measure:** Accuracy, hierarchical F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Exactly the hierarchy studied by Colonna et al.; compares with the flat BIO-08.
- **Tier:** 1
- **Folder:** [`projects/Biology/MS-28_frogs_family_then_genus_then_species`](projects/Biology/MS-28_frogs_family_then_genus_then_species/RESULTS.md) (results written)

#### MS-29 · HIV treatment effect (ACTG 175)

- **Also belongs to:** MED: Prognosis and survival
- **Steps:**
  1. Fit outcome models in each treatment arm (CFA per arm)
  2. Subtract predictions to estimate each patient's treatment effect
  3. Judge: value of the treatment rule these effects imply, by inverse-probability weighting
- **Predict:** Which treatment helps a patient most (CD4 count at 20 weeks) (two regressions then a treatment rule)
- **Data:** [UCI 890: AIDS Clinical Trials Group Study 175](https://archive.ics.uci.edu/dataset/890/aids+clinical+trials+group+study+175) · 2,139 rows x 23 features · open download
- **Paper:** Hammer et al. (1996). A Trial Comparing Nucleoside Monotherapy with Combination Therapy in HIV-Infected Adults with CD4 Cell Counts from 200 to 500 per Cubic Millimeter. *New England Journal of Medicine 335(15), 1081-1090*. [doi:10.1056/nejm199610103351501](https://doi.org/10.1056/nejm199610103351501)
- **Measure:** Policy value; observed CD4 gain
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** A randomised trial, so effects can be checked fairly; a T-learner design.
- **Tier:** 1
- **Folder:** [`projects/Biology/MS-29_hiv_treatment_effect_actg_175`](projects/Biology/MS-29_hiv_treatment_effect_actg_175/RESULTS.md) (results written)

#### MS-30 · Weekly early warning in online courses (OULAD)

- **Also belongs to:** EDU: Online learning
- **Steps:**
  1. Week 1 to week k models: predict final failure from data so far
  2. Each week's model also receives last week's fused score
  3. Judge: AUC by week (how early a warning is reliable)
- **Predict:** Whether a student will fail or withdraw (a chain of weekly binary predictions)
- **Data:** [Open University Learning Analytics Dataset](https://analyse.kmi.open.ac.uk/open_dataset) · 32,593 students · open download
- **Paper:** Kuzilek et al. (2017). Open University Learning Analytics dataset. *Scientific Data 4(1)*. [doi:10.1038/sdata.2017.171](https://doi.org/10.1038/sdata.2017.171)
- **Measure:** AUC per week
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** The data set was released for exactly this early-warning use.
- **Tier:** 2
- **Folder:** `projects/Others/MS-30_weekly_early_warning_in_online_courses_o` (not run yet)

#### MS-31 · Traffic speed at three horizons (METR-LA)

- **Also belongs to:** TRN: Traffic signs and traffic flow
- **Steps:**
  1. Forecast 15, 30 and 60 minutes ahead at 207 sensors
  2. Feed shorter-horizon forecasts into longer-horizon models
  3. Judge: MAE, RMSE, MAPE per horizon
- **Predict:** Average speed on Los Angeles highways (multi-horizon forecasting)
- **Data:** [METR-LA](https://github.com/liyaguang/DCRNN) · 207 sensors, 4 months, 5-minute steps · open download
- **Paper:** Li et al. (2017). Diffusion Convolutional Recurrent Neural Network: Data-Driven Traffic Forecasting. *arXiv preprint arXiv:1707.01926*. [arXiv:1707.01926](https://arxiv.org/abs/1707.01926)
- **Measure:** MAE, RMSE, MAPE
- **Paper reports:** "observe consistent improvement of 12% - 15% over state-of-the-art baselines" (DCRNN)
- **About:** Graph neural nets and simple models give very different scorers.
- **Tier:** 3
- **Folder:** `projects/Transportation/MS-31_traffic_speed_at_three_horizons_metr_la` (not run yet)

#### MS-32 · Sleep staging: epochs, then the night

- **Also belongs to:** MED: Physiological signals (ECG, EEG, heart sounds)
- **Steps:**
  1. Stage 1: stage probabilities for each 30-s epoch (CFA)
  2. Stage 2: a sequence model (hidden Markov smoothing) over the night
  3. Judge: accuracy and macro F1
- **Predict:** Sleep stage of every epoch (per-epoch scores then sequence model)
- **Data:** [Sleep-EDF Expanded (PhysioNet)](https://physionet.org/content/sleep-edfx/1.0.0/) · 197 nights · open download
- **Paper:** Supratak et al. (2017). DeepSleepNet: A Model for Automatic Sleep Stage Scoring Based on Raw Single-Channel EEG. *IEEE Transactions on Neural Systems and Rehabilitation Engineering 25(11), 1998-2008*. [doi:10.1109/tnsre.2017.2721116](https://doi.org/10.1109/tnsre.2017.2721116)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** DeepSleepNet itself is a two-part model; the transition rules of sleep add information.
- **Tier:** 3
- **Folder:** `projects/Biology/MS-32_sleep_staging_epochs_then_the_night` (not run yet)

#### MS-33 · Microbiome disease models across studies

- **Also belongs to:** BIO: Microbiome
- **Steps:**
  1. Make every CFA choice in one study
  2. Test on other studies of the same disease (leave-one-study-out)
  3. Judge: AUC per held-out study
- **Predict:** Disease status (e.g. colorectal cancer) from species abundances (binary, several data sets)
- **Data:** [MetAML / curatedMetagenomicData](https://github.com/SegataLab/metaml) · several cohorts of 100-500 people · open download
- **Paper:** Pasolli et al. (2016). Machine Learning Meta-analysis of Large Metagenomic Datasets: Tools and Biological Insights. *PLOS Computational Biology 12(7), e1004977*. [doi:10.1371/journal.pcbi.1004977](https://doi.org/10.1371/journal.pcbi.1004977)
- **Measure:** AUC
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Whether a CFA gain survives a change of cohort.
- **Tier:** 2
- **Folder:** `projects/Biology/MS-33_microbiome_disease_models_across_studies` (not run yet)

#### MS-34 · Wafer maps: defect or not, then which pattern

- **Also belongs to:** MFG: Quality control and defects
- **Steps:**
  1. Stage 1: any defect pattern vs none
  2. Stage 2: which of eight patterns
- **Predict:** Defect pattern of a wafer (binary then multiclass)
- **Data:** [WM-811K](http://mirlab.org/dataSet/public/) · 172,950 labelled maps · open download
- **Paper:** Ming-Ju Wu et al. (2015). Wafer Map Failure Pattern Recognition and Similarity Ranking for Large-Scale Data Sets. *IEEE Transactions on Semiconductor Manufacturing 28(1), 1-12*. [doi:10.1109/tsm.2014.2364237](https://doi.org/10.1109/tsm.2014.2364237)
- **Measure:** Accuracy, macro F1
- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)
- **About:** Most wafers have no pattern; a first stage removes them.
- **Tier:** 3
- **Folder:** `projects/Manufacturing_and_Supply_Chain/MS-34_wafer_maps_defect_or_not_then_which_patt` (not run yet)

## Published CFA work on these problems

The lab's CFA papers whose problems appear above; their numbers are the first thing to compare with.

| Paper | Used in |
|---|---|
| Frank Hsu and Taksa (2005). Comparing Rank and Score Combination Methods for Data Fusion in Information Retrieval. *Information Retrieval 8(3), 449-480*. [doi:10.1007/s10791-005-6994-4](https://doi.org/10.1007/s10791-005-6994-4) | MS-26 |
| jiang et al. (2023). Enhancing ADMET Property Models Performance through Combinatorial Fusion Analysis.. **. [doi:10.26434/chemrxiv-2023-dh70x](https://doi.org/10.26434/chemrxiv-2023-dh70x) | BIO-10 |
| Wu et al. (2025). Bitcoin Price Prediction Using Machine Learning and Combinatorial Fusion Analysis. *2025 IEEE Conference on Artificial Intelligence (CAI), 61-68*. [doi:10.1109/cai64502.2025.00017](https://doi.org/10.1109/cai64502.2025.00017) | FIN-18 |
| Wu et al. (2025). A Model Fusion Approach for Enhancing Credit Approval Decision Making. *2025 Artificial Intelligence for Business (AIxB), 35-40*. [doi:10.1109/aixb65684.2025.00013](https://doi.org/10.1109/aixb65684.2025.00013) | FIN-03 |
| Alfatemi et al. (2024). Identifying Distributed Denial of Service Attacks through Multi-Model Deep Learning Fusion and Combinatorial Analysis. *Journal of Network and Systems Management 33(1)*. [doi:10.1007/s10922-024-09882-0](https://doi.org/10.1007/s10922-024-09882-0) | CYB-03 |
| Owusu et al. (2023). Enhancing ML-Based DoS Attack Detection Through Combinatorial Fusion Analysis. *2023 IEEE Conference on Communications and Network Security (CNS), 1-6*. [doi:10.1109/cns59707.2023.10288981](https://doi.org/10.1109/cns59707.2023.10288981) | CYB-03 |
| Owusu et al. (2025). Generalizable Multi-Model Fusion for Multi-Class DoS Detection Using Cognitive Diversity and Rank-Score Analysis. *ACM Transactions on Privacy and Security 28(3), 1-37*. [doi:10.1145/3749374](https://doi.org/10.1145/3749374) | CYB-03 |
| Han and Wu (2026). Validation-Stage Combinatorial Fusion Analysis for Imbalanced Credit-Card Fraud Detection. *arXiv preprint arXiv:2606.10393*. [arXiv:2606.10393](https://arxiv.org/abs/2606.10393) | FIN-09 |
| Owusu et al. (2025). Robust Intrusion Detection With Combinatorial Fusion and Generative Artificial Intelligence. *Computer 58(4), 46-57*. [doi:10.1109/mc.2024.3524302](https://doi.org/10.1109/mc.2024.3524302) | CYB-02 |
| Alfatemi et al. (2024). Advancing NCAA March Madness Forecasts Through Deep Learning and Combinatorial Fusion Analysis. *Lecture Notes in Networks and Systems, 539-560*. [doi:10.1007/978-3-031-66431-1_38](https://doi.org/10.1007/978-3-031-66431-1_38) | SPT-01 |
| Wu et al. (2026). NCAA Bracket Prediction Using Machine Learning and Combinatorial Fusion Analysis. *arXiv preprint arXiv:2603.10916*. [arXiv:2603.10916](https://arxiv.org/abs/2603.10916) | SPT-01 |
| Mitra et al. (2024). Appliance Identification via Combinatorial Fusion Analysis-Assisted Bayesian-Optimized Classifier. *IEEE Transactions on Smart Grid 15(1), 1165-1176*. [doi:10.1109/tsg.2023.3286949](https://doi.org/10.1109/tsg.2023.3286949) | ENR-08 |
| Tang et al. (2021). Improving Data and Prediction Quality of High-Throughput Perovskite Synthesis with Model Fusion. *Journal of Chemical Information and Modeling 61(4), 1593-1602*. [doi:10.1021/acs.jcim.0c01307](https://doi.org/10.1021/acs.jcim.0c01307) | CHM-09 |
| Hsu et al. (2022). Improving SDG Classification Precision Using Combinatorial Fusion. *Sensors 22(3), 1067*. [doi:10.3390/s22031067](https://doi.org/10.3390/s22031067) | TXT-06 |
| Xu et al. (2025). Enhancing SDG-Text Classification with Combinatorial Fusion Analysis and Generative AI. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 58-65*. [doi:10.1109/picom68402.2025.00014](https://doi.org/10.1109/picom68402.2025.00014) | TXT-06 |
| Patten et al. (2025). Enhancing Sentiment Classification with Machine Learning and Combinatorial Fusion. *2025 IEEE Conference on Pervasive and Intelligent Computing (PICom), 74-81*. [doi:10.1109/picom68402.2025.00016](https://doi.org/10.1109/picom68402.2025.00016) | TXT-01 |
| Ho et al. (2019). Sentiment Analysis on Tweets Using Machine Learning and Combinatorial Fusion. *2019 IEEE Intl Conf on Dependable, Autonomic and Secure Computing, Intl Conf on Pervasive Intelligence and Computing, Intl Conf on Cloud and Big Data Computing, Intl Conf on Cyber Science and Technology Congress (DASC/PiCom/CBDCom/CyberSciTech), 1066-1071*. [doi:10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191](https://doi.org/10.1109/dasc/picom/cbdcom/cyberscitech.2019.00191) | TXT-02 |
| Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808) | MED-03, MED-04, CYB-11, PHY-04 |
| Yang et al. (2005). Consensus Scoring Criteria for Improving Enrichment in Virtual Screening. *Journal of Chemical Information and Modeling 45(4), 1134-1146*. [doi:10.1021/ci050034w](https://doi.org/10.1021/ci050034w) | MS-25 |

The diversity-aware selection used throughout (drop models no better than chance; sort the cognitive diversity of every pair; keep the models in pairs at or above the knee; then the best performers) is from Xu et al. (2026). Diversity-Aware Ensemble of Quantum-Classical Models via Combinatorial Fusion. *arXiv preprint arXiv:2610.13808*. [arXiv:2610.13808](https://arxiv.org/abs/2610.13808)

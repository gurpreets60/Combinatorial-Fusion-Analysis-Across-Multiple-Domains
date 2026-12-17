"""MED-06: early readmission of diabetic patients. 101,766 inpatient encounters of diabetic patients from 130 US hospitals
(1999-2008), each with demographics, admission and discharge codes, length of stay, laboratory and medication changes;
predict whether the patient came back within 30 days. Strack et al.'s own inclusion rules are followed: the first encounter
of each patient only, and no encounter that ended in death or discharge to a hospice.
Measure: AUC; average precision also reported.
Phase 2: five very different models, selection by the knee of cognitive diversity only.
Run: .venv/bin/python -I projects/Biology/MED-06_early_readmission_of_diabetic_patients/run.py"""
from pathlib import Path

import pandas as pd

from cfa import fetch, run_project, unzip

HERE = Path(__file__).resolve().parent
d = unzip(fetch("https://archive.ics.uci.edu/static/public/296/diabetes+130-us+hospitals+for+years+1999-2008.zip", "MED-06"))
df = pd.read_csv(d / "diabetic_data.csv", na_values="?", low_memory=False)
n_all = len(df)

# the paper's own inclusion rules
dead = {11, 13, 14, 19, 20, 21}                                   # expired, or discharged to a hospice
df = df.drop_duplicates(subset="patient_nbr", keep="first")       # the primary admission of each patient
df = df[~df["discharge_disposition_id"].isin(dead)].reset_index(drop=True)
y = (df.pop("readmitted") == "<30").astype(int).to_numpy()


def icd9(code) -> str:
    """The paper's grouping of a primary diagnosis (its Table 2)."""
    if pd.isna(code):
        return "missing"
    s = str(code)
    if s.startswith(("E", "V")):
        return "other"
    v = float(s)
    if 250 <= v < 251:
        return "diabetes"
    for lo, hi, name in ((390, 460, "circulatory"), (460, 520, "respiratory"), (520, 580, "digestive"),
                         (800, 1000, "injury"), (710, 740, "musculoskeletal"), (580, 630, "genitourinary"),
                         (140, 240, "neoplasms")):
        if lo <= v < hi:
            return name
    return {785: "circulatory", 786: "respiratory", 787: "digestive", 788: "genitourinary"}.get(int(v), "other")


for c in ("diag_1", "diag_2", "diag_3"):
    df[c] = df[c].map(icd9)
df["age"] = df["age"].str.extract(r"\[(\d+)-")[0].astype(float) + 5   # [70-80) -> 75, so the order is kept
df = df.drop(columns=["encounter_id", "patient_nbr", "weight"])   # identifiers; weight is 97% missing
for c in ("admission_type_id", "discharge_disposition_id", "admission_source_id"):
    df[c] = df[c].astype(str)                                     # code numbers, not quantities

run_project(
    "MED-06", "Early readmission of diabetic patients", df, y, "binary", "auc", HERE, phase=2, extra=("ap",),
    paper="Strack B., DeShazo J.P., Gennings C., Olmo J.L., Ventura S., Cios K.J., Clore J.N. (2014). Impact of HbA1c "
          "measurement on hospital readmission rates: analysis of 70,000 clinical database patient records. BioMed "
          "Research International 2014, 781670 (open access)",
    published={},
    notes=[f"The paper reports odds ratios from a multinomial logistic model (readmitted early, late or not), not a "
           f"predictive measure, so there is no number of theirs to beat: ours is the first predictive number on this "
           f"data. Its finding is that measuring HbA1c is associated with fewer early readmissions, so the A1C result "
           f"is kept here as a category with 'not measured' as one of its levels (83% of encounters), as in the paper.",
           f"Inclusion: {n_all:,} encounters in the file; the first encounter of each patient and no death or hospice "
           f"discharge leaves {len(df):,} (the paper reports 69,984, 11 more: the set of discharge codes counted as "
           f"death or hospice is not listed there). Early readmissions: {y.sum():,} ({y.mean():.1%}).",
           "The three diagnosis columns hold 716 ICD-9 codes; they are grouped into the paper's nine groups "
           "(circulatory, respiratory, digestive, diabetes, injury, musculoskeletal, genitourinary, neoplasms, other).",
           "Age is kept as the middle of its ten-year bracket, so its order is used; the admission type, discharge "
           "disposition and admission source are code numbers and are kept as categories.",
           "Late readmissions (after 30 days, 34% of encounters) count as not readmitted here, as in the paper's "
           "early-readmission comparison."])

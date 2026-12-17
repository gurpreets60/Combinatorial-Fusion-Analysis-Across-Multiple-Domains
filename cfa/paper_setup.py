"""Does a different model than the paper's beat the paper's model, in the paper's own set-up? And does CFA?
In run order, for each project of the list below:
  1. the paper's outer splits (k-fold, N x 2-fold or repeated hold-out; at most ten of them)
  2. inside each training part, as in every project: the ten models scored out of fold (five folds) and refitted on the
     whole training part; the best single model and CFA's choice (Xu et al.'s selection, six kept) chosen there
  3. every model, the best single model and CFA's choice scored once on the outer test part
  4. over the outer splits, against our version of the paper's model: the model with the best mean (known only afterwards),
     the best single model chosen inside each training part, and CFA's choice; paired over the splits, corrected resampled
     t-test (Nadeau & Bengio 2003)
Writes <project folder>/paper_setup.json and projects/PAPER_SETUP.md (with the projects whose paper used the official split,
read from their saved runs).
Run: .venv/bin/python -I -m cfa.paper_setup [ID ...]      (no ID: all; 'report': only the report)"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
from sklearn.model_selection import KFold, StratifiedKFold, train_test_split

from . import metrics as M
from .core import search
from .models import CLASSIFIERS, LABEL, REGRESSORS, score_all
from .run import across_splits, folds
from .tables import load_all, read
from .metrics import pval

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "data" / "_paper_setup"
# key of the table: (set-up, measure, the paper's model in our panel, the paper's numbers {who: value}, note)
#   set-up: ("kfold", folds, repeats) | ("holdout", splits, test share) | ("balanced", splits, rows per class)
SPECS = {
    "Agriculture__AGR-01_dry_bean_variety_from_images": (("kfold", 10, 1), "accuracy", "svm",
        {"SVM": 0.9313, "decision tree": 0.9252, "multilayer perceptron": 0.9173, "k nearest neighbours": 0.8792}, "Koklu & Ozkan 2020"),
    "Agriculture__AGR-02_rice_variety_cammeo_vs_osmancik": (("kfold", 10, 1), "accuracy", "lr",
        {"logistic regression": 0.9302, "multilayer perceptron": 0.9286, "SVM": 0.9283, "decision tree": 0.9249, "random forest": 0.9239, "naive Bayes": 0.9171,
         "k nearest neighbours": 0.8858}, "Cinar & Koklu 2019"),
    "Agriculture__AGR-03_raisin_variety_kecimen_vs_besni": (("kfold", 10, 1), "accuracy", "svm",
        {"SVM": 0.8644, "multilayer perceptron": 0.8633, "logistic regression": 0.8522}, "Cinar et al. 2020"),
    "Agriculture__AGR-04_pumpkin_seed_variety": (("kfold", 10, 1), "accuracy", "svm",
        {"SVM": 0.8864, "multilayer perceptron": 0.8852, "logistic regression": 0.8792, "k nearest neighbours": 0.8764, "random forest": 0.8756}, "Koklu et al. 2021"),
    "Agriculture__AGR-10_wine_quality_from_lab_tests__red": (("kfold", 5, 2), "mae", "svr",
        {"SVM": 0.46, "neural network": 0.51, "multiple regression": 0.50}, "Cortez et al. 2009 (20 runs of 5-fold; 2 runs here)"),
    "Agriculture__AGR-10_wine_quality_from_lab_tests__white": (("kfold", 5, 2), "mae", "svr",
        {"SVM": 0.45, "neural network": 0.58, "multiple regression": 0.59}, "Cortez et al. 2009 (20 runs of 5-fold; 2 runs here)"),
    "Biology__BIO-03_yeast_protein_localization": (("kfold", 10, 1), "accuracy", None, {"their probabilistic system": 0.55}, "Horton & Nakai 1996"),
    "Biology__BIO-04_kingdom_from_codon_usage": (("kfold", 5, 1), "accuracy", "knn", {"1-nearest neighbour": 0.966, "random forest": 0.9298}, "Khomtchouk 2020"),
    "Biology__MED-01_heart_failure_survival": (("holdout", 10, 0.2), "mcc", "rf",
        {"random forest": 0.384, "decision tree": 0.376, "gradient boosting": 0.367}, "Chicco & Jurman 2020 (100 random 80/20 splits; 10 here)"),
    "Biology__MED-02_breast_cancer_diagnosis_wisconsin_wdbc": (("kfold", 10, 1), "accuracy", None,
        {"one separating plane on three features": 0.97}, "Street et al. 1993"),
    "Biology__MED-10_glioma_grade_lgg_vs_gbm": (("kfold", 10, 1), "accuracy", None, {"their feature selection and ensemble": 0.876}, "Tasci et al. 2022"),
    "Biology__MED-23_cardiac_arrhythmia": (("kfold", 10, 1), "accuracy", None, {"VFI5": 0.62, "naive Bayes": 0.50, "nearest neighbour": 0.53},
        "Guvenir et al. 1997; their naive Bayes used discretised inputs, ours (Gaussian, 278 inputs) reaches 0.13, so no version of theirs is paired"),
    "Biology__MED-26_indian_liver_patients_ilpd": (("holdout", 10, 0.3), "accuracy", "lr", {"logistic regression": 0.7131, "SVM": 0.794},
        "Straw & Wu 2022 (100 random 70/30 splits; 10 here)"),
    "Finance__FIN-02_german_credit_scoring": (("kfold", 2, 5), "auc", "svm",
        {"SVM": 0.799, "neural network": 0.791, "random forest": 0.789, "logistic regression": 0.784, "k nearest neighbours": 0.772,
         "average of all their models (AvgS)": 0.807}, "Lessmann et al. 2015 (10 x 2-fold; 5 x 2 here)"),
    "Finance__FIN-03_credit_card_approval_australian_quinlan": (("kfold", 2, 5), "auc", "lr",
        {"logistic regression": 0.931, "random forest": 0.931, "average of all their models (AvgS)": 0.931}, "Lessmann et al. 2015 (10 x 2-fold; 5 x 2 here)"),
    "Others__ENR-01_combined_cycle_power_plant_output": (("kfold", 2, 5), "rmse", "rf", {"bagged REP trees": 3.79}, "Tufekci 2014 (5 x 2-fold)"),
    "Others__PHY-03_pulsar_candidates_htru2": (("balanced", 10, 200), "gmean", "mlp",
        {"multilayer perceptron": 0.931, "C4.5": 0.926, "SVM": 0.919, "naive Bayes": 0.902}, "Lyon et al. 2016 (200 + 200 to train, the rest to test)"),
    "Others__SOC-03_two_year_recidivism_compas": (("holdout", 10, 0.2), "accuracy", "lr",
        {"logistic regression": 0.666, "nonlinear SVM": 0.652, "COMPAS": 0.654}, "Dressel & Farid 2018 (1,000 random 80/20 splits; 10 here)"),
    "Manufacturing_and_Supply_Chain__MFG-08_garment_team_productivity": (("kfold", 10, 1), "mae", "mlp", {"deep neural network": 0.086},
        "Al Imran et al. 2019 (split not given; 10-fold here)"),
    "Others__CHM-02_superconductor_critical_temperature": (("holdout", 5, 1 / 3), "rmse", "xgb", {"XGBoost": 9.5, "multiple regression": 17.6},
        "Hamidieh 2018 (25 random 2/3 : 1/3 splits; 5 here)"),
}
# Projects whose paper used the data set's own test set: the saved main run is already the paper's set-up.
OFFICIAL = {
    "Robotics/ROB-06_human_activity_recognition_smartphone": ("svm", {"multiclass SVM": 0.96}, "Anguita et al. 2013"),
    "Others/SOC-01_income_above_50k_adult_census": ("nb", {"NBTree": 0.859, "C4.5": 0.8446, "naive Bayes": 0.8388}, "adult.names (Kohavi 1996)"),
    "Others/VIS-01_letter_recognition": (None, {"adaptive classifiers (a little over 80%)": 0.80}, "Frey & Slate 1991"),
    "Robotics/ROB-08_building_and_floor_from_wi_fi_fingerprin": ("knn", {"1-nearest neighbour": 0.8992}, "Torres-Sospedra et al. 2014"),
    "Others/ENR-05_office_occupancy_detection/test1": (None, {"linear discriminant": 0.979, "random forest": 0.9553}, "Candanedo & Feldheim 2016 (LDA not among our five)"),
    "Others/ENR-05_office_occupancy_detection/test2": (None, {"linear discriminant": 0.9933, "random forest": 0.9806}, "Candanedo & Feldheim 2016"),
    "Others/ENR-03_appliance_energy_use_in_a_house": ("xgb", {"gradient boosting": 66.65, "random forest": 68.48, "SVM (radial)": 70.74}, "Candanedo et al. 2017"),
    "Finance/FIN-10_caravan_insurance_buyers_coil_2000": (None, {"challenge winner (naive Bayes), buyers in the top 800": 121}, "CoIL 2000 (measured as AUC here)"),
    "Others/CYB-01_network_intrusion_nsl_kdd": (None, {"NBTree (trained on 20% of the training file)": 0.8202}, "Tavallaee et al. 2009 (all of the training file here)"),
}


def outer(y, task, spec, seed=0):
    kind, a, b = spec
    idx, strat = np.arange(len(y)), (None if task == "regression" else y)
    if kind == "kfold":
        cv = (KFold if task == "regression" else StratifiedKFold)
        return [s for r in range(b) for s in cv(a, shuffle=True, random_state=seed + r).split(idx, strat if strat is not None else idx)]
    if kind == "holdout":
        return [train_test_split(idx, test_size=b, random_state=seed + r, stratify=strat) for r in range(a)]
    out = []                                                       # balanced: b rows of each class to train, the rest to test
    for r in range(a):
        g = np.random.default_rng(seed + r)
        tr = np.sort(np.concatenate([g.choice(np.flatnonzero(y == c), b, replace=False) for c in np.unique(y)]))
        out.append((tr, np.setdiff1d(idx, tr)))
    return out


def run_one(key):
    t = read(load_all()[key])
    spec, metric, theirs, pub, who = SPECS[key]
    X, y, task = t["X"], np.asarray(t["y"]), t["task"]
    k = int(y.max()) + 1 if task != "regression" else 2
    names = REGRESSORS if task == "regression" else CLASSIFIERS
    rows, t0 = [], time.time()
    for i, (tr, te) in enumerate(outer(y, task, spec)):
        XA, XB = X.iloc[tr].reset_index(drop=True), X.iloc[te].reset_index(drop=True)
        SA, SB, _ = score_all(names, XA, y[tr], folds(y[tr], task, seed=i), XB, task, k, cache=CACHE / key, seed=i, log=lambda _: None)
        R = search(SA, SB, y[tr], y[te], task, metric, names, n=6, k=k)
        rows.append({"models": {m["model"]: m["test_score"] for m in R["models"]}, "best_single": R["picks"]["best_single"]["test"],
                     "best_single_model": R["picks"]["best_single"]["group"][0], "cfa": R["picks"].get("cfa", {}).get("test"),
                     "cfa_choice": (lambda c: f"{c['type']} of {'+'.join(c['group'])}" if c else None)(R["picks"].get("cfa")), "n_train": len(tr), "n_test": len(te)})
        print(f"  {key[:40]} split {i + 1}: best single {rows[-1]['best_single_model']} {rows[-1]['best_single']:.4f}, CFA {rows[-1]['cfa'] or float('nan'):.4f} "
              f"({time.time() - t0:.0f} s)", flush=True)
    out = {"key": key, "id": t["id"], "folder": t["folder"], "setup": spec, "metric": metric, "paper_model": theirs, "published": pub, "source": who,
           "rows": rows, "names": names, "minutes": round((time.time() - t0) / 60, 1)}
    (ROOT / t["folder"] / "paper_setup.json").write_text(json.dumps(out, indent=1))
    return out


def compare(R):
    """Means over the outer splits and the paired tests against our version of the paper's model."""
    s = 1 if M.HIGHER[R["metric"]] else -1
    rows = R["rows"]
    ratio = np.mean([r["n_test"] / r["n_train"] for r in rows])
    mean = {m: float(np.mean([r["models"][m] for r in rows])) for m in R["names"]}
    sd = {m: float(np.std([r["models"][m] for r in rows], ddof=1)) for m in R["names"]}
    top = max(R["names"], key=lambda m: s * mean[m])
    series = {"best by mean": [r["models"][top] for r in rows], "best single, chosen inside": [r["best_single"] for r in rows]}
    if all(r["cfa"] is not None for r in rows):
        series["CFA, chosen inside"] = [r["cfa"] for r in rows]
    out = {"mean": mean, "sd": sd, "top": top, "series": {k: float(np.mean(v)) for k, v in series.items()}}
    base = R["paper_model"]
    if base:
        b = np.array([r["models"][base] for r in rows])
        out["tests"] = {k: {"diff": float(np.mean(s * (np.array(v) - b))), **across_splits(s * (np.array(v) - b), ratio)} for k, v in series.items()}
    if "CFA, chosen inside" in series:
        d = s * (np.array(series["CFA, chosen inside"]) - np.array(series["best single, chosen inside"]))
        out["cfa_vs_best_single"] = {"diff": float(d.mean()), **across_splits(d, ratio)}
    return out


def verdict(t):
    return {"beat the best single model": "better", "worse than the best single model": "worse"}.get(t["verdict"], "no difference shown")


def report():
    L = ["# A different model, or CFA, against the paper's model in the paper's own set-up", "",
         "Generated by `cfa/paper_setup.py`. For each project the paper's own way of splitting was repeated (at most ten outer splits). Inside",
         "each training part the ten models were scored out of fold, and the best single model and CFA's choice were chosen there, as in every",
         "project; then everything was scored once on the outer test part. \"Our version\" is the model of our panel of the same kind as the",
         "paper's, with our fixed settings. Tests are paired over the outer splits (corrected resampled t-test, Nadeau & Bengio 2003);",
         "\"better\" or \"worse\" only where p < 0.05.", "",
         "| Project | Set-up | Measure | Paper's best | Our version of the paper's model | Best of our ten by mean | Best single chosen inside | CFA chosen inside |"
         " Best other minus ours (p) | CFA minus our version (p) | CFA minus best single (p) |", "|---|---|---|---|---|---|---|---|---|---|---|"]
    for key in SPECS:
        t = load_all().get(key)
        f = ROOT / read(t)["folder"] / "paper_setup.json" if t else None
        if not f or not f.exists():
            continue
        R = json.loads(f.read_text())
        R["paper_model"], R["source"] = SPECS[key][2], SPECS[key][4]       # the current choice of the paired model and the note
        C = compare(R)
        kind, a, b = R["setup"]
        setup = {"kfold": f"{a}-fold" + (f" x {b}" if b > 1 else ""), "holdout": f"{a} random {round((1 - b) * 100)}/{round(b * 100)} splits",
                 "balanced": f"{a} draws of {b} per class to train"}[kind]
        pw, pv = max(R["published"].items(), key=lambda kv: kv[1] * (1 if M.HIGHER[R["metric"]] else -1))
        base = R["paper_model"]
        ours = f"{LABEL[base]} {C['mean'][base]:.4f} (sd {C['sd'][base]:.4f})" if base else "-"
        T = C.get("tests", {})
        cell = lambda k: f"{T[k]['diff']:+.4f} ({pval(T[k]['p'])}, {verdict(T[k])})" if k in T else "-"
        cv = C.get("cfa_vs_best_single")
        L.append(f"| [{R['id']}]({R['folder'].removeprefix('projects/')}/RESULTS.md) | {setup} | {M.NAMES[R['metric']]} | {pw} {pv} ({R['source']}) | {ours} | "
                 f"{LABEL[C['top']]} {C['mean'][C['top']]:.4f} | {C['series']['best single, chosen inside']:.4f} | "
                 f"{C['series'].get('CFA, chosen inside', float('nan')):.4f} | {cell('best by mean')} | {cell('CFA, chosen inside')} | "
                 + (f"{cv['diff']:+.4f} ({pval(cv['p'])}, {verdict(cv)}) |" if cv else "- |"))
    L += ["", "## Papers that used the data set's own test set", "",
          "Here the project's main run already is the paper's set-up: one test set, so no repeated splits. Every model's test value is from that run.", "",
          "| Project | Measure | Paper's best | Our version of the paper's model | Best of our models on the test set | Best single chosen on training | CFA chosen on training |",
          "|---|---|---|---|---|---|---|"]
    for d, (base, pub, who) in OFFICIAL.items():
        f = ROOT / "projects" / d / "results.json"
        if not f.exists():
            continue
        R = json.loads(f.read_text())
        s = 1 if M.HIGHER[R["metric"]] else -1
        tv = {m["model"]: m["test_score"] for m in R["models"]}
        top = max(tv, key=lambda m: s * tv[m])
        pw, pv = max(pub.items(), key=lambda kv: kv[1] * s)
        b, c = R["picks"]["best_single"], R["picks"].get("cfa")
        L.append(f"| [{R['id']}]({d}/RESULTS.md) | {M.NAMES[R['metric']]} | {pw} {pv} ({who}) | {(LABEL[base] + ' ' + format(tv[base], '.4f')) if base in tv else '-'} | "
                 f"{LABEL.get(top, top)} {tv[top]:.4f} | {LABEL.get(b['group'][0], b['group'][0])} {b['test']:.4f} | {c['test']:.4f} |")
    (ROOT / "projects" / "PAPER_SETUP.md").write_text("\n".join(L) + "\n")
    print("projects/PAPER_SETUP.md written")


if __name__ == "__main__":
    args = sys.argv[1:]
    if args != ["report"]:
        for key in [k for a in args for k in SPECS if a in k] if args else SPECS:     # in the order given
            print(key, flush=True)
            run_one(key)
    report()

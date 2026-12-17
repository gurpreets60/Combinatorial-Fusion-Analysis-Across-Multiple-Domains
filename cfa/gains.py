"""By how much did CFA beat the best single model? Reads every saved results.json and writes projects/GAINS.md.
Run: .venv/bin/python -I -m cfa.gains

  1. every run: CFA's choice against the best single model, both chosen on the training part and scored once on the test part.
     The gain is in the measure's own units (+ = CFA better) and as the share of the error removed: for a measure where 1 is
     perfect (accuracy, AUC, F1, NDCG ...) the error is 1 - value; for an error measure (RMSE, MAE, cost ...) it is the value.
  2. the same by kind of design: five or ten models on the same inputs, or scoring systems that see different information
     (ready-made scores, one model per view).
  3. against the papers: only where our number comes from the paper's own split, test set or set-up (the list below)."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from .metrics import HIGHER, NAMES
from .models import LABEL
from .summary import load
from .metrics import pval

ROOT = Path(__file__).resolve().parents[1]
BOUNDED = {"accuracy", "auc", "f1", "f1_macro", "macro_f1", "weighted_f1", "mcc", "gmean", "ap", "balanced_accuracy", "r2", "gar4", "q_auc", "q_ndcg10", "q_spearman",
           "q_ap", "q_top1"}
SHORT = {"beat the best single model": "beat", "no gain shown": "no gain shown", "worse than the best single model": "worse"}


def design(R):
    d = R["_dir"]
    if R.get("phase") == "ready-made" or d.endswith("/views"):
        return "different information"
    return "same inputs"


def error_cut(metric, b, c):
    """Share of the best single model's error that CFA removed (negative: CFA added error)."""
    if HIGHER[metric]:
        if metric not in BOUNDED or b >= 1:
            return None
        return ((1 - b) - (1 - c)) / (1 - b)
    return (b - c) / b if b else None


def rows():
    out = []
    for R in load():
        b, c = R["picks"]["best_single"], R["picks"].get("cfa")
        if not c:
            continue
        s = 1 if HIGHER[R["metric"]] else -1
        O = R.get("one_vs_many") or {}
        out.append({"R": R, "id": R["id"], "title": R["title"], "dir": R["_dir"], "design": design(R), "metric": R["metric"],
                    "best": b["test"], "best_name": LABEL.get(b["group"][0], b["group"][0]), "cfa": c["test"],
                    "cfa_name": f"{c['type']} of {'+'.join(c['group'])}", "gain": s * (c["test"] - b["test"]),
                    "ci": R["bootstrap"]["cfa"]["diff_vs_best_single"], "verdict": SHORT[R["bootstrap"]["cfa"]["verdict"]],
                    "cut": error_cut(R["metric"], b["test"], c["test"]), "n_test": R["n_test"],
                    "splits": (O["cfa_ahead"], O["n"], O["mean_diff"], SHORT.get(O.get("across", {}).get("verdict"), "-"),
                               O.get("across", {}).get("p")) if O else None})
    return out


def pct(x):
    return "-" if x is None else f"{100 * x:+.1f}%"


def link(r):
    return f"[{r['id']}]({r['dir'].removeprefix('projects/')}/RESULTS.md)"


def split_text(r):
    if not r["splits"]:
        return "-"
    a, n, m, v, p = r["splits"]
    return f"{a} of {n}, mean {m:+.4f}" + (f", {pval(p)} ({v})" if p is not None else "")


# ------------------------------------------------------------------------------------------------ against the papers
def _r(d):
    return json.loads((ROOT / d / "results.json").read_text())


def _pub(d, start):
    return next(v for k, v in _r(d)["published"].items() if k.startswith(start))


def _rep(d, start):
    return next(v for k, v in _r(d)["reproduced"].items() if k.startswith(start))


def _test(d, pick):
    return _r(d)["picks"][pick]["test"]


def _smse(d, pick):
    """Standardised mean squared error (MSE over the variance of the test targets), the measure of Rasmussen & Williams."""
    z = np.load(ROOT / d / "arrays.npz")
    return _r(d)["picks"][pick]["test"] ** 2 / z["yB"].var()


def _ovm(d, key):
    return _r(d)["one_vs_many"][key]


def _u(d, bench, key):
    """units.json: the forecasts in their own units against an outside benchmark (key: ext, single or cfa)."""
    return json.loads((ROOT / d / "units.json").read_text())["outside"][bench]["values"][key]


def _w(d, key):
    """whole_period.json (ENV-09): mean NSE over the basins, every day scored by a choice made on the other half."""
    return json.loads((ROOT / d / "whole_period.json").read_text())["mean"][key]


P = "projects/"
PAPERS = [
    # (project, run folder, measure, the paper's best and its source, our best single, CFA, what was compared)
    ("FIN-10", P + "Finance/FIN-10_caravan_insurance_buyers_coil_2000", "buyers among the top 800 (higher is better)",
     lambda d: (121, "challenge winner (naive Bayes)"), lambda d: _rep(d, "owners in the top 800, best single"), lambda d: _rep(d, "owners in the top 800, CFA"),
     "the challenge's own training and test files"),
    ("ROB-04", P + "Robotics/ROB-04_robot_arm_inverse_dynamics_sarcos", "standardised MSE (lower is better)",
     lambda d: (0.011, "Gaussian process"), lambda d: _smse(d, "best_single"), lambda d: _smse(d, "cfa"), "the official test set"),
    ("ROB-06", P + "Robotics/ROB-06_human_activity_recognition_smartphone", "accuracy",
     lambda d: (0.96, "multiclass SVM"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the official split by person"),
    ("BIO-09", P + "Biology/BIO-09_forest_cover_type", "accuracy",
     lambda d: (0.7058, "their neural network (our version of it, same split: 0.7302)"), lambda d: _test(d, "best_single"),
     lambda d: _test(d, "cfa"), "the official 15,120 training cells and 565,892 test cells"),
    ("SOC-01", P + "Others/SOC-01_income_above_50k_adult_census", "accuracy",
     lambda d: (0.859, "NBTree"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the official training and test files"),
    ("VIS-01", P + "Others/VIS-01_letter_recognition", "accuracy",
     lambda d: (0.80, "adaptive classifiers (a little over 80%)"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "first 16,000 to train, last 4,000 to test"),
    ("ROB-08", P + "Robotics/ROB-08_building_and_floor_from_wi_fi_fingerprin", "building and floor hit rate",
     lambda d: (0.8992, "1-nearest neighbour"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the official validation set"),
    ("ENR-05 (test 1)", P + "Others/ENR-05_office_occupancy_detection/test1", "accuracy",
     lambda d: (0.979, "linear discriminant"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the official test set 1 (five models; the paper's LDA is not among them)"),
    ("ENR-05 (test 2)", P + "Others/ENR-05_office_occupancy_detection/test2", "accuracy",
     lambda d: (0.9933, "linear discriminant"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the official test set 2 (five models)"),
    ("ENR-03", P + "Others/ENR-03_appliance_energy_use_in_a_house", "RMSE (lower is better)",
     lambda d: (66.65, "gradient boosting"), lambda d: _test(d, "best_single"), lambda d: _test(d, "cfa"), "the paper's own split"),
    ("CYB-14 (face and fingers)", P + "Cybersecurity/CYB-14_face_and_fingerprint_score_fusion_nist_b/multimodal", "genuine accepts at 0.01% false accepts",
     lambda d: (0.991, "their trained likelihood-ratio fusion"), lambda d: _ovm(d, "best_single_mean"), lambda d: _ovm(d, "cfa_mean"), "mean of 20 random halves, as in the paper"),
    ("CYB-14 (two faces)", P + "Cybersecurity/CYB-14_face_and_fingerprint_score_fusion_nist_b/face", "genuine accepts at 0.01% false accepts",
     lambda d: (0.772, "their trained likelihood-ratio fusion"), lambda d: _ovm(d, "best_single_mean"), lambda d: _ovm(d, "cfa_mean"), "mean of 20 random halves"),
    ("CYB-14 (two fingers)", P + "Cybersecurity/CYB-14_face_and_fingerprint_score_fusion_nist_b/fingerprint", "genuine accepts at 0.01% false accepts",
     lambda d: (0.914, "their trained likelihood-ratio fusion"), lambda d: _ovm(d, "best_single_mean"), lambda d: _ovm(d, "cfa_mean"), "mean of 20 random halves"),
    ("BIO-13", P + "Biology/BIO-13_protein_fitness_from_many_zero_shot_pred", "Spearman, the leaderboard's average",
     lambda d: (0.518, "VenusREM and AIDO Protein-RAG (leaderboard top)"), lambda d: _rep(d, "best single predictor, chosen on other proteins"),
     lambda d: _rep(d, "CFA's choice, chosen on other proteins"), "every experiment; choices made on other proteins"),
    ("CYB-15", P + "Cybersecurity/CYB-15_anomaly_detection_without_labels_adbench", "mean AUC over 47 data sets",
     lambda d: (0.7617, "isolation forest (best of 14 in the paper)"), lambda d: _rep(d, "best single detector, chosen on other sets"),
     lambda d: _rep(d, "CFA's choice, chosen on other sets"), "five 70/30 splits per set; choices made on other sets"),
    ("VIS-05", P + "Others/VIS-05_handwritten_digits_from_six_feature_sets/pooled", "error rate (lower is better)",
     lambda d: (0.015, "trained combiner over six feature sets"), lambda d: 0.033, lambda d: 0.016, "their 500 training and 1,000 test digits"),
]
E9, E10 = P + "Others/ENV-09_river_flow_from_five_hydrological_models", P + "Others/ENV-10_hurricane_intensity_and_track_from_many"
PAPERS += [
    ("ENV-09 (benchmark runs)", E9, "mean NSE over the basins, 1989-1999",
     lambda d: (0.631, "HBV (upper), the best of the paper's ten benchmark runs"), lambda d: _w(d, "best_single"), lambda d: _w(d, "cfa"),
     "the paper's validation period; each half scored by choices made on the other half (448 basins; the paper 447)"),
    ("ENV-09 (the paper's LSTM)", E9, "mean NSE over the basins, 1989-1999",
     lambda d: (0.718, "LSTM ensemble, the paper's best (a network trained on 531 basins' weather and attributes)"), lambda d: _w(d, "best_single"),
     lambda d: _w(d, "cfa"), "as above; CFA fuses only the benchmark runs"),
    ("ENV-10 (HCCA)", E10, "MAE of maximum wind, kt (lower is better)",
     lambda d: (_u(d, "HCCA", "ext"), "HCCA, the paper's corrected consensus, as run by NHC"), lambda d: _u(d, "HCCA", "single"),
     lambda d: _u(d, "HCCA", "cfa"), "the 2023-2024 seasons, items HCCA forecast; forecasts in their own units"),
    ("ENV-10 (official forecast)", E10, "MAE of maximum wind, kt (lower is better)",
     lambda d: (_u(d, "OFCL", "ext"), "NHC's official forecast"), lambda d: _u(d, "OFCL", "single"), lambda d: _u(d, "OFCL", "cfa"),
     "the 2023-2024 seasons; forecasts in their own units"),
    ("MED-41", P + "Biology/MED-41_influenza_hospital_admissions_combining", "MAE of the median forecast (lower is better)",
     lambda d: (_u(d, "FluSight-ensemble", "ext"), "FluSight ensemble (the hub's median of all teams)"), lambda d: _u(d, "FluSight-ensemble", "single"),
     lambda d: _u(d, "FluSight-ensemble", "cfa"), "the 2025-26 season; forecasts in their own units"),
    ("MED-40", P + "Biology/MED-40_covid_19_deaths_combining_forecasting_te/teams_90", "MAE of the median forecast (lower is better)",
     lambda d: (_u(d, "CovidHub-ensemble", "ext"), "CovidHub ensemble (the hub's median of all teams)"), lambda d: _u(d, "CovidHub-ensemble", "single"),
     lambda d: _u(d, "CovidHub-ensemble", "cfa"), "forecast dates in 2026; forecasts in their own units"),
    ("MED-42 (both seasons)", P + "Biology/MED-42_rsv_hospital_admissions_combining_foreca/both_seasons", "MAE of the median forecast (lower is better)",
     lambda d: (_u(d, "hub-ensemble", "ext"), "RSV hub ensemble (the hub's median of all teams)"), lambda d: _u(d, "hub-ensemble", "single"),
     lambda d: _u(d, "hub-ensemble", "cfa"), "the 2024-25 season, items the ensemble forecast; forecasts in their own units"),
    ("MED-42 (2024-25 season)", P + "Biology/MED-42_rsv_hospital_admissions_combining_foreca/season_2024_25", "MAE of the median forecast (lower is better)",
     lambda d: (_u(d, "hub-ensemble", "ext"), "RSV hub ensemble (the hub's median of all teams)"), lambda d: _u(d, "hub-ensemble", "single"),
     lambda d: _u(d, "hub-ensemble", "cfa"), "forecast dates of the 2024-25 season, items the ensemble forecast; forecasts in their own units"),
    ("FCS-03 (unemployment)", P + "Others/FCS-03_us_inflation_growth_and_unemployment_fro/unemployment", "RMSE (lower is better)",
     lambda d: (_u(d, "the consensus", "ext"), "the survey's consensus (mean of every forecaster)"), lambda d: _u(d, "the consensus", "single"),
     lambda d: _u(d, "the consensus", "cfa"), "surveys from 2019; forecasts in their own units"),
]
for _set, _mog in (("rosmap", 0.815), ("brca", 0.829)):
    PAPERS.append((f"BIO-15 ({_set.upper()})", P + f"Biology/BIO-15_multi_omics_classification_one_view_per/{_set}/views", "accuracy",
                   lambda d, v=_mog: (v, "MOGONET, graph networks on the three omics types, mean of five random 70/30 splits"),
                   lambda d: _r(d)["one_vs_many"]["best_single_mean"], lambda d: _r(d)["one_vs_many"]["cfa_mean"],
                   "mean of eleven 70/30 splits (the authors' and ten random); one model per omics type"))
for _task, _chal, _deep in (("locomotion", (0.85, "3-NN, the best challenge entry"), 0.895), ("gestures", (0.88, "CStar (kNN and SVM fused), the best challenge entry"), 0.915)):
    _d = P + f"Robotics/ROB-11_daily_activities_and_gestures_from_body/{_task}"
    _note = lambda d: (f"the challenge's test runs; our best single: five models on all 113 channels; CFA: one model per sensor group "
                       f"(all 113 channels in three groups); CFA over the five models instead: {_test(d.replace('/views', '/pooled'), 'cfa'):.4f}")
    PAPERS += [(f"ROB-11 ({_task})", _d + "/views", "weighted F1 with the Null class", lambda d, c=_chal: c,
                lambda d: _test(d.replace("/views", "/pooled"), "best_single"), lambda d: _test(d, "cfa"), _note),
               (f"ROB-11 ({_task}, deep network)", _d + "/views", "weighted F1 with the Null class",
                lambda d, v=_deep: (v, "DeepConvLSTM (Ordonez & Roggen 2016), a deep network on the raw windows"),
                lambda d: _test(d.replace("/views", "/pooled"), "best_single"), lambda d: _test(d, "cfa"), "as above")]
PAPERS.append(("FCS-01", P + "Others/FCS-01_combining_the_m4_competition_s_forecasti", "OWA over all 100,000 series (lower is better)",
               lambda d: (0.8209, "Smyl's hybrid ES-RNN, the competition's winner"),
               lambda d: json.loads((ROOT / d / "crossfit.json").read_text())["owa"]["best_single"],
               lambda d: json.loads((ROOT / d / "crossfit.json").read_text())["owa"]["cfa"], "every series scored by choices made on other series (five folds)"))
# Crystal stability (CHM-10): the live leaderboard's own setting, every material scored by choices made on the other folds
PAPERS.append(("CHM-10", P + "Others/CHM-10_crystal_stability_from_many_machine_lear", "MAE of the formation energy, eV/atom (lower is better)",
               lambda d: (json.loads((ROOT / d / "crossfit.json").read_text())["mae"]["best model's own MAE over the same materials"],
                          "the best of the 82 models on the leaderboard, by its own MAE over these materials"),
               lambda d: json.loads((ROOT / d / "crossfit.json").read_text())["mae"]["best_single"],
               lambda d: json.loads((ROOT / d / "crossfit.json").read_text())["mae"]["cfa"],
               "all 248,440 materials, each scored by a combination chosen on the other folds (five folds); energies in their own units"))
# Accuracy estimation (BIO-17, BIO-21): every target scored by choices made on the other folds, as the assessments rank the groups
for pid, folder in (("BIO-21 (correlation)", "Biology/BIO-21_protein_model_accuracy_from_the_casp16_a/pearson"),
                    ("BIO-21 (top model)", "Biology/BIO-21_protein_model_accuracy_from_the_casp16_a/top1")):
    PAPERS.append((pid, P + folder, "mean over all 35 CASP16 targets",
                   lambda d: (_rep(d, "QA"), "the best single estimation group of CASP16, over the same targets"),
                   lambda d: _rep(d, "best single group"), lambda d: _rep(d, "CFA's choice"),
                   "every target scored by choices made on the other targets (five folds)"))
# Retrieval (TXT-17): the competition's own best entry, every topic scored by choices made on the other folds
PAPERS.append(("TXT-17", P + "Others/TXT-17_fusing_the_trec_covid_participants_own_r", "NDCG@10 over all 50 topics",
               lambda d: (_rep(d, "UPrrf102"), "UPrrf102-wt-r5, the round's best entry (itself a fusion of about 100 runs)"),
               lambda d: _rep(d, "best single run"), lambda d: _rep(d, "CFA's choice"),
               "every topic scored by choices made on the other topics (five folds)"))
# Search (TXT-11): the paper's fusion of BM25 and MiniLM against CFA over seven systems, every test query, NDCG@10
for s, t in {"scifact": "SciFact", "nfcorpus": "NFCorpus", "fiqa": "FiQA", "arguana": "ArguAna", "scidocs": "SCIDOCS", "trec_covid": "TREC-COVID"}.items():
    PAPERS.append((f"TXT-11 ({t})", P + f"Others/TXT-11_hybrid_search_lexical_and_dense_retrieva/{s}", "NDCG@10, every test query",
                   lambda d: (_rep(d, "BM25 + MiniLM, 0.2 and 0.8"), "the paper's fusion of BM25 and MiniLM (weights 0.2, 0.8), reproduced"),
                   lambda d: _rep(d, "best single system, chosen on the other queries"), lambda d: _rep(d, "CFA's choice, chosen on the other queries"),
                   "every test query; choices made on the other queries"))


def papers():
    L = ["| Project | Measure | Paper's best | Our best single | CFA | CFA minus the paper (+ = CFA better) | Compared on |", "|---|---|---|---|---|---|---|"]
    for pid, d, meas, paper, best, cfa, how in PAPERS:
        if not (ROOT / d / "results.json").exists():
            continue
        try:
            (pv, who), b, c = paper(d), best(d), cfa(d)
            how = how(d) if callable(how) else how
        except (StopIteration, KeyError, FileNotFoundError):
            continue
        s = -1 if "lower is better" in meas or "error rate" in meas else 1
        L.append(f"| [{pid}]({d.removeprefix('projects/')}/RESULTS.md) | {meas} | {pv:.4g} ({who}) | {b:.4g} | **{c:.4g}** | {s * (c - pv):+.4g} | {how} |")
    return L


def main():
    rs = rows()
    L = ["# How much CFA gained", "", f"Generated by `cfa/gains.py` from the {len(rs)} saved runs where CFA was possible. In every run the best single model and",
         "CFA's choice were both chosen on the training part and scored once on the test part. Gain: CFA minus the best single model in",
         "the measure's own units (+ = CFA better). Error removed: the share of the best single model's error that CFA took away (for a",
         "measure where 1 is perfect the error is 1 minus the value). A gain counts only where its 95% interval is above zero (\"beat\").", ""]
    L += ["## By design", "", "| Scoring systems | Runs | Beat | No gain shown | Worse | Median gain where beat (error removed) | Median error removed, all runs |",
          "|---|---|---|---|---|---|---|"]
    for dz in ("same inputs", "different information"):
        g = [r for r in rs if r["design"] == dz]
        if not g:
            continue
        beat = [r["cut"] for r in g if r["verdict"] == "beat" and r["cut"] is not None]
        cuts = [r["cut"] for r in g if r["cut"] is not None]
        L.append(f"| {'five or ten models on the same inputs' if dz == 'same inputs' else 'different information (ready-made scores, one model per view)'} | {len(g)} | "
                 f"{sum(r['verdict'] == 'beat' for r in g)} | {sum(r['verdict'] == 'no gain shown' for r in g)} | {sum(r['verdict'] == 'worse' for r in g)} | "
                 f"{pct(float(np.median(beat))) if beat else '-'} | {pct(float(np.median(cuts))) if cuts else '-'} |")
    spl = [r for r in rs if r["splits"] and r["splits"][3] != "-"]
    if spl:
        L += ["", f"Over repeated splits ({len(spl)} runs with eleven or twenty splits, corrected resampled t-test): "
              f"{sum(r['splits'][3] == 'beat' for r in spl)} beat, {sum(r['splits'][3] == 'no gain shown' for r in spl)} no gain shown, "
              f"{sum(r['splits'][3] == 'worse' for r in spl)} worse."]
    L += ["", "## Against the papers' best numbers", "",
          "Only where our numbers come from the paper's own split, test set or set-up. Elsewhere the papers used other set-ups, other",
          "inputs or numbers we could not check (each RESULTS.md lists them beside ours).", "", *papers()]
    win = sorted([r for r in rs if r["verdict"] == "beat"], key=lambda r: -(r["cut"] if r["cut"] is not None else r["gain"]))
    L += ["", f"## Runs where CFA beat the best single model ({len(win)})", "",
          "| Project | Design | Measure | Best single (test) | CFA's choice (test) | Gain (95% CI) | Error removed | Extra splits: CFA ahead |", "|---|---|---|---|---|---|---|---|"]
    L += [f"| {link(r)} {r['title']} | {r['design']} | {NAMES[r['metric']]} | {r['best_name']} {r['best']:.4f} | {r['cfa_name']} {r['cfa']:.4f} | "
          f"{r['gain']:+.4f} [{r['ci'][0]:+.4f}, {r['ci'][1]:+.4f}] | {pct(r['cut'])} | {split_text(r)} |" for r in win]
    L += ["", "## Every run", "", "| Project | Design | Measure | Test items | Best single | CFA | Gain (95% CI) | Error removed | Verdict | Extra splits |",
          "|---|---|---|---|---|---|---|---|---|---|"]
    L += [f"| {link(r)} {r['title']} | {r['design']} | {NAMES[r['metric']]} | {r['n_test']:,} | {r['best']:.4f} | {r['cfa']:.4f} | {r['gain']:+.4f} "
          f"[{r['ci'][0]:+.4f}, {r['ci'][1]:+.4f}] | {pct(r['cut'])} | {r['verdict']} | {split_text(r)} |"
          for r in sorted(rs, key=lambda r: (r["design"], r["id"], r["dir"]))]
    (ROOT / "projects" / "GAINS.md").write_text("\n".join(L) + "\n")
    print(f"projects/GAINS.md: {len(rs)} runs, {len(win)} beat")


if __name__ == "__main__":
    main()

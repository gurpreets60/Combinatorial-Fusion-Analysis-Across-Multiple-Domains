"""Collect every project's results.json into projects/README.md (all results by domain, and the one-split-or-eleven record of
the small data sets), and refresh the results table in README.md.  Run: .venv/bin/python -I -m cfa.summary"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from .metrics import HIGHER, NAMES
from .models import LABEL

ROOT = Path(__file__).resolve().parents[1]
VERDICT_SHORT = {"beat the best single model": "beat", "no gain shown": "no gain shown", "worse than the best single model": "worse"}


def load():
    rows = []
    for f in sorted([*(ROOT / "projects").glob("*/*/results.json"), *(ROOT / "projects").glob("*/*/*/results.json"),
                     *(ROOT / "projects").glob("*/*/*/*/results.json")]):
        R = json.loads(f.read_text())
        R["_dir"] = f.parent.relative_to(ROOT).as_posix()
        R["_domain"] = f.relative_to(ROOT / "projects").parts[0].replace("_and_", " & ").replace("_", " ")   # sub-runs sit one level deeper
        rows.append(R)
    return rows


def name(m):
    return LABEL.get(m, m)


def result_rows(rows, in_projects=False):
    """One line per run. in_projects: links for projects/README.md, which sits inside projects/."""
    link = (lambda R: R["_dir"].removeprefix("projects/")) if in_projects else (lambda R: R["_dir"])
    L = ["| Domain | Project | Rows | Measure | Phase | Best single (test) | CFA's choice (test) | CFA minus best single (95% CI) | Verdict | Extra splits: CFA ahead | Knee at pair |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    for R in rows:
        b, c = R["picks"]["best_single"], R["picks"].get("cfa")
        if not c:                                                   # fewer than two models beat the no-skill level
            L.append(f"| {R['_domain']} | [{R['id']}]({link(R)}/RESULTS.md) {R['title']} | {R['n_rows']:,} | "
                     f"{NAMES[R['metric']]} | {R.get('phase', 1)} | {name(b['group'][0])} {b['test']:.4f} | - | - | CFA not possible | - | - |")
            continue
        d = R["bootstrap"]["cfa"]["diff_vs_best_single"]
        O = R.get("one_vs_many")
        sel = R["selection"]
        L.append(f"| {R['_domain']} | [{R['id']}]({link(R)}/RESULTS.md) {R['title']} | {R['n_rows']:,} | {NAMES[R['metric']]} | "
                 f"{R.get('phase', 1)} | {name(b['group'][0])} {b['test']:.4f} | {c['type']} of {'+'.join(c['group'])} {c['test']:.4f} | "
                 f"{(c['test'] - b['test']) * (1 if HIGHER[R['metric']] else -1):+.4f} [{d[0]:+.4f}, {d[1]:+.4f}] | "
                 f"{VERDICT_SHORT[R['bootstrap']['cfa']['verdict']]} | "
                 + (f"{O['cfa_ahead']} of {O['n']} (mean {O['mean_diff']:+.4f})" if O else "-") + f" | {sel['knee_rank']} of {sel['n_pairs']} |")
    return L


def splits_rows(rows):
    small = [R for R in rows if R.get("one_vs_many")]
    L = ["| Project | Rows | Test items | One split: difference (95% CI) | One split's verdict | All splits: CFA ahead / tied / behind | "
         "Mean difference (sd) | Each split's own verdict: beat / no gain / worse | Across splits (Nadeau & Bengio t-test) | Best single's test range | Best single among the selected |",
         "|---|---|---|---|---|---|---|---|---|---|---|"]
    tot = {"n": 0, "beat": 0, "none": 0, "worse": 0, "flip": 0, "across_beat": 0, "across_worse": 0, "differ": 0, "both": 0,
           "main_beat": 0, "main_worse": 0}
    for R in small:
        O, one = R["one_vs_many"], R["one_vs_many"]["one"]
        v = O["verdicts"]
        L.append(f"| [{R['id']}]({R['_dir'].removeprefix('projects/')}/RESULTS.md) {R['title']} | {R['n_rows']:,} | {R['n_test']:,} | {one['diff']:+.4f} "
                 f"[{one['ci'][0]:+.4f}, {one['ci'][1]:+.4f}] | {VERDICT_SHORT[one['verdict']]} | {O['cfa_ahead']} / {O['ties']} / {O['cfa_behind']} | "
                 f"{O['mean_diff']:+.4f} ({O['sd_diff']:.4f}) | {v['beat the best single model']} / {v['no gain shown']} / "
                 f"{v['worse than the best single model']} | "
                 + (f"p = {O['across']['p']:.3f}, {VERDICT_SHORT[O['across']['verdict']]} | " if "across" in O else "- | ")
                 + f"{O['best_single_range'][0]:.4f} to {O['best_single_range'][1]:.4f} | "
                 + (f"{O['best_in_selection']} of {O['n']} |" if "best_in_selection" in O else "- |"))
        tot["n"] += O["n"]
        tot["beat"] += v["beat the best single model"]
        tot["none"] += v["no gain shown"]
        tot["worse"] += v["worse than the best single model"]
        tot["flip"] += int(O["cfa_ahead"] > 0 and O["cfa_behind"] > 0)
        tot["across_beat"] += int(O.get("across", {}).get("verdict") == "beat the best single model")
        tot["across_worse"] += int(O.get("across", {}).get("verdict") == "worse than the best single model")
        tot["differ"] += int("across" in O and O["across"]["verdict"] != one["verdict"])     # the main split alone would mislead
        tot["both"] += int(v["beat the best single model"] > 0 and v["worse than the best single model"] > 0)
        tot["main_beat"] += int(one["verdict"] == "beat the best single model")
        tot["main_worse"] += int(one["verdict"] == "worse than the best single model")
    return small, tot, L


def main():
    rows = load()
    small, tot, S = splits_rows(rows)
    L = ["# Results of every project run so far", "",
         f"Written by `.venv/bin/python -I -m cfa.summary` on {datetime.now():%Y-%m-%d %H:%M}. One line per project; the details, "
         "figures and the paper's numbers are in each folder's RESULTS.md. Folders are grouped by the domains of `Information`.", "",
         "Verdict: \"beat\" when the 95% bootstrap interval of CFA's choice minus the best single model lies above zero, \"worse\" when "
         "it lies below, \"no gain shown\" when it holds zero. Both are chosen on the training part; the test part is used once.", "",
         "## All projects", ""] + result_rows(rows, in_projects=True) + [
         "", "## One split or eleven: the small data sets", "",
         "Small data sets (at most 5,000 rows, or at most 500 items in the rarest class) are run on the main split (seed 0) and on ten more random splits (seeds 1-10), every step "
         "repeated. Each split gets its own bootstrap verdict, which is what a study with that one split would have reported. "
         "This table keeps both records, to judge whether the extra splits are needed.", ""] + S
    if small:
        L += ["", f"Over the {len(small)} small data sets ({tot['n']:,} splits in all), a single split would have concluded \"beat\" "
              f"{tot['beat']} times, \"no gain shown\" {tot['none']} times and \"worse\" {tot['worse']} times. In {tot['flip']} of "
              f"the {len(small)} data sets, CFA was ahead on some splits and behind on others. Across the splits (corrected "
              f"resampled t-test, Nadeau & Bengio 2003), CFA beat the best single model in {tot['across_beat']} data sets and was "
              f"worse in {tot['across_worse']}. On the main split alone, CFA beat it in {tot['main_beat']} data sets and was worse "
              f"in {tot['main_worse']}: the main split's verdict differs from the verdict across the splits in {tot['differ']} of "
              f"the {len(small)} data sets, and in {tot['both']} of them one split says \"beat\" while another says \"worse\". "
              "This is why small data sets get the extra splits. The corrected t-test allows for the splits sharing most of their "
              "items (Nadeau & Bengio 2003), so it can say \"no gain shown\" even when most splits lean one way."]
    (ROOT / "projects" / "README.md").write_text("\n".join(L) + "\n")
    readme = ROOT / "README.md"
    text = readme.read_text()
    block = "\n".join(["<!-- results:start -->", f"{len(rows)} projects run; all details in [projects/README.md](projects/README.md).", ""]
                      + result_rows(rows) + ["<!-- results:end -->"])
    if "<!-- results:start -->" in text:
        text = re.sub(r"<!-- results:start -->.*<!-- results:end -->", lambda _: block, text, flags=re.S)
    else:
        text = re.sub(r"\| Project \| Measure \| Best single \(test\).*\Z", lambda _: block + "\n", text, flags=re.S)
    readme.write_text(text)
    print(f"{len(rows)} projects summarised ({len(small)} with extra splits) in projects/README.md and README.md")


if __name__ == "__main__":
    main()

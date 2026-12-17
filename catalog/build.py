"""Build DATASETS_AND_PAPERS.md and the domain/project part of Information from the catalog files.

Sources (all in catalog/):
  domains.toml        domain codes, names and subdomains
  projects/*.toml     one [[p]] table per project (see projects/01_finance.toml for the fields)
  order.toml          the first projects to run, with the reason
  papers.json         paper metadata checked against Crossref / DataCite / arXiv (verify.py refreshes it)
  uci.json            UCI Machine Learning Repository metadata (name, page, size)

Checks before writing: unique ids, every paper key known, every project in a known domain, and no two projects that
predict the same thing from the same data set (the user's rule: no repeated experiments on the same data).

    python3 catalog/build.py                 # write both files
    python3 catalog/build.py folder MED-03   # print a project's folder: projects/<domain>/<ID>_<name>
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from collections import Counter
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ACCESS = {"open": "open download", "login": "free account needed", "request": "free, on request", "check": "free; link to confirm"}


def place(name):
    """The user's ten domains in Information: 'Biology: Healthcare' -> ('Biology', 'Healthcare'), 'Finance' -> ('Finance', None)."""
    top, _, part = name.partition(": ")
    return top, part or None


def home(p):
    """The domain code a project belongs to (a multi-step project: the domain of its home subdomain)."""
    return p["home"].split(":")[0] if p["id"].startswith("MS-") else p["id"].split("-")[0]


def folder(p, names):
    """projects/<domain>/<ID>_<short name>, the domain being one of the user's ten (Biology, Others, ...)."""
    top = place(names[home(p)])[0].replace(" & ", "_and_").replace(" ", "_")
    slug = re.sub(r"[^a-z0-9]+", "_", p["name"].lower()).strip("_")[:40].rstrip("_")
    return f"projects/{top}/{p['id']}_{slug}"


def load():
    domains = tomllib.loads((HERE / "domains.toml").read_text())["d"]
    projects = [p for f in sorted((HERE / "projects").glob("*.toml")) for p in tomllib.loads(f.read_text())["p"]]
    order = tomllib.loads((HERE / "order.toml").read_text())["first"]
    papers = json.loads((HERE / "papers.json").read_text())
    uci = json.loads((HERE / "uci.json").read_text())
    return domains, projects, order, papers, uci


def check(domains, projects, papers):
    codes = {d["code"] for d in domains}
    ids = Counter(p["id"] for p in projects)
    problems = [f"duplicate id {i}" for i, n in ids.items() if n > 1]
    for p in projects:
        if p["id"].split("-")[0] not in codes:
            problems.append(f"{p['id']}: unknown domain")
        for k in p.get("paper", []) + p.get("prior", []):
            if k not in papers:
                problems.append(f"{p['id']}: unknown paper key {k}")
        if not p.get("paper") and not p.get("ref"):
            problems.append(f"{p['id']}: no paper and no reference")
    # the same target on the same data twice is a repeated experiment, unless one of them is a multi-step project
    seen = {}
    for p in projects:
        key = (p["data"], p["y"].lower())
        if key in seen:
            problems.append(f"{p['id']} repeats {seen[key]} (same data, same target)")
        seen[key] = p["id"]
    if problems:
        raise SystemExit("catalog problems:\n  " + "\n  ".join(problems))


# ------------------------------------------------------------------------------------------------ text helpers
def authors(m):
    names = [a.split("|")[0] for a in m.get("authors", []) if a]
    if not names:
        return m.get("publisher") or "Anon."
    return names[0] + " et al." if len(names) > 2 else " and ".join(names)


def cite(m):
    """One-line reference: Authors (year). Title. Venue vol(issue), pages. link."""
    venue = m.get("venue") or ""
    if m.get("volume"):
        venue += f" {m['volume']}" + (f"({m['issue']})" if m.get("issue") else "")
    if m.get("pages"):
        venue += f", {m['pages']}"
    link = f"[arXiv:{m['arxiv']}](https://arxiv.org/abs/{m['arxiv']})" if m.get("arxiv") else f"[doi:{m['doi']}](https://doi.org/{m['doi']})"
    return f"{authors(m)} ({m.get('year')}). {m['title']}. *{venue.strip()}*. {link}"


def dataset(p, uci):
    """(text with link, size) of a project's data set."""
    d = p["data"]
    if d.startswith("uci:"):
        u = uci[d[4:]]
        size = f"{u['n']:,} rows" + (f" x {u['p']} features" if u.get("p") else "")
        return f"[UCI {d[4:]}: {u['name']}]({u['url']})", p.get("size", size)
    if d.startswith("openml:"):
        return f"[OpenML {d[7:]}](https://www.openml.org/d/{d[7:]})", p.get("size", "")
    return (f"[{d}]({p['url']})" if p.get("url") else d), p.get("size", "")


def card(p, papers, uci, names):
    """The markdown block of one project."""
    data, size = dataset(p, uci)
    f = folder(p, names)
    done = (ROOT / f / "RESULTS.md").exists()
    access = ACCESS[p.get("access", "open")]
    out = [f"#### {p['id']} · {p['name']}", ""]
    if p.get("stages"):
        out += [f"- **Also belongs to:** {p['home']}", "- **Steps:**"] + [f"  {i}. {s}" for i, s in enumerate(p["stages"], 1)]
    out += [f"- **Predict:** {p['y']} ({p['task']})",
            *([f"- **Scoring systems:** {p['systems']}"] if p.get("systems") else []),
            f"- **Data:** {data}" + (f" · {size}" if size else "") + f" · {access}",
            *[f"- **Paper:** {cite(papers[k])}" for k in p.get("paper", [])],
            *([f"- **Reference:** {p['ref']}"] if p.get("ref") else []),
            f"- **Measure:** {p['metric']}",
            f"- **Paper reports:** {p['reported']}" if p.get("reported") else "- **Paper reports:** to be read from the paper's tables when the project starts (reproduce first)",
            *([f"- **CFA already published:** " + "; ".join(cite(papers[k]) for k in p["prior"])] if p.get("prior") else []),
            f"- **About:** {p['about']}",
            f"- **Tier:** {p['tier']}",
            f"- **Folder:** [`{f}`]({f}/RESULTS.md) (results written)" if done else f"- **Folder:** `{f}` (not run yet)", ""]
    return out


# ------------------------------------------------------------------------------------------------ the two outputs
def markdown(domains, projects, order, papers, uci):
    by = {d["code"]: [p for p in projects if p["id"].startswith(d["code"] + "-")] for d in domains}
    single = [p for p in projects if not p["id"].startswith("MS-")]
    multi = by["MS"]
    n_open = sum(p.get("access", "open") == "open" for p in projects)
    lab = sorted({k for p in projects for k in p.get("prior", [])})
    L = ["# Datasets and papers for Combinatorial Fusion Analysis projects", "",
         f"Built by `catalog/build.py` on {date.today().isoformat()} from `catalog/projects/*.toml`. "
         f"{len(single)} single-step projects in {len(domains) - 1} domains and {len(multi)} multi-step projects; "
         f"{n_open} of {len(projects)} data sets download without an account. Every DOI and arXiv id was checked against "
         "Crossref, DataCite or arXiv (`catalog/verify.py`); a reference without a DOI is written out in full.", "",
         "**How to read an entry.** *Predict* is the question. *Data* links the free data set. *Paper* is the study we compare "
         "with: a paper that publishes results on that data for that question; the same experiment on the same data appears once. "
         "*Paper reports* quotes the paper's abstract when it states a result; otherwise the number is read from the paper "
         "when the project starts and reproduced before CFA is tried. *CFA already published* lists the lab's own CFA papers "
         "on the same problem. *Tier*: 1 = small or medium table, minutes on this machine; 2 = larger data or feature "
         "building first (GPU helps); 3 = deep learning on images, signals or text at scale, or data access to arrange.", "",
         "**Rules used.** Free data only (open, or a free account or request, marked). One experiment per data set and question. "
         "Multi-step projects (more than one prediction, more than one data set, or one model's output fed into another) are "
         "listed separately at the end.", "",
         "## Order of work", "",
         "The first ten projects (about ten models each, Xu et al.'s selection keeps six, all 342 combinations):", ""]
    ids = {p["id"]: p for p in projects}
    for i, o in enumerate(order, 1):
        L.append(f"{i}. **{o['id']}** {ids[o['id']]['name']}: {o['why']}")
    L += ["", "After these, projects use four or five very different models and run only the cognitive-diversity step of the "
          "selection, to see whether the knee comes early (which would mean the models are too alike).", "",
          "## Summary", "", "| ID | Project | Task | Measure | Tier | Access |", "|---|---|---|---|---|---|"]
    for p in projects:
        L.append(f"| {p['id']} | {p['name']} | {p['task']} | {p['metric'].split(';')[0]} | {p['tier']} | {p.get('access', 'open')} |")
    L.append("")
    for d in domains:
        L += [f"## {d['name']}", "", "Subdomains: " + "; ".join(d["subs"]) + ".", ""]
        also = [p for p in multi if p["home"].startswith(d["code"] + ":")] if d["code"] != "MS" else []
        if also:
            L += ["Multi-step projects that belong here too: " + ", ".join(f"{p['id']} ({p['name']})" for p in also) + ".", ""]
        if d["code"] == "MS":
            L += ["Each project runs in steps; the steps are listed in the order they run, with the data each uses.", ""]
        for p in by[d["code"]]:
            L += card(p, papers, uci, {x["code"]: x["name"] for x in domains})
    L += ["## Published CFA work on these problems", "",
          "The lab's CFA papers whose problems appear above; their numbers are the first thing to compare with.", "",
          "| Paper | Used in |", "|---|---|"]
    for k in lab:
        used = ", ".join(p["id"] for p in projects if k in p.get("prior", []))
        L.append(f"| {cite(papers[k])} | {used} |")
    L += ["", "The diversity-aware selection used throughout (drop models no better than chance; sort the cognitive diversity "
          "of every pair; keep the models in pairs at or above the knee; then the best performers) is from "
          f"{cite(papers['lab_xu26'])}", ""]
    return "\n".join(L)


def information(domains, projects):
    """Keep the user's opening paragraph word for word; regenerate the domains and the project list in the user's format:
    the ten domains of the template, each with its subdomains (Biology and Others with their parts, finer topics as "--")."""
    path = ROOT / "Information"
    head = path.read_text().split("We have several key domains, with their subdomains:")[0]
    L = [head.rstrip("\n"), "", "We have several key domains, with their subdomains:", ""]
    names = {d["code"]: d["name"] for d in domains}
    tops = list(dict.fromkeys(place(d["name"])[0] for d in domains if d["code"] != "MS"))
    for top in tops:
        L.append(f"{top}:")
        for d in domains:
            t, part = place(d["name"])
            if t == top and d["code"] != "MS":
                L += ([f"-{part}"] + [f"--{s}" for s in d["subs"]]) if part else [f"-{s}" for s in d["subs"]]
        L.append("")
    L += ["", "Project List:", "[Project Name]-[Domain][Subdomain]-[Brief Project Description]"]
    for p in projects:
        top, part = place(names[home(p)])
        multi = p["id"].startswith("MS-")
        sub = p["home"].split(": ", 1)[1] if multi else p["sub"]
        sub = (f"{part}: {sub}" if part else sub) + ("; multi-step" if multi else "")
        L.append(f"[{p['id']} {p['name']}]-[{top}][{sub}]-[{p['y']}; {p['metric'].split(';')[0]}]")
    path.write_text("\n".join(L) + "\n")


if __name__ == "__main__":
    domains, projects, order, papers, uci = load()
    if sys.argv[1:2] == ["folder"]:
        names = {d["code"]: d["name"] for d in domains}
        print("\n".join(folder(p, names) for p in projects if p["id"] in sys.argv[2:]))
        sys.exit()
    check(domains, projects, papers)
    (ROOT / "DATASETS_AND_PAPERS.md").write_text(markdown(domains, projects, order, papers, uci))
    information(domains, projects)
    print(f"{len(projects)} projects written to DATASETS_AND_PAPERS.md and Information")

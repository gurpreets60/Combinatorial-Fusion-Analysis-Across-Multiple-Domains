"""Check the catalog against the outside world and refresh catalog/papers.json.

  papers   every DOI is looked up on Crossref (then doi.org for DataCite DOIs such as Zenodo, Mendeley, Dataverse);
           every arXiv id on the arXiv API; title, authors, venue and year are stored in papers.json
  links    every data-set URL is requested once; the HTTP status is printed (403/429 often means "browser only")

Only a generic User-Agent is sent. Nothing about the user goes out.

    python3 catalog/verify.py            # links only (papers.json is already checked)
    python3 catalog/verify.py papers     # look every paper up again
"""
from __future__ import annotations

import concurrent.futures as cf
import json
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "cfa-catalog-check/0.1"}


def get(url, accept=None, timeout=40):
    """(status, body) of a GET; three tries with a pause."""
    headers = dict(UA, **({"Accept": accept} if accept else {}))
    for i in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            if e.code in (400, 401, 403, 404, 405, 410):
                return e.code, b""
            time.sleep(2 + 3 * i)
        except Exception:
            time.sleep(2 + 3 * i)
    return 0, b""


def paper(meta):
    """Fresh metadata for one stored paper (same fields as papers.json)."""
    if meta.get("arxiv"):
        _, b = get("https://export.arxiv.org/api/query?id_list=" + meta["arxiv"])
        ok = b"<entry>" in b
        return dict(meta, checked=ok)
    st, b = get("https://api.crossref.org/works/" + urllib.parse.quote(meta["doi"]))
    if st == 200:
        m = json.loads(b)["message"]
        return dict(meta, title=(m.get("title") or [meta["title"]])[0], year=(m.get("issued", {}).get("date-parts") or [[meta["year"]]])[0][0], checked=True)
    st, b = get("https://doi.org/" + meta["doi"], accept="application/vnd.citationstyles.csl+json")
    return dict(meta, checked=st == 200)


def links():
    projects = [p for f in sorted((HERE / "projects").glob("*.toml")) for p in tomllib.loads(f.read_text())["p"]]
    uci = json.loads((HERE / "uci.json").read_text())
    urls = {}
    for p in projects:
        d = p["data"]
        if d.startswith("uci:"):
            urls.setdefault(f"https://archive.ics.uci.edu/api/dataset?id={d[4:]}", []).append(p["id"])
        elif d.startswith("openml:"):
            urls.setdefault(f"https://www.openml.org/api/v1/json/data/{d[7:]}", []).append(p["id"])
        if p.get("url"):
            urls.setdefault(p["url"], []).append(p["id"])
    with cf.ThreadPoolExecutor(8) as ex:
        res = dict(zip(urls, ex.map(lambda u: get(u, timeout=30)[0], urls)))
    bad = {u: s for u, s in res.items() if s != 200}
    for u, s in sorted(bad.items(), key=lambda x: x[1]):
        print(f"{s:>3}  {', '.join(urls[u])}  {u}")
    print(f"{len(res) - len(bad)} of {len(res)} links answered 200")


if __name__ == "__main__":
    if "papers" in sys.argv[1:]:
        store = json.loads((HERE / "papers.json").read_text())
        with cf.ThreadPoolExecutor(6) as ex:
            fresh = dict(zip(store, ex.map(paper, store.values())))
        (HERE / "papers.json").write_text(json.dumps(fresh, indent=1, ensure_ascii=False))
        print(f"{sum(m.get('checked', False) for m in fresh.values())} of {len(fresh)} papers found")
    links()

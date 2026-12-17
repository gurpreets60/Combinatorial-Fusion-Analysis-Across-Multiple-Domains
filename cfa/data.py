"""Downloads. Every data set goes into its own folder data/<project id>/ (kept out of git); nothing downloaded is run.
Only a generic User-Agent is sent."""
from __future__ import annotations

import shutil
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "cfa-catalog-check/0.1"}


def fetch(url: str, pid: str, name: str | None = None) -> Path:
    """Download url once into data/<pid>/<name> and return the path."""
    d = ROOT / "data" / pid
    d.mkdir(parents=True, exist_ok=True)
    f = d / (name or url.rstrip("/").split("/")[-1].split("?")[0])
    f.parent.mkdir(parents=True, exist_ok=True)                 # name may hold a sub-folder
    if not f.exists():
        tmp = f.with_suffix(f.suffix + ".part")
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r, open(tmp, "wb") as out:
            shutil.copyfileobj(r, out)
        tmp.rename(f)
    return f


def unzip(path: Path) -> Path:
    """Extract a zip next to itself (once) and return the folder. Member paths are checked to stay inside it."""
    d = path.with_suffix("")
    if not d.exists():
        with zipfile.ZipFile(path) as z:
            for m in z.namelist():
                if not (d / m).resolve().is_relative_to(d.resolve()):
                    raise ValueError(f"unsafe path in zip: {m}")
            z.extractall(d)
    return d


def untar(path: Path) -> Path:
    """Extract a tar (or tar.gz) next to itself (once) and return the folder. Member paths are checked to stay inside it,
    and only plain files and folders are taken (no links, no devices)."""
    import tarfile

    d = path.with_suffix("").with_suffix("")                    # drop .tar.gz
    if not d.exists():
        with tarfile.open(path) as t:
            for m in t.getmembers():
                if not (d / m.name).resolve().is_relative_to(d.resolve()):
                    raise ValueError(f"unsafe path in tar: {m.name}")
                if not (m.isfile() or m.isdir()):
                    raise ValueError(f"not a plain file in tar: {m.name}")
            t.extractall(d, filter="data")
    return d


def openml(did: int, pid: str):
    """An OpenML data set as (DataFrame, name of the default target column). The parquet file is downloaded once into
    data/<pid>/; the description is kept next to it."""
    import json

    import pandas as pd
    desc = fetch(f"https://www.openml.org/api/v1/json/data/{did}", pid, f"openml_{did}.json")
    d = json.loads(desc.read_text())["data_set_description"]
    pq = fetch(d["parquet_url"], pid, f"openml_{did}.pq")
    return pd.read_parquet(pq), d.get("default_target_attribute")

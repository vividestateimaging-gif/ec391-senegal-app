"""Check every named financial centre in analysis/s6/exclusions.py against its cited source page.

For each entry: (1) the name appears on the cited PDF page of the approved WIR file, (2) the file has a row
in data/MANIFEST.csv, and (3) the ISO3 code belongs to an economy whose name in data/clean/regions.csv or
in UNCTAD's clean FDI file contains the same name. Prints PASS/FAIL. Exit code 1 on any failure.
Not part of the build (it reads raw PDFs). Reads untrusted downloaded PDFs, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/verify_exclusions.py
"""
from __future__ import annotations

import logging
import pathlib
import re
import sys
import unicodedata

import pandas as pd
from pypdf import PdfReader

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import exclusions as ex  # noqa: E402

logging.disable(logging.WARNING)
ROOT = HERE.parents[1]


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s)
    s = "".join(ch for ch in s if not unicodedata.combining(ch))
    return re.sub(r"\s+", " ", s).lower()


fails = 0
pages: dict[tuple[str, int], str] = {}
man = pd.read_csv(ROOT / "data" / "MANIFEST.csv", dtype=str, keep_default_na=False)
reg = pd.read_csv(ROOT / "data" / "clean" / "regions.csv", keep_default_na=False)
names = dict(zip(reg["iso3"], reg["country"]))
fs = pd.read_csv(ROOT / "data" / "clean" / "fdi_flows_stocks.csv", keep_default_na=False, na_values=[""],
                 usecols=["iso3", "economy"]).dropna().drop_duplicates()
unctad_names = dict(zip(fs["iso3"], fs["economy"]))

for e in ex.entries():
    key = (e["file"], e["pdf_page"])
    if key not in pages:
        reader = PdfReader(str(ROOT / e["file"]))
        pages[key] = norm(reader.pages[e["pdf_page"] - 1].extract_text() or "")
    on_page = norm(e["name_in_source"]) in pages[key]
    in_manifest = bool((man["file"] == e["file"]).any())
    wb = norm(names.get(e["iso3"], ""))
    un = norm(unctad_names.get(e["iso3"], ""))
    word = norm(e["name_in_source"]).replace("the ", "")
    first = word.split(" ")[0]
    code_ok = first in wb or first in un
    ok = on_page and in_manifest and code_ok
    fails += 0 if ok else 1
    print(("PASS " if ok else "FAIL ") + f"{e['iso3']} {e['name_in_source']!r} on {e['file']} PDF p.{e['pdf_page']}: "
          f"on page={on_page}, manifest={in_manifest}, code matches WB {names.get(e['iso3'])!r} / UNCTAD {unctad_names.get(e['iso3'])!r}")

print(f"\n{fails} check(s) failed")
sys.exit(1 if fails else 0)

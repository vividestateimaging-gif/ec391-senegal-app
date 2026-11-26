"""F-20261125-12: pypdf with the two fixes (U+202F and U+00A0 read as spaces, page test on whitespace-collapsed
text) against the current clean files. Nothing in data/ is written.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_pdftest2.py
"""
import os
import re
import sys

import pandas as pd
import pypdf

ROOT = os.getcwd()
sys.path.insert(0, os.path.join(ROOT, "scripts", "t14_fdi"))
import clean_fdi as cf  # noqa: E402


def via_pypdf(path, layout):
    rd = pypdf.PdfReader(path)
    mode = "layout" if layout else "plain"
    pages = [p.extract_text(extraction_mode=mode).replace(" ", " ").replace("\xa0", " ") for p in rd.pages]
    return "\f".join(pages) + "\f"


cf.pdf_text = via_pypdf
PDF = os.path.join(ROOT, "data", "raw", "bceao", "bceao_bdp_peg_senegal_2024.pdf")

# 1. annex rows, compared with fdi_components.csv as written by Wave 1 (pdftotext)
comp = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_components.csv"), keep_default_na=False, na_values=[""])
bce = comp[comp["source"].str.startswith("BCEAO")].reset_index(drop=True)
rows = cf.bceao_annex_2024()
got = pd.DataFrame(rows, columns=["iso3", "year", "measure", "instrument", "value", "unit", "source", "flag"])
m = got.merge(bce, on=["iso3", "year", "measure", "instrument", "unit"], how="outer", suffixes=("_new", "_now"),
              indicator=True)
print(f"annex: {len(got)} rows parsed, {len(bce)} BCEAO rows in fdi_components.csv, merge "
      f"{m['_merge'].value_counts().to_dict()}, same value {(m['value_new'] == m['value_now']).sum()}, "
      f"same source text {(m['source_new'] == m['source_now']).sum()}")
print("pages used:", sorted(set(got["source"])))
print("CHECKS:", cf.CHECKS)

# 2. by-sector parse, same regexes as build_by_sector, page test on collapsed text
pages = via_pypdf(PDF, layout=False).split("\f")
hits_raw = [i for i, p in enumerate(pages) if "flux nets d" in p and "hydrocarbures (" in " ".join(p.split())]
hits_flat = [i for i, p in enumerate(pages) if "flux nets d" in " ".join(p.split())
             and "hydrocarbures (" in " ".join(p.split())]
print(f"\nby-sector page test: raw text {hits_raw}, collapsed text {hits_flat}")
page = " ".join(pages[hits_flat[0]].split())
N = r"(\d{1,3}(?:[.\s]\d{3})*,\d)"
pats = {"Hydrocarbons": r"des hydrocarbures \(" + N + r" milliards\)",
        "Telecommunications services": r"services de t.l.communications \(" + N,
        "Mining": r"des mines \(" + N + r" milliards\)",
        "Industry": r"de l.industrie \(" + N + r" milliards\)",
        "Construction": r"de la construction \(" + N + r" milliards\)",
        "Energy": r"de l.(?:é|e)nergie \(" + N + r" milliards\)"}
sec = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_by_sector.csv"))
now = dict(zip(sec["sector"] + "|" + sec["measure"] + "|" + sec["year"].astype(str), sec["value"]))
for s, pat in pats.items():
    f = re.findall(pat, page)
    print(f"  {s}: {f} -> {[cf.num_fr(x) for x in f]}, clean file {now[s + '|net_fdi_inflow_by_sector|2024']}")
f = re.findall(r"IDE, " + N + r" milliards contre " + N, page)
print(f"  totals: {f}, clean file 2024 {now['All sectors|net_fdi_inflow_total_all_sectors|2024']}, "
      f"2023 {now['All sectors|net_fdi_inflow_total_all_sectors|2023']}")
f = re.findall(r"pour s.(?:é|e)tablir (?:à|a) " + N + r" milliards en 2024", page)
print(f"  debt: {f}, clean file {now['All sectors|fdi_inflow_debt_instruments|2024']}")
print(f"  PDF p.{hits_flat[0] + 1}")

# 3. page counts pypdf would give the manifest part (pdfinfo is missing)
import json  # noqa: E402
log = json.load(open(os.path.join(ROOT, "scripts", "t14_fdi", "download_log.json"), encoding="utf-8"))
part = pd.read_csv(os.path.join(ROOT, "data", "manifest", "T1.4.csv"), dtype=str, keep_default_na=False)
for rel in sorted(k for k in log if k.endswith(".pdf")):
    n = len(pypdf.PdfReader(os.path.join(ROOT, rel)).pages)
    print(f"{rel}: pypdf {n} pages, T1.4.csv rows {part.loc[part['file'] == rel, 'rows'].tolist()}")

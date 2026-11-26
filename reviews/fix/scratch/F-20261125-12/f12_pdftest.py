"""F-20261125-12: can pypdf or pdfplumber stand in for pdftotext (poppler is not installed on the Mac)?
Runs clean_fdi.py's own BCEAO parsers with each extractor and compares with the current clean files.
Nothing in data/ is written: CLEAN is pointed at this scratch folder.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_pdftest.py
"""
import os
import sys
import time

import pandas as pd

ROOT = os.getcwd()
SCR = os.path.join(ROOT, "reviews", "fix", "scratch", "F-20261125-12")
sys.path.insert(0, os.path.join(ROOT, "scripts", "t14_fdi"))
import clean_fdi as cf  # noqa: E402

src_lines = open(os.path.join(ROOT, "scripts", "t14_fdi", "clean_fdi.py"), encoding="utf-8").read().split("\n")
for n in (92, 174, 337):
    print(f"clean_fdi.py line {n}: {src_lines[n - 1]!r}")

PDF = os.path.join(ROOT, "data", "raw", "bceao", "bceao_bdp_peg_senegal_2024.pdf")


def via_pypdf(path, layout):
    import pypdf
    rd = pypdf.PdfReader(path)
    mode = "layout" if layout else "plain"
    return "\f".join(p.extract_text(extraction_mode=mode) for p in rd.pages) + "\f"


def via_plumber(path, layout):
    import pdfplumber
    with pdfplumber.open(path) as pdf:
        return "\f".join((p.extract_text(layout=layout) or "") for p in pdf.pages) + "\f"


comp = pd.read_csv(os.path.join(ROOT, "data", "clean", "fdi_components.csv"), keep_default_na=False, na_values=[""])
bce = comp[comp["source"].str.startswith("BCEAO")].reset_index(drop=True)
sec_now = open(os.path.join(ROOT, "data", "clean", "fdi_by_sector.csv"), "rb").read()
cf.CLEAN = SCR  # build_by_sector writes here, not to data/clean

for name, fn in (("pypdf", via_pypdf), ("pdfplumber", via_plumber)):
    cf.pdf_text = fn
    cf.CHECKS.clear()
    t0 = time.time()
    print(f"\n=== {name}")
    try:
        rows = cf.bceao_annex_2024()
        got = pd.DataFrame(rows, columns=["iso3", "year", "measure", "instrument", "value", "unit", "source", "flag"])
        m = got.merge(bce, on=["iso3", "year", "measure", "instrument", "unit"], how="outer", suffixes=("_new", "_now"),
                      indicator=True)
        same_v = (m["value_new"] == m["value_now"]).sum()
        same_s = (m["source_new"] == m["source_now"]).sum()
        print(f"annex: {len(got)} rows parsed vs {len(bce)} in fdi_components.csv, merge {m['_merge'].value_counts().to_dict()}, "
              f"same value {same_v}, same source text {same_s}")
        if same_v != len(bce) or same_s != len(bce):
            print(m[(m["value_new"] != m["value_now"]) | (m["source_new"] != m["source_now"])].head(10).to_string())
        print("annex CHECKS:", cf.CHECKS)
    except (AssertionError, Exception) as e:  # report and go on to the next extractor
        print(f"annex parse FAILED: {type(e).__name__}: {e}")
    try:
        p, out = cf.build_by_sector()
        new = open(p, "rb").read()
        print(f"by_sector: {len(out)} rows, byte-identical to data/clean/fdi_by_sector.csv: {new == sec_now}")
        if new != sec_now:
            print(out.to_string())
        os.remove(p)
    except (AssertionError, Exception) as e:
        print(f"by_sector parse FAILED: {type(e).__name__}: {e}")
    print(f"{name} took {time.time() - t0:.1f} s")

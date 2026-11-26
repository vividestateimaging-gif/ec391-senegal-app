"""F-20261125-12: show the text each extractor gives where clean_fdi.py's BCEAO parsers look.
Run from the repo root: .venv/bin/python -I reviews/fix/scratch/F-20261125-12/f12_pdfdebug.py
"""
import os
import re

import pdfplumber
import pypdf

ROOT = os.getcwd()
PDF = os.path.join(ROOT, "data", "raw", "bceao", "bceao_bdp_peg_senegal_2024.pdf")
rd = pypdf.PdfReader(PDF)
pl = pdfplumber.open(PDF)
print("pages:", len(rd.pages), len(pl.pages))

# 1. by-sector paragraph (layout=False text, whitespace collapsed by the cleaner)
for name, get in (("pypdf plain", lambda i: rd.pages[i].extract_text(extraction_mode="plain")),
                  ("plumber plain", lambda i: pl.pages[i].extract_text(layout=False) or "")):
    for i in range(len(rd.pages)):
        t = get(i)
        if "hydrocarbures" in t and ("flux nets" in t or "ﬂux nets" in t or "IDE" in t):
            j = " ".join(t.split())
            k = j.find("hydrocarbures (")
            if k >= 0:
                print(f"\n[{name}] PDF p.{i + 1} 'flux nets d' in page: {'flux nets d' in t}, ligature fl in page: {'ﬂ' in t}")
                a = j.find("flux nets") if "flux nets" in j else j.find("ﬂux nets")
                print(repr(j[max(0, a - 60):a + 700]))
                m = re.search(r"IDE, .{0,40}milliards contre .{0,20}", j)
                print("IDE sentence:", repr(m.group(0)) if m else None)
                m = re.search(r"pour s.{0,3}tablir .{0,30}milliards en 2024", j)
                print("debt sentence:", repr(m.group(0)) if m else None)

# 2. annex financial account lines (layout=True)
codes = ["310000_4_N_AL_AL", "311000_4_N_AL_AL", "312000_4_N_AL_AL", "310000_4_N_A", "312000_4_N_A"]
for name, get in (("pypdf layout", lambda i: rd.pages[i].extract_text(extraction_mode="layout")),
                  ("plumber layout", lambda i: pl.pages[i].extract_text(layout=True) or "")):
    shown = 0
    for i in range(len(rd.pages)):
        t = get(i)
        if "Position ext" in t and "2024" in t and shown < 1 and "310000_4_N_A" in t:
            k = t.find("Position ext")
            print(f"\n[{name}] PDF p.{i + 1} title: {t[k:k + 90]!r}")
        lines = t.split("\n")
        for n, line in enumerate(lines):
            for c in codes:
                if c in line and shown < 8:
                    shown += 1
                    print(f"[{name}] p.{i + 1} {c}:")
                    for l2 in lines[max(0, n - 1):n + 3]:
                        print("   ", repr(l2[:230]))

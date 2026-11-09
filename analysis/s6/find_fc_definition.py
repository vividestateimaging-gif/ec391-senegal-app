"""Search the UNCTAD WIR files on disk for a published list or definition of financial centres.

Exploration only, writes nothing. The ranks in section 6 need a rule for "known financial centres".
Before typing any list, check whether an approved file on disk defines one.
Reads untrusted downloaded PDFs, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/find_fc_definition.py
"""
import pathlib
import re

from pypdf import PdfReader
import openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[2]
WIR = ROOT / "data" / "raw" / "unctad_wir"
PATTERN = re.compile(r"(financial cent|offshore|conduit|special purpose entit|SPE|pass-through|tax haven|Caribbean financial)", re.I)

for pdf in ["wir2026_ch01_en.pdf", "t17_unctad_wir2026_en.pdf"]:
    path = WIR / pdf
    reader = PdfReader(str(path))
    print(f"=== {pdf}: {len(reader.pages)} pages")
    for i, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as exc:  # noqa: BLE001
            print(f"page {i}: extract failed {exc}")
            continue
        for line in text.splitlines():
            if PATTERN.search(line):
                print(f"p.{i}: {line.strip()[:220]}")

for n in ["01", "02", "03", "04"]:
    path = WIR / f"wir26_tab{n}.xlsx"
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    for ws in wb.worksheets:
        for row in ws.iter_rows(values_only=True):
            for cell in row:
                if isinstance(cell, str) and (PATTERN.search(cell) or cell.strip().lower().startswith(("note", "source", "a ", "b ", "c "))):
                    print(f"tab{n} {ws.title}: {cell.strip()[:300]}")

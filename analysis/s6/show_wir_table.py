"""Print rows of a WIR 2026 annex table with each cell's indent level (exploration only, writes nothing).

Used to see how UNCTAD groups the Caribbean financial centres and other economies in its own tables.
Reads untrusted downloaded files, so run in isolated mode:
Run: .venv/bin/python -I analysis/s6/show_wir_table.py 01 Caribbean Oceania
(prints the rows from the first label match to the second)
"""
import pathlib
import sys

import openpyxl

ROOT = pathlib.Path(__file__).resolve().parents[2]
n, start, stop = sys.argv[1], sys.argv[2], sys.argv[3]
wb = openpyxl.load_workbook(ROOT / "data" / "raw" / "unctad_wir" / f"wir26_tab{n}.xlsx", data_only=True)
ws = wb.worksheets[0]
on = False
for row in ws.iter_rows():
    first = row[0]
    label = first.value if isinstance(first.value, str) else None
    if label and label.strip().startswith(start):
        on = True
    if on:
        indent = first.alignment.indent if first.alignment is not None else None
        bold = first.font.bold if first.font is not None else None
        vals = [c.value for c in row[1:]]
        print(f"r{first.row} indent={indent} bold={bold} | {label!r} | {vals}")
    if on and label and label.strip().startswith(stop):
        break

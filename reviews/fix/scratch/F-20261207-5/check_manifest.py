"""Read-only: data/MANIFEST.csv still ends every line with CRLF, parses as CSV with 7 fields per row, and the
t16_timeline_events.csv row carries the file's current sha256 and row count (F-20261207-5).

Usage (from the repo root): .venv/bin/python reviews/fix/scratch/F-20261207-5/check_manifest.py
"""

import csv
import hashlib
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
raw = (ROOT / "data" / "MANIFEST.csv").read_bytes()
text = raw.decode("utf-8")
body = text[:-2] if text.endswith("\r\n") else text
bare_lf = body.replace("\r\n", "").count("\n")
rows = list(csv.reader(io.StringIO(text, newline="")))
bad_width = [i + 1 for i, r in enumerate(rows) if r and len(r) != 7]
target = [r for r in rows if r and r[0] == "data/clean/t16_timeline_events.csv"]
sha = hashlib.sha256((ROOT / "data/clean/t16_timeline_events.csv").read_bytes()).hexdigest()
n = sum(1 for _ in csv.reader(io.StringIO((ROOT / "data/clean/t16_timeline_events.csv").read_text(encoding="utf-8")))) - 1
ok = [
    ("file ends with CRLF", text.endswith("\r\n")),
    (f"no bare LF line ends (found {bare_lf})", bare_lf == 0),
    (f"every row has 7 fields (bad rows {bad_width[:5]})", not bad_width),
    (f"one row for the timeline file (found {len(target)})", len(target) == 1),
    ("its notes carry the file's current sha256", bool(target) and f"sha256 {sha}" in target[0][5]),
    (f"its rows column is the file's row count ({n})", bool(target) and target[0][4] == str(n)),
]
for label, good in ok:
    print(("PASS " if good else "FAIL ") + label)
sys.exit(0 if all(g for _, g in ok) else 1)

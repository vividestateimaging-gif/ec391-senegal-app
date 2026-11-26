"""F-20261125-9 scratch: back up data/MANIFEST.csv and list every semicolon and em dash.

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-9/inspect_manifest.py [path]

- Copies data/MANIFEST.csv byte for byte to MANIFEST.before.csv in this folder, once
  (never overwrites an existing backup).
- Reports line endings (CRLF, bare LF, bare CR), BOM, final newline, record count.
- Lists every ';' and em dash (U+2014) per column with the physical line where the
  record starts, and says whether the Methods data dictionary shows that column for
  that row (logic copied from app/src/pages/methods/DataDictionary.tsx and manifest.ts).
- Also lists en dashes (U+2013) and horizontal bars (U+2015) for information.
"""
import csv
import io
import re
import shutil
import sys
from pathlib import Path

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
HERE = ROOT / "reviews/fix/scratch/F-20261125-9"
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data/MANIFEST.csv"
BACKUP = HERE / "MANIFEST.before.csv"

if SRC == ROOT / "data/MANIFEST.csv" and not BACKUP.exists():
    shutil.copyfile(SRC, BACKUP)
    print(f"backup written: {BACKUP}")

raw = SRC.read_bytes()
print(f"file: {SRC}  bytes: {len(raw)}")
BOM_BYTES = b"\xef\xbb\xbf"
CRLF_BYTES = b"\r\n"
has_bom = raw.startswith(BOM_BYTES)
print(f"BOM: {has_bom}")
crlf = raw.count(CRLF_BYTES)
lf_bare = raw.count(b"\n") - crlf
cr_bare = raw.count(b"\r") - crlf
ends_crlf = raw.endswith(CRLF_BYTES)
print(f"CRLF: {crlf}  bare LF: {lf_bare}  bare CR: {cr_bare}  ends with CRLF: {ends_crlf}")

text = raw.decode("utf-8")
reader = csv.reader(io.StringIO(text, newline=""))
records = []
prev_end = 0
for rec in reader:
    start = prev_end + 1
    records.append((start, rec))
    prev_end = reader.line_num
header = records[0][1]
print(f"header: {header}")
print(f"records (incl. header): {len(records)}  data rows: {len(records) - 1}")
widths = {}
for _, r in records:
    widths[len(r)] = widths.get(len(r), 0) + 1
print(f"field counts: {widths}")

col = {name: i for i, name in enumerate(header)}
WEB = re.compile(r"^https?://", re.I)
SCRIPT_PATH = re.compile(r"\b(?:scripts|analysis)/[\w./-]+\.py\b")
TARGETS = {";": "semicolon", "—": "em dash", "–": "en dash (info)", "―": "horizontal bar (info)"}


def shown(rec):
    """Which columns the dictionary shows for this row, and how (text or code)."""
    get = lambda n: (rec[col[n]] if col[n] < len(rec) else "").strip()
    url, source, notes = get("url"), get("source"), get("notes")
    if WEB.match(url):
        return {"file": "code", "source": "text (Source column + group summary)", "url": "link text (host/.../last path part)",
                "retrieved": "date", "rows": "text", "notes": "text (Notes column)", "task": "hidden"}
    out = {"file": "code", "retrieved": "date", "rows": "text", "task": "hidden"}
    out["notes" if notes else "source"] = "text (What it holds column)"
    if notes:
        out.setdefault("source", "hidden unless Made by falls back to it")
    if url and url != "(local)":
        out["url"] = "code (Made by column)"
    else:
        m = SCRIPT_PATH.search(source) or SCRIPT_PATH.search(notes)
        if not m:
            out["source"] = (out.get("source", "") + " + code (Made by column)").strip(" +")
    return out


counts = {}
for start, rec in records[1:]:
    show = shown(rec)
    for name, i in col.items():
        val = rec[i] if i < len(rec) else ""
        for ch, label in TARGETS.items():
            n = val.count(ch)
            if not n:
                continue
            key = (name, label)
            counts[key] = counts.get(key, 0) + n
            for m in re.finditer(re.escape(ch), val):
                ctx = val[max(0, m.start() - 60): m.start() + 50].replace("\n", " ")
                print(f"L{start:<4} {name:<9} {label:<22} shown: {show.get(name, 'hidden'):<40} | {ctx}")
print("\ntotals by column and character:")
for (name, label), n in sorted(counts.items()):
    print(f"  {name:<9} {label:<22} {n}")

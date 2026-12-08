"""Append the manifest rows for the two World Bank Ghana files saved by F-20261207-1, if absent. CRLF kept, every other
line byte-identical (same method as analysis/s9/timeline_facts.py append_manifest). Never runs write_manifest.py.
Run: .venv/bin/python -I reviews/fix/scratch/F-20261207-1/add_manifest_rows.py
"""
import hashlib
import pathlib

from pypdf import PdfReader

ROOT = pathlib.Path(__file__).resolve().parents[4]
MAN = ROOT / "data" / "MANIFEST.csv"
RETRIEVED = "2026-12-07"
TASK = "F-20261207-1"

FILES = [
    ("data/raw/worldbank/docs/WB_Ghana_Economic_Update_3_2018.pdf",
     "World Bank, 3rd Ghana Economic Update: Agriculture as an Engine of Growth and Jobs Creation (Feb 2018)",
     "https://documents1.worldbank.org/curated/en/113921519661644757/pdf/123707-REVISED-Ghana-Economic-Update-3-13-18-web.pdf",
     "Ghana as the Dutch disease comparison for the case study. PDF p.13: 2011 'the same year in which Ghana started oil "
     "production in commercial quantities'. PDF p.18: 'an early sign of Dutch Disease', possibly 'exacerbated by the sharp "
     "decline in public spending on the agriculture sector since 2011'. PDF p.26: 'Ghana's flexible exchange rate regime', "
     "cedi depreciations of 34% in 2014 and 16% in 2015. Quotes checked by analysis/s9/timeline_facts.py."),
    ("data/raw/worldbank/docs/WB_PID_Ghana_Gas_Oil_Capacity.pdf",
     "World Bank, Project Information Document 58200, Ghana Gas and Oil Capacity Building Project (PID prepared 22 Nov 2010)",
     "https://documents1.worldbank.org/curated/en/376441468282863368/pdf/582000PID0GH0gas0and0oil0capacity0rev.pdf",
     "Ghana as the Dutch disease comparison for the case study. PDF p.2: the Jubilee field's first phase 'will produce 120,000 "
     "barrels per day of oil, starting in late 2010' (a plan written before first oil). Quote checked by analysis/s9/timeline_facts.py."),
]


def csv_field(s: str) -> str:
    return '"' + s.replace('"', '""') + '"' if ("," in s or '"' in s) else s


raw = MAN.read_bytes()
eol = b"\r\n" if b"\r\n" in raw else b"\n"
text = raw.decode("utf-8")
lines = text.split(eol.decode("ascii"))
added = 0
for rel, source, url, note in FILES:
    if any(l.startswith(rel + ",") for l in lines):
        print("already present:", rel)
        continue
    path = ROOT / rel
    data = path.read_bytes()
    pages = len(PdfReader(str(path)).pages)
    notes = f"{TASK}. {note} rows={pages} pages. {len(data)} bytes. sha256 {hashlib.sha256(data).hexdigest()}."
    fields = [rel, source, url, RETRIEVED, str(pages), notes, TASK]
    line = ",".join(csv_field(f) for f in fields)
    if not raw.endswith(eol):
        raw += eol
    raw += line.encode("utf-8") + eol
    lines.append(line)
    added += 1
    print("added:", rel)
if added:
    MAN.write_bytes(raw)
body = [l for l in raw.split(b"\n") if l]
print("lines without CR:", sum(1 for l in body if not l.endswith(b"\r")))
print("rows added:", added)

"""Read-only: note and takeaway lengths of every section 4 chart against the Gate 3 limits (G3.18: notes at most 1,500
characters, takeaways at most 600), plus every string in the s4 charts, the page and the takeaways that says "wig",
carries a file path or an internal id, or uses an em dash or a semicolon.
Run from the repo root: python3 reviews/fix/scratch/F-20261207-3/report_lengths.py
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parents[4]
NOTE_MAX, TAKEAWAY_MAX = 1500, 600
WIG = re.compile(r"\bwigs?\b", re.I)
FILE_PATH = re.compile(r"\b(?:config|data|analysis|reviews|scripts|charts|app|queue|research|inbox)/[\w./-]+")
INTERNAL_ID = re.compile(r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+)\b")
URL = re.compile(r"https?://\S+")


def strings(obj, path=""):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield from strings(v, f"{path}.{k}" if path else k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            yield from strings(v, f"{path}[{i}]")
    elif isinstance(obj, str):
        yield path, obj


over = 0
for f in sorted(ROOT.glob("charts/s4-*.json")):
    c = json.loads(f.read_text(encoding="utf-8"))
    n, t = len(c.get("note") or ""), len(c.get("takeaway") or "")
    flag = ""
    if n > NOTE_MAX:
        flag += f"  NOTE OVER {NOTE_MAX}"
        over += 1
    if t > TAKEAWAY_MAX:
        flag += f"  TAKEAWAY OVER {TAKEAWAY_MAX}"
        over += 1
    print(f"{f.stem:28s} note {n:5d}  takeaway {t:4d}{flag}")
    cols = c.get("data", {}).get("columns", []) if isinstance(c.get("data"), dict) else []
    off = next((i for i, h in enumerate(cols) if str(h).startswith("Official HS 2002 name")), None)
    for path, s in strings(c):
        top = path.split(".")[0].split("[")[0]
        if top == "script" or (top == "sources" and path.endswith(".url")):
            continue
        hits = []
        cell = re.match(r"^data\.rows\[(\d+)\]\[(\d+)\]$", path)
        official_cell = cell is not None and off is not None and int(cell.group(2)) == off
        if WIG.search(s) and top != "note" and not official_cell:
            hits.append("wig")
        if FILE_PATH.search(s):
            hits.append(f"path {FILE_PATH.search(s).group(0)}")
        if top not in ("pending_clearance", "rubric_rows") and INTERNAL_ID.search(s):
            hits.append(f"id {INTERNAL_ID.search(s).group(0)}")
        if "—" in s or ";" in s:
            hits.append("em dash or semicolon")
        if hits:
            print(f"    {path}: {hits}: {s[:90]!r}")
print(f"{over} length problems")
for rel in ("content/s4.md", "analysis/s4/takeaways.md"):
    for i, line in enumerate((ROOT / rel).read_text(encoding="utf-8").splitlines(), start=1):
        text = URL.sub("", line)
        hits = []
        if WIG.search(text):
            hits.append("wig")
        if FILE_PATH.search(text):
            hits.append(f"path {FILE_PATH.search(text).group(0)}")
        if INTERNAL_ID.search(text):
            hits.append(f"id {INTERNAL_ID.search(text).group(0)}")
        if "—" in text or ";" in text:
            hits.append("em dash or semicolon")
        if hits:
            print(f"{rel} line {i}: {hits}: {line.strip()[:90]!r}")
print("text scan done")

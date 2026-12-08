"""F-20261207-6 scratch: which internal ids the data dictionary shows, and where.

Usage: .venv/bin/python reviews/fix/scratch/F-20261207-6/notes_ids.py <label>

Reads methods_<label>_manifest.json (the data dictionary as rendered) and
counts every internal id per column, split into "leading tag" (the cell starts
with the id) and "inside the text". Prints examples of each distinct id.
Read-only.
"""

import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else "now"
data = json.loads((HERE / f"methods_{label}_manifest.json").read_text(encoding="utf-8"))

ID = re.compile(
    r"\b(?:G\d\.\d+|T\d\.\d+[a-z]?|D-ANSD|D\d{1,2}|F-\d{8}-\d+|X\d+|Wave \d+|Gate \d+|DF\d+|E\d{1,2}|T\d|A\d|P\d)\b"
)
WEB = re.compile(r"https?://\S+")

count = Counter()
where = Counter()
examples = defaultdict(list)
cells_by_col = Counter()
for g in data["groups"]:
    for row in g["rows"]:
        for i, cell in enumerate(row):
            col = g["head"][i] if i < len(g["head"]) else str(i)
            if col == "Link":
                continue
            text = WEB.sub(" ", cell)
            found = list(ID.finditer(text))
            if not found:
                continue
            cells_by_col[col] += 1
            for m in found:
                key = re.sub(r"\d+", "N", m.group(0)) if m.group(0).startswith("F-") else m.group(0)
                count[(col, key)] += 1
                pos = "leading" if text.strip().startswith(m.group(0)) else "inside"
                where[(col, key, pos)] += 1
                if len(examples[(col, key, pos)]) < 2:
                    s = max(0, m.start() - 70)
                    examples[(col, key, pos)].append(text[s : m.end() + 70].replace("\n", " "))

print("cells with an id, by column:", dict(cells_by_col))
for (col, key), n in sorted(count.items(), key=lambda kv: (kv[0][0], -kv[1])):
    lead = where[(col, key, "leading")]
    inside = where[(col, key, "inside")]
    print(f"\n[{col}] {key}: {n} (leading {lead}, inside {inside})")
    for pos in ("leading", "inside"):
        for e in examples[(col, key, pos)]:
            print(f"    {pos}: ...{e}...")

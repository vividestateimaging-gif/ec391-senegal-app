"""Read-only: print every chart note's first 160 characters and some stats, to design the first-sentence rule.

Run from the repo root: .venv/bin/python reviews/fix/scratch/F-20261129-11/notes_dump.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent / "notes_dump.txt"
rows = []
for f in sorted((ROOT / "charts").glob("*.json")):
    c = json.loads(f.read_text(encoding="utf-8"))
    note = c.get("note") or ""
    rows.append((c["id"], len(note), note))

lines = [f"{len(rows)} charts"]
starts = {}
for cid, n, note in rows:
    w = note.split(" ")[0] if note else ""
    starts[w] = starts.get(w, 0) + 1
lines.append("first words: " + ", ".join(f"{k} x{v}" for k, v in sorted(starts.items(), key=lambda kv: -kv[1])[:40]))
# Period followed by a space and a lowercase letter, or abbreviation-like tokens.
abbrev = re.compile(r"\b(?:[A-Z]\.){1,3}|\b(?:e\.g|i\.e|vs|etc|No|p|pp|para|paras|Fig|cf|approx|al|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec|St|Inc|Ltd|Co|Corp|Rev|Vol|ch|art|eq|ed)\.(?=\s)")
for cid, n, note in rows:
    hits = sorted(set(m.group(0) for m in abbrev.finditer(note)))
    lines.append(f"--- {cid} ({n} chars) abbrevs: {hits}")
    lines.append(note[:400])
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("wrote", OUT, len(rows))

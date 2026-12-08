"""Print note and takeaway lengths of every s9 chart (Gate 3 limits: notes 1,500 characters, takeaways 600), plus the full
text of the Ghana charts for reading. Read-only. Run: .venv/bin/python reviews/fix/scratch/F-20261207-1/text_lengths.py
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[4]
for f in sorted((ROOT / "charts").glob("s9-*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    flag = " <-- over" if len(d["note"]) > 1500 or len(d["takeaway"]) > 600 else ""
    print(f"{f.stem:28s} note {len(d['note']):5d}  takeaway {len(d['takeaway']):4d}{flag}")
for cid in ("s9-ghana-oil-exports", "s9-ghana-real-rate", "s9-ghana-before-after"):
    p = ROOT / "charts" / f"{cid}.json"
    if not p.exists():
        continue
    d = json.loads(p.read_text(encoding="utf-8"))
    print("=" * 100)
    print(cid, "|", d["title"])
    print("SUBTITLE:", d.get("subtitle"))
    print("NOTE:", d["note"])
    print("TAKEAWAY:", d["takeaway"])
    if d["type"] == "table":
        print("COLUMNS:", d["data"]["columns"])
        for r in d["data"]["rows"]:
            print("  ", r)
    else:
        for s in d["data"]["series"]:
            print("  series", s["name"], s["iso3"], list(zip(s["x"], [None if v is None else round(v, 1) for v in s["y"]])))

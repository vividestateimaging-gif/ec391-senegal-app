"""Print note, takeaway, sources and lengths for the charts this task touches."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
IDS = ["s9-fiscal-balance", "s9-debt", "s9-rer-under-peg", "s9-growth-split",
       "s9-oil-destinations", "s1-timeline-events", "s1-income-timeline"]
for cid in IDS:
    c = json.loads((ROOT / "charts" / f"{cid}.json").read_text())
    print("=" * 100)
    print(cid, "| pending_clearance:", c.get("pending_clearance"))
    print("-- TITLE:", c.get("title"))
    print("-- SUBTITLE:", c.get("subtitle"))
    print(f"-- NOTE ({len(c.get('note', ''))}):")
    print(c.get("note"))
    print(f"-- TAKEAWAY ({len(c.get('takeaway', ''))}):")
    print(c.get("takeaway"))
    print("-- SOURCES:")
    for s in c.get("sources", []):
        print("   ", s.get("name"), "|", s.get("retrieved"))
    if cid == "s1-timeline-events":
        for r in c["data"]["rows"]:
            if "LNG" in r[1] or "LNG" in r[2]:
                print("-- E12 ROW:", r)
    if cid == "s1-income-timeline":
        for e in c.get("events", []):
            if e["id"] == "E12":
                print("-- E12 EVENT:", json.dumps(e, ensure_ascii=False))

"""T5.2-r4: condensed per-section chart text (no source lines, no series lists) and a
focused list of dated / legal / bloc / ranking sentences from every piece of site text.

Run from the repo root:  .venv/bin/python reviews/wave5/scratch/r4_t52_condense.py
Writes only under reviews/wave5/scratch/:
  r4_t52_text_<section>.md   condensed chart text per section (1..7, 9, gravity)
  r4_t52_datefacts.md        sentences with dates, agreements, membership, laws, ranks
  r4_t52_style.md            em dashes, en dashes, semicolons in site text (minor)
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "reviews" / "wave5" / "scratch"
CHARTS = sorted((ROOT / "charts").glob("*.json"))

per_section = {}
for p in CHARTS:
    c = json.loads(p.read_text())
    sec = str(c.get("section"))
    L = per_section.setdefault(sec, [])
    L.append(f"## {c.get('id')}  [{c.get('type')}]")
    L.append(f"TITLE: {c.get('title')}")
    if c.get("subtitle"):
        L.append(f"SUBTITLE: {c.get('subtitle')}")
    if c.get("rank"):
        L.append(f"RANK: {json.dumps(c['rank'])}")
    if c.get("pending_clearance"):
        L.append(f"PENDING_CLEARANCE: {c['pending_clearance']}")
    srcnames = [s.get("name") for s in c.get("sources", [])]
    L.append(f"SOURCES ({len(srcnames)}): " + " || ".join(srcnames))
    L.append(f"TAKEAWAY: {c.get('takeaway')}")
    L.append(f"NOTE: {c.get('note')}")
    data = c.get("data", {})
    if c.get("type") == "table":
        L.append(f"COLUMNS: {data.get('columns')}")
        for r in data.get("rows", []):
            L.append("  ROW: " + " | ".join(str(x) for x in r))
    for extra in ("events", "annotations", "labels_note", "footnote"):
        if extra in c:
            L.append(f"{extra.upper()}: {json.dumps(c[extra], ensure_ascii=False)}")
    if isinstance(data, dict) and "events" in data:
        L.append(f"DATA.EVENTS: {json.dumps(data['events'], ensure_ascii=False)}")
    L.append("")

for sec, L in per_section.items():
    (OUT / f"r4_t52_text_{sec}.md").write_text("\n".join(L))

# focused extraction of dated / legal / membership / ranking sentences
KEY = re.compile(
    r"(\b1[89]\d\d\b|\b20[0-4]\d\b|\bsince\b|\bsigned\b|in force|\bratif|\bmember|\bleft\b|\bexit|\bwithdr|"
    r"\blaw\b|\bcode\b|\btreaty|\bagreement|\bprotocol|\bconvention|\bconstitution|\bpresident|\bchair|"
    r"\bdevalu|\bpeg|\bfixed at|\bfirst oil|\bfirst gas|\bLNG\b|\bdiscover|\bfound\b|\bbanned?\b|\bduty\b|"
    r"\broyalt|\bbinding|\bbound\b|\bWTO\b|\bGATT\b|\bLDC\b|least developed|\bAGOA\b|\bEBA\b|Everything But Arms|"
    r"\bAfCFTA\b|\bECOWAS\b|\bWAEMU\b|\bBIT\b|\bBITs\b|\bof \d+\b|\brank)",
    re.I,
)
SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9(\"'])")

facts = ["# Dated, legal, membership and ranking sentences (auto-extracted)", ""]


def add_sentences(where, text):
    if not isinstance(text, str) or not text.strip():
        return
    for s in SPLIT.split(text.strip()):
        if KEY.search(s):
            facts.append(f"- [{where}] {s.strip()}")


for p in CHARTS:
    c = json.loads(p.read_text())
    cid = c.get("id")
    for k in ("title", "subtitle", "takeaway", "note"):
        add_sentences(f"{cid}.{k}", c.get(k))
    data = c.get("data", {})
    if c.get("type") == "table":
        for i, r in enumerate(data.get("rows", [])):
            add_sentences(f"{cid}.row{i}", " | ".join(str(x) for x in r))
    for extra in ("events",):
        if extra in c:
            add_sentences(f"{cid}.{extra}", json.dumps(c[extra], ensure_ascii=False))
        if isinstance(data, dict) and extra in data:
            add_sentences(f"{cid}.data.{extra}", json.dumps(data[extra], ensure_ascii=False))

for p in sorted((ROOT / "content").glob("*.md")):
    for i, line in enumerate(p.read_text().splitlines(), 1):
        add_sentences(f"content/{p.name}:{i}", line)
for p in sorted((ROOT / "analysis").glob("*/takeaways.md")):
    for i, line in enumerate(p.read_text().splitlines(), 1):
        add_sentences(f"{p.parent.name}/takeaways.md:{i}", line)

(OUT / "r4_t52_datefacts.md").write_text("\n".join(facts) + "\n")

# style scan (minor): em dash, en dash, semicolon in site text
style = ["# Style scan (em dash, en dash, semicolon)", ""]


def scan(where, text):
    if not isinstance(text, str):
        return
    for ch, name in (("—", "em dash"), ("–", "en dash"), (";", "semicolon")):
        if ch in text:
            style.append(f"- {name} | {where} | {text[:160]}")


for p in CHARTS:
    c = json.loads(p.read_text())
    cid = c.get("id")
    for k in ("title", "subtitle", "takeaway", "note", "x_label", "y_label", "units"):
        scan(f"{cid}.{k}", c.get(k))
    data = c.get("data", {})
    if c.get("type") == "table":
        for i, r in enumerate(data.get("rows", [])):
            for j, cell in enumerate(r):
                scan(f"{cid}.row{i}.col{j}", cell if isinstance(cell, str) else None)
        for j, col in enumerate(data.get("columns", [])):
            scan(f"{cid}.col{j}", col if isinstance(col, str) else None)
    if isinstance(data, dict):
        for s in data.get("series", []) or []:
            scan(f"{cid}.series", s.get("name") if isinstance(s, dict) else None)
    if "events" in c:
        scan(f"{cid}.events", json.dumps(c["events"], ensure_ascii=False))
for p in sorted((ROOT / "content").glob("*.md")):
    for i, line in enumerate(p.read_text().splitlines(), 1):
        scan(f"content/{p.name}:{i}", line)
for p in sorted((ROOT / "analysis").glob("*/takeaways.md")):
    for i, line in enumerate(p.read_text().splitlines(), 1):
        scan(f"{p.parent.name}/takeaways.md:{i}", line)
for p in sorted((ROOT / "app" / "src").rglob("*.ts*")):
    for i, line in enumerate(p.read_text().splitlines(), 1):
        # only user-facing-looking strings: lines containing a quote and letters, skip imports and comments
        if line.strip().startswith(("//", "*", "/*", "import")):
            continue
        for ch, name in (("—", "em dash"), ("–", "en dash")):
            if ch in line:
                style.append(f"- {name} | app/src/{p.relative_to(ROOT / 'app' / 'src')}:{i} | {line.strip()[:160]}")
(OUT / "r4_t52_style.md").write_text("\n".join(style) + "\n")
print("sections:", sorted(per_section), "facts:", len(facts) - 2, "style hits:", len(style) - 2)

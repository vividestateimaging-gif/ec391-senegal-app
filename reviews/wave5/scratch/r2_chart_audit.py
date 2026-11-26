"""T5.3-r2 chart audit. Reads charts/*.json and reports missing labels, units, notes,
sources, takeaways and ranks, as Ramondo's guidelines require. Read-only."""
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
CHARTS = ROOT / "charts"
OUT = ROOT / "reviews" / "wave5" / "scratch"

NO_AXES = {"table", "radar", "treemap"}
UNIT_HINTS = re.compile(r"(%|percent|US\$|USD|dollar|index|score|years?|tonnes|billion|million|ratio|rank|log|km|share|people|count|number|points|FCFA|CFA|elasticity|coefficient|per |of GDP|= 100|0 to|1 =|number of|records|projects|treaties|months?|growth|rate|value)", re.I)
INDEX_WORDS = re.compile(r"(HDI|human development|LPI|logistics|CPI|corruption|WGI|governance|B-READY|doing business|gini|herfindahl|HHI|rank|openness|RCA|capital per worker|participation|forwardness|tariff|debt|inflation|FDI)", re.I)

rows = []
takeaways = []
notes = []
missing = []
index_no_rank = []
pending = []
domains = {}
sections = {}

for f in sorted(CHARTS.glob("*.json")):
    c = json.loads(f.read_text())
    cid = c.get("id")
    typ = c.get("type")
    sec = str(c.get("section"))
    sections.setdefault(sec, []).append(cid)
    probs = []
    if cid != f.stem:
        probs.append("id!=filename")
    if typ not in NO_AXES:
        if not c.get("x_label"):
            probs.append("no x_label")
        if not c.get("y_label"):
            probs.append("no y_label")
        elif not UNIT_HINTS.search(c["y_label"]):
            probs.append(f"y_label without unit hint: {c['y_label']!r}")
    if not c.get("units"):
        probs.append("no units")
    if not c.get("note") or len(c["note"].strip()) < 20:
        probs.append("note missing/short")
    srcs = c.get("sources") or []
    if not srcs:
        probs.append("no sources")
    for s in srcs:
        if not s.get("url") or not s.get("retrieved") or not s.get("name"):
            probs.append("source missing name/url/retrieved")
        d = urlparse(s.get("url", "")).netloc
        domains[d] = domains.get(d, 0) + 1
    if not c.get("takeaway") or len(c["takeaway"].strip()) < 20:
        probs.append("takeaway missing/short")
    if not c.get("rubric_rows"):
        probs.append("no rubric_rows")
    if not c.get("script"):
        probs.append("no script")
    rk = c.get("rank")
    has_rank = bool(rk and rk.get("global") is not None and rk.get("regional") is not None)
    is_indexy = bool(INDEX_WORDS.search(c.get("title", "") + " " + cid))
    if is_indexy and not has_rank:
        # check whether the takeaway or note carries "of N" rank text instead
        txt = (c.get("takeaway", "") + " " + c.get("note", ""))
        n_of = len(re.findall(r"\b\d+ of \d+\b", txt))
        index_no_rank.append((cid, typ, n_of))
    if c.get("pending_clearance"):
        pending.append((cid, c["pending_clearance"]))
    rows.append((cid, sec, typ, has_rank, len(srcs), probs))
    if probs:
        missing.append((cid, probs))
    takeaways.append(f"{cid} [{typ}, s{sec}] TITLE: {c.get('title')}\n   X: {c.get('x_label')} | Y: {c.get('y_label')} | UNITS: {c.get('units')}\n   RANK: {rk}\n   TAKEAWAY: {c.get('takeaway')}\n")
    notes.append(f"### {cid}\nTITLE: {c.get('title')}\nSUBTITLE: {c.get('subtitle')}\nNOTE: {c.get('note')}\nSOURCES: {json.dumps(srcs, ensure_ascii=False)}\nRUBRIC: {c.get('rubric_rows')}  SCRIPT: {c.get('script')}  PENDING: {c.get('pending_clearance')}\n")

print(f"charts: {len(rows)}")
print("by section:", {k: len(v) for k, v in sorted(sections.items())})
print("by type:", {t: sum(1 for r in rows if r[2] == t) for t in sorted({r[2] for r in rows})})
print(f"charts with rank field (global+regional): {sum(1 for r in rows if r[3])}")
print("\n== SCHEMA PROBLEMS ==")
for cid, probs in missing:
    print(cid, "->", "; ".join(probs))
print(f"({len(missing)} charts with at least one problem)")
print("\n== INDEX-LIKE CHARTS WITHOUT A rank FIELD (n = count of 'x of N' strings in takeaway+note) ==")
for cid, typ, n in index_no_rank:
    print(f"{cid} [{typ}] n_of_N_in_text={n}")
print("\n== PENDING CLEARANCE ==")
for cid, p in pending:
    print(cid, p)
print("\n== SOURCE DOMAINS ==")
for d, n in sorted(domains.items(), key=lambda x: -x[1]):
    print(f"{n:4d}  {d}")

(OUT / "r2_chart_takeaways.txt").write_text("\n".join(takeaways))
(OUT / "r2_chart_notes.txt").write_text("\n".join(notes))
print("\nwrote r2_chart_takeaways.txt and r2_chart_notes.txt")

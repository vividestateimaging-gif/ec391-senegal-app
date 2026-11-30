"""T5.2-r4 claim checker: text-only dump of every chart JSON (titles, notes, takeaways,
sources, ranks, pending flags, table rows, events) and a source-domain classification.

Run from the repo root:  .venv/bin/python reviews/wave5/scratch/r4_t52_dump.py
Writes (only under reviews/wave5/scratch/):
  r4_t52_charts_text.md   text fields of all charts
  r4_t52_cites.csv        one row per chart source: domain class, pending flag, manifest match
  r4_t52_cites_summary.txt
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CHARTS = sorted((ROOT / "charts").glob("*.json"))
OUT_DIR = ROOT / "reviews" / "wave5" / "scratch"

APPROVED = [
    "worldbank.org", "transparency.org", "transparencycdn.org", "undp.org", "imf.org",
    "oecd.org", "unctad.org", "wto.org", "designoftradeagreements.org", "comtrade.un.org",
    "comtradeapi.un.org", "cepii.fr", "oec.world", "rug.nl", "dataverse.nl", "wiod.org",
    "worldmrio.com", "fdimarkets.com", "ansd.sn", "bceao.int",
]
PENDING = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org"]


def domain(url):
    m = re.match(r"https?://([^/]+)/?", url or "")
    return m.group(1).lower() if m else ""


def classify(d):
    if any(d == p or d.endswith("." + p) for p in PENDING):
        return "pending"
    if any(d == a or d.endswith("." + a) for a in APPROVED):
        return "approved"
    return "NOT-APPROVED"


# manifest urls
man_urls = set()
man_path = ROOT / "data" / "MANIFEST.csv"
with man_path.open(newline="") as f:
    for row in csv.DictReader(f):
        u = (row.get("url") or "").strip()
        if u:
            man_urls.add(u)
            man_urls.add(u.rstrip("/"))

lines = ["# T5.2-r4 chart text dump", ""]
cites = []
for p in CHARTS:
    c = json.loads(p.read_text())
    lines.append(f"## {c.get('id', p.stem)}")
    lines.append(f"- section {c.get('section')} | type {c.get('type')} | rubric {c.get('rubric_rows')} | script {c.get('script')}")
    for k in ("title", "subtitle", "x_label", "y_label", "units"):
        if c.get(k):
            lines.append(f"- {k}: {c[k]}")
    if c.get("rank"):
        lines.append(f"- rank: {json.dumps(c['rank'])}")
    if c.get("pending_clearance"):
        lines.append(f"- PENDING_CLEARANCE: {c['pending_clearance']}")
    for s in c.get("sources", []):
        d = domain(s.get("url", ""))
        cls = classify(d)
        in_man = "yes" if (s.get("url", "").strip() in man_urls or s.get("url", "").strip().rstrip("/") in man_urls) else "no"
        lines.append(f"- source: {s.get('name')} | {s.get('url')} | {s.get('retrieved')} | {cls} | manifest={in_man}")
        cites.append(dict(chart=c.get("id"), name=s.get("name"), url=s.get("url"), retrieved=s.get("retrieved"),
                          domain=d, cls=cls, pending_flag=";".join(c.get("pending_clearance") or []), in_manifest=in_man))
    lines.append(f"- takeaway: {c.get('takeaway')}")
    lines.append(f"- note: {c.get('note')}")
    data = c.get("data", {})
    if c.get("type") == "table":
        lines.append(f"- columns: {data.get('columns')}")
        for r in data.get("rows", []):
            lines.append(f"  - row: {r}")
    else:
        names = [s.get("name") for s in data.get("series", [])] if isinstance(data, dict) else []
        if names:
            lines.append(f"- series: {names}")
    for extra in ("events", "annotations", "labels_note", "preliminary_x", "footnote"):
        if extra in c:
            lines.append(f"- {extra}: {json.dumps(c[extra], ensure_ascii=False)}")
    if isinstance(data, dict) and "events" in data:
        lines.append(f"- data.events: {json.dumps(data['events'], ensure_ascii=False)}")
    # any other top-level string fields not covered
    known = {"id", "section", "type", "rubric_rows", "script", "title", "subtitle", "x_label", "y_label", "units",
             "rank", "pending_clearance", "sources", "takeaway", "note", "data", "events", "annotations",
             "labels_note", "preliminary_x", "footnote", "peer_switcher", "year_slider", "x_scale", "y_scale"}
    for k, v in c.items():
        if k not in known:
            lines.append(f"- OTHER {k}: {json.dumps(v, ensure_ascii=False)[:1500]}")
    lines.append("")

(OUT_DIR / "r4_t52_charts_text.md").write_text("\n".join(lines))
with (OUT_DIR / "r4_t52_cites.csv").open("w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(cites[0].keys()))
    w.writeheader()
    w.writerows(cites)

summ = []
summ.append(f"charts: {len(CHARTS)}  source entries: {len(cites)}")
from collections import Counter
summ.append("by class: " + str(Counter(c['cls'] for c in cites)))
summ.append("not in manifest: " + str(sum(1 for c in cites if c['in_manifest'] == 'no')))
summ.append("")
summ.append("## NOT-APPROVED domains")
for c in cites:
    if c["cls"] == "NOT-APPROVED":
        summ.append(f"- {c['chart']} | {c['name']} | {c['url']}")
summ.append("")
summ.append("## pending-domain sources WITHOUT a pending_clearance flag on the chart")
for c in cites:
    if c["cls"] == "pending" and not c["pending_flag"]:
        summ.append(f"- {c['chart']} | {c['name']} | {c['url']}")
summ.append("")
summ.append("## charts WITH a pending_clearance flag (and their pending-domain sources)")
flagged = {}
for c in cites:
    if c["pending_flag"]:
        flagged.setdefault(c["chart"], set())
        if c["cls"] == "pending":
            flagged[c["chart"]].add(c["domain"])
for k, v in sorted(flagged.items()):
    summ.append(f"- {k}: {sorted(v) or 'no pending-domain source in sources list'}")
summ.append("")
summ.append("## sources not found in data/MANIFEST.csv (exact url)")
for c in cites:
    if c["in_manifest"] == "no":
        summ.append(f"- {c['chart']} | {c['name']} | {c['url']} | {c['retrieved']}")
(OUT_DIR / "r4_t52_cites_summary.txt").write_text("\n".join(summ) + "\n")
print("\n".join(summ[:4]))
print("wrote", OUT_DIR / "r4_t52_charts_text.md")

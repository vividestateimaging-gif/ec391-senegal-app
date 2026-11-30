"""Audit every chart JSON for what Ramondo's guidelines require on a figure:
axis labels, units, footnote (note), source (name, URL, date), takeaway, ranks.
Also map which charts are embedded in page text and which only appear in the chart gallery.
Writes reviews/wave5/scratch/r4_chart_audit.md. Read-only on charts/ and content/.
"""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".")
CHARTS = sorted((ROOT / "charts").glob("*.json"))
CONTENT = sorted((ROOT / "content").glob("*.md"))
OUT = ROOT / "reviews/wave5/scratch/r4_chart_audit.md"

NO_AXES = {"table", "radar", "treemap"}
UNIT_HINTS = re.compile(
    r"(%|percent|US\$|USD|dollar|billion|million|thousand|index|score|rank|year|share|ratio|"
    r"tonnes|FCFA|CFA|km|points|log|number|count|per |of GDP|= 100|elasticity|coefficient|"
    r"HS |chapter|partner|product|sector|country|economy|bloc|measure|band|type|group|destination|"
    r"source|dimension|component|pillar|topic|industry|instrument|month|growth|rate|value|exports|imports)",
    re.I,
)
INTERNAL_ID = re.compile(r"\b(G1\.\d+|T\d\.\d+|D\d{1,2}\b|F-2026\d{4}-\d+)")
RANK_PAT = re.compile(r"\b\d{1,3} of \d{1,3}\b")

approved_domains = [
    "worldbank.org", "api.worldbank.org", "data.worldbank.org", "info.worldbank.org", "documents.worldbank.org",
    "transparency.org", "transparencycdn.org", "undp.org", "hdr.undp.org", "imf.org", "oecd.org", "stats.oecd.org",
    "sdmx.oecd.org", "unctad.org", "unctadstat.unctad.org", "investmentpolicy.unctad.org", "wto.org", "rtais.wto.org",
    "docs.wto.org", "data.wto.org", "wits.worldbank.org", "designoftradeagreements.org", "comtrade.un.org",
    "comtradeapi.un.org", "cepii.fr", "oec.world", "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com",
    "fdimarkets.com", "ansd.sn", "bceao.int", "ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov",
    "faolex.fao.org", "fao.org", "ecb.europa.eu", "eurostat", "europa.eu",
]
pending_domains = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org", "fao.org"]


def domain(url: str) -> str:
    m = re.match(r"https?://([^/]+)/?", url or "")
    return m.group(1).lower() if m else ""


# which chart ids are embedded in page text, and in which page
embedded = defaultdict(list)
mentioned = defaultdict(list)
style_issues = []
for f in CONTENT:
    text = f.read_text()
    for m in re.finditer(r"\[\[chart:([a-z0-9\-]+)\]\]", text):
        embedded[m.group(1)].append(f.stem)
    for m in re.finditer(r"\(([^()]*?)\)", text):
        for tok in re.split(r"[,\s]+", m.group(1)):
            if re.fullmatch(r"(s\d|gravity)-[a-z0-9\-]+", tok):
                mentioned[tok].append(f.stem)
    for i, line in enumerate(text.splitlines(), 1):
        if "—" in line or "–" in line:
            style_issues.append(f"{f.name}:{i}: em/en dash")
        if ";" in line and not line.strip().startswith("|") and "http" not in line:
            style_issues.append(f"{f.name}:{i}: semicolon")

rows = []
problems = defaultdict(list)
per_section = Counter()
per_type = Counter()
pending = defaultdict(list)
rank_field = []
rank_in_text = []
index_like = []
for f in CHARTS:
    c = json.loads(f.read_text())
    cid = c.get("id", f.stem)
    per_section[c.get("section")] += 1
    per_type[c.get("type")] += 1
    t = c.get("type")
    issues = []
    for key in ("title", "units", "note", "takeaway", "sources", "rubric_rows", "script"):
        v = c.get(key)
        if v in (None, "", [], {}):
            issues.append(f"missing {key}")
    if t not in NO_AXES:
        for key in ("x_label", "y_label"):
            v = c.get(key)
            if not v:
                issues.append(f"missing {key}")
            elif not UNIT_HINTS.search(v):
                issues.append(f"{key} has no unit hint: '{v}'")
    for s in c.get("sources", []) or []:
        for key in ("name", "url", "retrieved"):
            if not s.get(key):
                issues.append(f"source missing {key}")
        d = domain(s.get("url", ""))
        if d and not any(d.endswith(a) for a in approved_domains):
            issues.append(f"source domain not in approved list: {d}")
        if any(d.endswith(p) for p in pending_domains) and not c.get("pending_clearance"):
            issues.append(f"pending-clearance domain {d} but no pending_clearance field")
    for key in ("title", "note", "takeaway", "subtitle"):
        v = c.get(key) or ""
        if INTERNAL_ID.search(v):
            issues.append(f"internal id in {key}: {INTERNAL_ID.search(v).group(0)}")
        if "—" in v or ";" in v:
            issues.append(f"em dash or semicolon in {key}")
    tk = c.get("takeaway") or ""
    if len(tk.split(".")) > 4 and len(tk) > 400:
        issues.append(f"takeaway long ({len(tk)} chars)")
    if c.get("pending_clearance"):
        pending[tuple(c["pending_clearance"])].append(cid)
    if c.get("rank"):
        rank_field.append(cid)
    if RANK_PAT.search(tk) or RANK_PAT.search(c.get("note") or ""):
        rank_in_text.append(cid)
    title_l = (c.get("title") or "").lower()
    if any(k in title_l for k in ("index", "rank", "wgi", "cpi", "lpi", "b-ready", "doing business", "hdi", "governance", "corruption", "logistics")):
        index_like.append(cid)
    if cid not in embedded:
        issues.append("not embedded in any page text ([[chart:id]]); gallery only")
    for i in issues:
        problems[i.split(":")[0]].append(cid)
    rows.append((cid, c.get("section"), t, c.get("x_label", ""), c.get("y_label", ""), c.get("units", ""), len(c.get("sources", []) or []), len(c.get("note") or ""), len(tk), "; ".join(issues)))

lines = ["# r4 chart audit (142 JSON files)\n"]
lines.append(f"Charts: {len(CHARTS)}. Per section: {dict(sorted(per_section.items(), key=lambda kv: str(kv[0])))}. Per type: {dict(per_type)}\n")
lines.append("## Problem summary (issue -> charts)\n")
for k, v in sorted(problems.items(), key=lambda kv: -len(kv[1])):
    lines.append(f"- **{k}** ({len(v)}): {', '.join(v)}")
lines.append("\n## Charts with a `rank` field: " + f"{len(rank_field)}: {', '.join(rank_field) or 'none'}")
lines.append("\n## Charts with 'x of N' rank wording in takeaway or note: " + f"{len(rank_in_text)}")
lines.append(", ".join(rank_in_text))
lines.append("\n## Index-like charts (title mentions an index) and whether they carry a rank in text")
for cid in index_like:
    lines.append(f"- {cid}: rank in text = {cid in rank_in_text}, rank field = {cid in rank_field}")
lines.append("\n## Pending clearance")
for k, v in pending.items():
    lines.append(f"- {list(k)}: {len(v)}: {', '.join(v)}")
lines.append("\n## Embedded vs gallery-only")
not_embedded = [r[0] for r in rows if r[0] not in embedded]
lines.append(f"Embedded in page text: {len(embedded)}. Not embedded: {len(not_embedded)}: {', '.join(not_embedded)}")
lines.append("\n## Content style issues (em dash / semicolon)")
lines.extend(f"- {s}" for s in style_issues[:80])
lines.append("\n## Full table")
lines.append("| id | sec | type | x_label | y_label | units | n_src | note_len | takeaway_len | issues |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    lines.append("| " + " | ".join(str(x).replace("|", "/") for x in r) + " |")
OUT.write_text("\n".join(lines))
print(f"wrote {OUT}")
print("problems:", {k: len(v) for k, v in problems.items()})
print("not embedded:", len(not_embedded))
print("style issues:", len(style_issues))

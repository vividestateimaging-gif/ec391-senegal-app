"""T5.3 r4 (grade as Ramondo): my own audit of every charts/*.json against her
figure rules (axis labels, units, footnote, source, takeaway) and her ranking rule,
plus a map of rubric rows to charts and of charts to pages.

Run from the repo root:  .venv/bin/python reviews/wave5/scratch/r4_grade_chart_audit.py
Writes reviews/wave5/scratch/r4_grade_chart_audit.md and r4_grade_chart_audit.csv. Read-only elsewhere.
"""
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(".").resolve()
CHARTS = sorted((ROOT / "charts").glob("*.json"))
CONTENT = sorted((ROOT / "content").glob("*.md"))
OUT_MD = ROOT / "reviews/wave5/scratch/r4_grade_chart_audit.md"
OUT_CSV = ROOT / "reviews/wave5/scratch/r4_grade_chart_audit.csv"

NO_AXES = {"table", "radar", "treemap"}
# A label counts as carrying a unit when it names one of these (her rule: "clearly label axes, include units").
UNIT_RE = re.compile(
    r"(%|percent|per cent|US\$|USD|dollars?|billion|million|thousand|tonnes|FCFA|CFA|km|index|score|rank|"
    r"ratio|share|points?|log|number|count|years?|= ?100|elasticity|coefficient|0 to 1|0 to 100|out of|per )",
    re.I,
)
# Category axes: a label that names the category is fine without a unit.
CATEGORY_RE = re.compile(
    r"(partner|product|sector|country|economy|economies|bloc|measure|band|type|group|destination|source|dimension|"
    r"component|pillar|topic|industry|instrument|chapter|heading|HS|year|month|edition|region|exporter|importer|"
    r"treaty|agreement|stage|motive|owner|investor|field|indicator|category)",
    re.I,
)
RANK_RE = re.compile(r"\b\d{1,3} of \d{1,3}\b")
INDEX_WORDS = ("index", "rank", "wgi", "cpi", "lpi", "b-ready", "doing business", "hdi", "governance", "corruption",
               "logistics", "herfindahl", "hhi", "complexity", "openness", "participation", "forwardness")
APPROVED = [
    "worldbank.org", "transparency.org", "transparencycdn.org", "undp.org", "imf.org", "oecd.org", "unctad.org",
    "wto.org", "designoftradeagreements.org", "comtrade.un.org", "comtradeapi.un.org", "cepii.fr", "oec.world",
    "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com", "fdimarkets.com", "ansd.sn", "bceao.int",
]
PENDING_HOSTS = ["ecowas.int", "au.int", "au-afcfta.org", "ustr.gov", "govinfo.gov", "faolex.fao.org", "fao.org"]
FOLDED = {
    "s3-baci-vs-wdi", "s3-structure-2025-comtrade", "s3-fuel-exports-comtrade", "s3-services-balance-peers",
    "gravity-distance-elasticity-by-year", "gravity-peer-distance-elasticity", "s6-stock-source-mirror",
    "s6-rank-exclusions", "s5-eora-gap-check", "s5-export-coverage",
}


def host(url):
    m = re.match(r"https?://([^/]+)/?", url or "")
    return m.group(1).lower() if m else ""


embedded = defaultdict(list)
for f in CONTENT:
    for m in re.finditer(r"\[\[chart:([a-z0-9\-]+)\]\]", f.read_text()):
        embedded[m.group(1)].append(f.stem)

rows = []
issues_by_kind = defaultdict(list)
rubric_map = defaultdict(list)
per_section = Counter()
per_type = Counter()
for f in CHARTS:
    c = json.loads(f.read_text())
    cid = c.get("id", f.stem)
    t = c.get("type")
    per_section[str(c.get("section"))] += 1
    per_type[t] += 1
    issues = []
    for key in ("title", "units", "note", "takeaway", "sources", "rubric_rows", "script"):
        if c.get(key) in (None, "", [], {}):
            issues.append(f"missing {key}")
    xl, yl = c.get("x_label") or "", c.get("y_label") or ""
    if t not in NO_AXES:
        if not xl:
            issues.append("missing x_label")
        elif not (UNIT_RE.search(xl) or CATEGORY_RE.search(xl)):
            issues.append(f"x_label has no unit or category word: '{xl}'")
        if not yl:
            issues.append("missing y_label")
        elif not (UNIT_RE.search(yl) or CATEGORY_RE.search(yl)):
            issues.append(f"y_label has no unit or category word: '{yl}'")
    units = c.get("units") or ""
    if units and len(units) < 3:
        issues.append(f"units too short: '{units}'")
    for s in c.get("sources") or []:
        for key in ("name", "url", "retrieved"):
            if not s.get(key):
                issues.append(f"source missing {key}")
        h = host(s.get("url", ""))
        if h and not any(h.endswith(a) for a in APPROVED):
            if any(h.endswith(p) for p in PENDING_HOSTS):
                if not c.get("pending_clearance"):
                    issues.append(f"pending host {h} without pending_clearance")
            else:
                issues.append(f"source host not approved: {h}")
    tk = c.get("takeaway") or ""
    note = c.get("note") or ""
    has_rank_field = bool(c.get("rank"))
    rank_text = RANK_RE.search(tk) or RANK_RE.search(note) or RANK_RE.search(c.get("subtitle") or "")
    title_l = (c.get("title") or "").lower()
    index_like = any(w in title_l for w in INDEX_WORDS)
    both_ranks = False
    if has_rank_field:
        r = c["rank"]
        both_ranks = bool(r.get("global") and r.get("regional"))
        if not r.get("global") and not r.get("regional_only") and not r.get("no_global"):
            issues.append("rank field lacks a global rank")
        if not r.get("regional"):
            issues.append("rank field lacks a regional rank")
    if index_like and not has_rank_field and not rank_text:
        issues.append("index-like chart with no rank (field or 'x of N' text)")
    if rank_text and not re.search(r"(worldwide|world|global)", tk + note, re.I):
        issues.append("rank text present but no global rank wording")
    if rank_text and not re.search(r"(Sub-Saharan|region|WAEMU|ECOWAS|West Africa)", tk + note, re.I):
        issues.append("rank text present but no regional rank wording")
    if len(tk) > 600:
        issues.append(f"takeaway very long ({len(tk)} chars)")
    if len(note) > 1500:
        issues.append(f"note very long ({len(note)} chars)")
    if re.search(r"\b(G1\.\d+|T\d\.\d+|D\d{1,2}|F-2026\d{4}-\d+)\b", tk + note + (c.get("title") or "")):
        issues.append("internal id in chart text")
    if "—" in tk + note or ";" in tk + note:
        issues.append("em dash or semicolon in text")
    where = embedded.get(cid, [])
    if not where:
        issues.append("not embedded in any page text (gallery only)")
    if cid in FOLDED:
        issues.append("shown folded (More detail)")
    for rr in c.get("rubric_rows") or []:
        rubric_map[rr].append(cid)
    for i in issues:
        issues_by_kind[i.split(":")[0].split(" (")[0]].append(cid)
    rows.append(dict(
        id=cid, section=c.get("section"), type=t, title=c.get("title"), x_label=xl, y_label=yl, units=units,
        n_sources=len(c.get("sources") or []), note_len=len(note), takeaway_len=len(tk), rank_field=has_rank_field,
        both_ranks=both_ranks, rank_text=bool(rank_text), index_like=index_like, pending=",".join(c.get("pending_clearance") or []),
        pages=",".join(where), rubric=",".join(c.get("rubric_rows") or []), issues=" | ".join(issues),
    ))

with OUT_CSV.open("w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

lines = [f"# r4 grade: chart audit ({len(CHARTS)} chart files)\n"]
lines.append(f"Per section: {dict(sorted(per_section.items()))}")
lines.append(f"Per type: {dict(per_type)}\n")
lines.append("## Issues (kind -> charts)\n")
for k, v in sorted(issues_by_kind.items(), key=lambda kv: -len(kv[1])):
    lines.append(f"- **{k}** ({len(v)}): {', '.join(v)}")
lines.append("\n## Rank coverage\n")
rf = [r["id"] for r in rows if r["rank_field"]]
rt = [r["id"] for r in rows if r["rank_text"] and not r["rank_field"]]
none = [r["id"] for r in rows if r["index_like"] and not r["rank_field"] and not r["rank_text"]]
lines.append(f"- rank field: {len(rf)}: {', '.join(rf)}")
lines.append(f"- rank only in text: {len(rt)}: {', '.join(rt)}")
lines.append(f"- index-like with no rank at all: {len(none)}: {', '.join(none) or 'none'}")
lines.append("\n## Rubric rows -> charts\n")
for rr in sorted(rubric_map, key=lambda s: (len(s.split('.')[0]), s)):
    lines.append(f"- {rr}: {len(rubric_map[rr])}: {', '.join(rubric_map[rr])}")
lines.append("\n## Pages -> charts embedded\n")
by_page = defaultdict(list)
for cid, pages in embedded.items():
    for p in pages:
        by_page[p].append(cid)
for p in sorted(by_page):
    lines.append(f"- {p}: {len(by_page[p])}")
lines.append("\n## Full table\n")
lines.append("| id | sec | type | x_label | y_label | units | src | rank | pages | issues |")
lines.append("|---|---|---|---|---|---|---|---|---|---|")
for r in rows:
    rk = "field" if r["rank_field"] else ("text" if r["rank_text"] else "")
    lines.append("| " + " | ".join(str(x).replace("|", "/") for x in (
        r["id"], r["section"], r["type"], r["x_label"], r["y_label"], r["units"], r["n_sources"], rk, r["pages"], r["issues"])) + " |")
OUT_MD.write_text("\n".join(lines) + "\n")
print(f"wrote {OUT_MD} and {OUT_CSV}")
print("issues:", {k: len(v) for k, v in issues_by_kind.items()})
print("rank field:", len(rf), "rank text only:", len(rt), "index-like no rank:", len(none))

"""Grader's chart audit (T6.3-T5.3). Reads every charts/*.json and content/*.md and reports,
per chart: missing axis labels, labels without a unit token, missing units, sources, note,
takeaway, rank field or 'of N' rank text, long notes/takeaways, hosts outside the approved
list, and placement on a page. Writes r5_grade_chart_audit.txt and .json in scratch."""
import glob
import json
import os
import re
from collections import Counter, defaultdict
from urllib.parse import urlparse

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
OUT_TXT = os.path.join(ROOT, "reviews/wave6/scratch/r5_grade_chart_audit.txt")
OUT_JSON = os.path.join(ROOT, "reviews/wave6/scratch/r5_grade_chart_audit.json")

NO_AXES = {"table", "radar", "treemap"}
UNIT_RE = re.compile(
    r"(%|percent|US\$|USD|dollar|index|score|year|ratio|log|km|tonne|billion|million|"
    r"point|count|number|rank|share|elasticity|coefficient|HHI|CFA|franc|per\b|people|"
    r"out of|\d+\s*to\s*\d+|0 to|=|chapter|partner|product|sector|industry|country|econom|"
    r"heading|destination|source|dimension|component|topic|pillar|measure|band|rate|\()",
    re.I,
)
RANK_RE = re.compile(r"\b\d+\s+of\s+\d+\b")
INDEX_WORDS = re.compile(r"\b(HDI|Human Development|WGI|Governance|B-READY|Doing Business|CPI|Corruption Perceptions|LPI|Logistics Performance)\b", re.I)

APPROVED_HOSTS = [
    "worldbank.org", "api.worldbank.org", "data.worldbank.org", "documents.worldbank.org",
    "databank.worldbank.org", "info.worldbank.org", "wits.worldbank.org", "pip.worldbank.org",
    "transparency.org", "transparencycdn.org", "undp.org", "hdr.undp.org", "imf.org",
    "oecd.org", "stats.oecd.org", "sdmx.oecd.org", "data-explorer.oecd.org", "unctad.org",
    "unctadstat.unctad.org", "investmentpolicy.unctad.org", "wto.org", "rtais.wto.org",
    "docs.wto.org", "data.wto.org", "ttd.wto.org", "stats.wto.org", "designoftradeagreements.org",
    "comtrade.un.org", "comtradeapi.un.org", "comtradeplus.un.org", "cepii.fr", "oec.world",
    "rug.nl", "dataverse.nl", "wiod.org", "worldmrio.com", "fdimarkets.com", "ansd.sn",
    "bceao.int", "un.org", "unstats.un.org",
]
OFFICIAL_HOSTS = ["congress.gov", "govinfo.gov", "au.int", "au-afcfta.org", "faolex.fao.org"]
OFFICIAL_LINE = "(official text, outside the course's approved source list)"


def host_ok(url):
    h = urlparse(url).netloc.lower()
    for a in APPROVED_HOSTS:
        if h == a or h.endswith("." + a):
            return "approved"
    for o in OFFICIAL_HOSTS:
        if h == o or h.endswith("." + o):
            return "official"
    return "other"


def main():
    charts = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "charts", "*.json"))):
        with open(f) as fh:
            charts[os.path.basename(f)[:-5]] = json.load(fh)

    content = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "content", "*.md"))):
        name = os.path.basename(f)[:-3]
        if name == "README":
            continue
        with open(f) as fh:
            content[name] = fh.read()
    placed = defaultdict(list)
    mentioned = defaultdict(set)
    bad_refs = defaultdict(set)
    for page, text in content.items():
        for m in re.finditer(r"\[\[chart:([a-z0-9-]+)\]\]", text):
            placed[m.group(1)].append(page)
        for m in re.finditer(r"\(([^()]*)\)", text):
            for tok in re.split(r"[,\s]+", m.group(1)):
                tok = tok.strip(".")
                if re.fullmatch(r"(s[1-9]|gravity)-[a-z0-9-]+", tok):
                    if tok in charts:
                        mentioned[tok].add(page)
                    else:
                        bad_refs[page].add(tok)

    rows = []
    rubric_map = defaultdict(list)
    for cid, c in charts.items():
        typ = c.get("type")
        issues = []
        if typ not in NO_AXES:
            for k in ("x_label", "y_label"):
                v = c.get(k, "")
                if not v or not str(v).strip():
                    issues.append(f"missing {k}")
                elif not UNIT_RE.search(str(v)):
                    issues.append(f"{k} has no unit token: '{v}'")
        if not c.get("units"):
            issues.append("missing units")
        srcs = c.get("sources") or []
        if not srcs:
            issues.append("no sources")
        hosts = []
        for s in srcs:
            if not s.get("name") or not s.get("url") or not s.get("retrieved"):
                issues.append("source missing name/url/retrieved")
            kind = host_ok(s.get("url", ""))
            hosts.append((urlparse(s.get("url", "")).netloc, kind, bool(s.get("outside_approved_list"))))
            if kind == "other":
                issues.append(f"source host not approved: {urlparse(s.get('url','')).netloc}")
            if kind == "official" and not s.get("outside_approved_list"):
                issues.append("official-text host not flagged")
        note = c.get("note", "") or ""
        take = c.get("takeaway", "") or ""
        if not note.strip():
            issues.append("missing note")
        if not take.strip():
            issues.append("missing takeaway")
        if len(note) > 1500:
            issues.append(f"note long ({len(note)} chars)")
        if len(take) > 600:
            issues.append(f"takeaway long ({len(take)} chars)")
        if any(h[1] == "official" for h in hosts) and OFFICIAL_LINE not in note:
            issues.append("official text used but disclaimer line absent from note")
        has_rank_field = bool(c.get("rank"))
        rank_in_take = bool(RANK_RE.search(take))
        rank_in_note = bool(RANK_RE.search(note))
        rank_in_table = False
        if typ == "table":
            cols = " ".join(str(x) for x in c.get("data", {}).get("columns", []))
            cells = " ".join(str(x) for r in c.get("data", {}).get("rows", []) for x in r)
            rank_in_table = bool(RANK_RE.search(cols + " " + cells)) or bool(re.search(r"rank", cols, re.I))
        index_chart = bool(INDEX_WORDS.search(c.get("title", "") + " " + cid)) or bool(
            set(c.get("rubric_rows", [])) & {"1.3", "2.3", "2.4", "2.5", "2.6", "2.7"}
        )
        if index_chart and not (has_rank_field or rank_in_take or rank_in_note or rank_in_table):
            issues.append("INDEX chart without any global/regional rank (no rank field, no 'N of M' in takeaway, note or table)")
        for r in c.get("rubric_rows", []) or []:
            rubric_map[r].append(cid)
        if not c.get("rubric_rows"):
            issues.append("no rubric_rows")
        if cid not in placed:
            issues.append("NOT PLACED on any page ([[chart:]] missing)")
        for bad in ("G1.", "T1.", "T2.", "F-2026", "pending clearance", "data/clean", "analysis/"):
            if bad in note or bad in take or bad in c.get("title", ""):
                issues.append(f"internal id/path in text: '{bad}'")
        rows.append(
            {
                "id": cid,
                "section": c.get("section"),
                "type": typ,
                "title": c.get("title"),
                "x_label": c.get("x_label"),
                "y_label": c.get("y_label"),
                "units": c.get("units"),
                "n_sources": len(srcs),
                "hosts": hosts,
                "note_len": len(note),
                "take_len": len(take),
                "rank_field": c.get("rank"),
                "rank_text": rank_in_take or rank_in_note or rank_in_table,
                "index_chart": index_chart,
                "peer_switcher": bool(c.get("peer_switcher")),
                "year_slider": bool(c.get("year_slider")),
                "rubric_rows": c.get("rubric_rows"),
                "placed": placed.get(cid, []),
                "issues": issues,
                "takeaway": take,
            }
        )

    with open(OUT_JSON, "w") as fh:
        json.dump({"rows": rows, "rubric_map": rubric_map, "bad_refs": {k: sorted(v) for k, v in bad_refs.items()}}, fh, indent=1)

    lines = []
    lines.append(f"charts: {len(charts)}  types: {dict(Counter(r['type'] for r in rows))}")
    lines.append(f"peer_switcher: {sum(r['peer_switcher'] for r in rows)}  year_slider: {sum(r['year_slider'] for r in rows)}")
    lines.append(f"rank field present: {sum(1 for r in rows if r['rank_field'])}  rank text present: {sum(1 for r in rows if r['rank_text'])}")
    lines.append(f"index charts: {sum(1 for r in rows if r['index_chart'])}")
    lines.append("")
    lines.append("== charts with issues ==")
    n_issue = 0
    for r in rows:
        if r["issues"]:
            n_issue += 1
            lines.append(f"{r['id']} [{r['type']}]: " + " | ".join(r["issues"]))
    lines.append(f"({n_issue} charts with at least one flag)")
    lines.append("")
    lines.append("== charts not placed on any page ==")
    for r in rows:
        if not r["placed"]:
            lines.append(f"{r['id']} (section {r['section']})")
    lines.append("")
    lines.append("== chart ids cited in page text that do not exist ==")
    for page, bads in sorted(bad_refs.items()):
        lines.append(f"{page}: {sorted(bads)}")
    lines.append("")
    lines.append("== placements per page ==")
    per_page = Counter()
    for cid, pages in placed.items():
        for p in pages:
            per_page[p] += 1
    for p, n in sorted(per_page.items()):
        lines.append(f"{p}: {n} charts placed")
    lines.append("")
    lines.append("== rubric row -> charts ==")
    for r in sorted(rubric_map, key=lambda s: tuple((0, int(x)) if x.isdigit() else (1, x) for x in str(s).split("."))):
        lines.append(f"{r}: {len(rubric_map[r])} charts: {', '.join(sorted(rubric_map[r]))}")
    lines.append("")
    lines.append("== source hosts used ==")
    hc = Counter()
    for r in rows:
        for h, kind, flagged in r["hosts"]:
            hc[(h, kind, flagged)] += 1
    for (h, kind, flagged), n in sorted(hc.items(), key=lambda x: -x[1]):
        lines.append(f"{n:4d}  {h}  [{kind}{', flagged' if flagged else ''}]")
    lines.append("")
    lines.append("== index charts: rank evidence ==")
    for r in rows:
        if r["index_chart"]:
            lines.append(f"{r['id']}: rank_field={'yes' if r['rank_field'] else 'no'} rank_text={'yes' if r['rank_text'] else 'no'}")
    lines.append("")
    lines.append("== all charts: labels and units ==")
    for r in rows:
        lines.append(f"{r['id']} [{r['type']}] x='{r['x_label']}' y='{r['y_label']}' units='{r['units']}' note={r['note_len']} take={r['take_len']} src={r['n_sources']}")
    with open(OUT_TXT, "w") as fh:
        fh.write("\n".join(lines) + "\n")
    print("\n".join(lines[:60]))
    print(f"... full report: {OUT_TXT}")


if __name__ == "__main__":
    main()

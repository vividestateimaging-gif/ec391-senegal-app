"""Grader audit of charts/*.json: labels, units, sources, notes, takeaways, ranks, placement.

Writes reviews/wave6/scratch/r5_chart_audit.txt (human summary) and r5_chart_audit.json (details).
Read-only on charts/ and content/.
"""
import glob
import json
import os
import re
from collections import Counter, defaultdict

ROOT = "/Users/caydenkhullar/Projects/ec391-senegal-app"
CHARTS = sorted(glob.glob(os.path.join(ROOT, "charts", "*.json")))
CONTENT = sorted(glob.glob(os.path.join(ROOT, "content", "*.md")))
OUT_TXT = os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_chart_audit.txt")
OUT_JSON = os.path.join(ROOT, "reviews", "wave6", "scratch", "r5_chart_audit.json")

NO_AXES = {"table", "radar", "treemap"}
UNIT_HINTS = ["%", "percent", "usd", "us$", "dollar", "index", "score", "year", "ratio", "share", "rank",
              "km", "tonne", "million", "billion", "fcfa", "cfa", "log", "count", "number", "per ", "points",
              "0 to", "0-1", "1 =", "scale", "months", "month", "sector", "partner", "country", "economy",
              "chapter", "heading", "product", "measure", "dimension", "pillar", "topic", "component", "band",
              "treaty", "bit", "agreement", "edition", "quarter", "decade", "group", "industry", "value",
              "coefficient", "elasticity", "export", "import", "rca", "hhi", "herfindahl"]

INTERNAL_ID = re.compile(r"\b(G1\.\d+|G3\.\d+|D\d{1,2}\b|T\d\.\d+|F-2026\d{4}-\d+|DF\d+|R[123]\b|C[1-5]\b)")
FILE_PATH = re.compile(r"\b(analysis|data|charts|config|scripts|content)/[\w./-]+")
EM_DASH = "—"

placed = defaultdict(list)  # chart id -> pages that place it
for path in CONTENT:
    name = os.path.basename(path)[:-3]
    text = open(path, encoding="utf-8").read()
    for cid in re.findall(r"\[\[chart:([\w-]+)\]\]", text):
        placed[cid].append(name)
    # also bare references in parentheses
    for cid in re.findall(r"\b((?:s[1-9]|gravity)-[a-z0-9-]+)\b", text):
        placed.setdefault(cid, placed.get(cid, []))

results = []
issues = defaultdict(list)
type_count = Counter()
section_count = Counter()
retrieved_dates = Counter()
hosts = Counter()
rank_in_text = 0

def has_unit(label: str) -> bool:
    l = label.lower()
    return any(h in l for h in UNIT_HINTS)

for path in CHARTS:
    cid_file = os.path.basename(path)[:-5]
    try:
        c = json.load(open(path, encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        issues["unreadable"].append(f"{cid_file}: {e}")
        continue
    cid = c.get("id")
    ctype = c.get("type")
    sec = str(c.get("section"))
    type_count[ctype] += 1
    section_count[sec] += 1
    r = {"id": cid, "type": ctype, "section": sec, "title": c.get("title")}
    if cid != cid_file:
        issues["id mismatch"].append(cid_file)
    for req in ["title", "units", "note", "takeaway", "sources", "rubric_rows", "script"]:
        if not c.get(req):
            issues[f"missing {req}"].append(cid)
    if ctype not in NO_AXES:
        xl, yl = c.get("x_label", ""), c.get("y_label", "")
        if not xl:
            issues["missing x_label"].append(cid)
        elif not has_unit(xl):
            issues["x_label without unit words"].append(f"{cid}: '{xl}'")
        if not yl:
            issues["missing y_label"].append(cid)
        elif not has_unit(yl):
            issues["y_label without unit words"].append(f"{cid}: '{yl}'")
        r["x_label"], r["y_label"] = xl, yl
    units = c.get("units", "")
    if units and units.strip().lower() in {"none", "n/a", "na", ""}:
        issues["units placeholder"].append(f"{cid}: '{units}'")
    # sources
    for s in c.get("sources", []) or []:
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                issues["source field missing"].append(f"{cid}: {k}")
        if s.get("retrieved"):
            retrieved_dates[s["retrieved"][:7]] += 1
        if s.get("url"):
            m = re.match(r"https?://([^/]+)/?", s["url"])
            if m:
                hosts[m.group(1)] += 1
        if s.get("outside_approved_list"):
            issues["official text outside approved list (labelled)"].append(f"{cid}: {s.get('name')}")
    note = c.get("note", "") or ""
    tk = c.get("takeaway", "") or ""
    r["note_len"], r["takeaway_len"] = len(note), len(tk)
    if len(tk) > 600:
        issues["takeaway over 600 chars"].append(f"{cid}: {len(tk)}")
    if len(note) > 1500:
        issues["note over 1500 chars"].append(f"{cid}: {len(note)}")
    if len(tk) < 40:
        issues["takeaway very short"].append(f"{cid}: '{tk}'")
    blob = " ".join([c.get("title", ""), c.get("subtitle", "") or "", note, tk, units,
                     c.get("x_label", "") or "", c.get("y_label", "") or "",
                     json.dumps(c.get("data", {}), ensure_ascii=False)])
    if INTERNAL_ID.search(blob):
        issues["internal id in chart text"].append(f"{cid}: {INTERNAL_ID.search(blob).group(0)}")
    if FILE_PATH.search(blob):
        issues["file path in chart text"].append(f"{cid}: {FILE_PATH.search(blob).group(0)}")
    if EM_DASH in blob:
        issues["em dash in chart text"].append(cid)
    if ";" in note or ";" in tk or ";" in c.get("title", ""):
        issues["semicolon in note/takeaway/title"].append(cid)
    if "pending" in blob.lower() and "clearance" in blob.lower():
        issues["pending clearance wording"].append(cid)
    if "pending_clearance" in c:
        issues["pending_clearance field present"].append(cid)
    for bad in ["undefined", "NaN", "null,", "TODO", "TBD", "lorem", "XXX"]:
        if bad in blob:
            issues[f"suspicious token '{bad}'"].append(cid)
    # ranks: does an index-like chart carry both ranks (field or text)?
    rank = c.get("rank")
    text_has_rank = bool(re.search(r"\b\d+ of \d+\b", tk + " " + note))
    if text_has_rank:
        rank_in_text += 1
    r["rank_field"] = bool(rank)
    r["rank_in_text"] = text_has_rank
    r["rubric_rows"] = c.get("rubric_rows")
    r["placed_on"] = placed.get(cid, [])
    if not placed.get(cid) and sec != "home":
        issues["chart not placed on any page via [[chart:]]"].append(cid)
    # series iso3 convention
    data = c.get("data", {})
    if ctype in {"line", "bar", "stacked_bar", "scatter"}:
        for s in data.get("series", []):
            if "iso3" not in s:
                issues["series without iso3"].append(f"{cid}: {s.get('name')}")
                break
            xs, ys = s.get("x", []), s.get("y", [])
            if len(xs) != len(ys):
                issues["series x/y length mismatch"].append(f"{cid}: {s.get('name')}")
            if any(v is None for v in ys) and ctype != "line":
                issues["null y values (non-line)"].append(f"{cid}: {s.get('name')}")
    if ctype == "table":
        cols = data.get("columns", [])
        for row in data.get("rows", []):
            if len(row) != len(cols):
                issues["table row length mismatch"].append(cid)
                break
    results.append(r)

# which charts answer index rubric rows but lack ranks anywhere
INDEX_ROWS = {"1.3", "2.3", "2.4", "2.5", "2.6", "2.7"}
for r in results:
    rows = set(r.get("rubric_rows") or [])
    if rows & INDEX_ROWS and not (r["rank_field"] or r["rank_in_text"]):
        issues["index chart with no rank in field/takeaway/note"].append(r["id"])

with open(OUT_TXT, "w", encoding="utf-8") as f:
    f.write(f"charts: {len(results)}\n")
    f.write(f"types: {dict(type_count)}\n")
    f.write(f"sections: {dict(sorted(section_count.items()))}\n")
    f.write(f"retrieved months: {dict(sorted(retrieved_dates.items()))}\n")
    f.write(f"source hosts: {dict(hosts.most_common())}\n")
    f.write(f"charts with 'N of M' rank wording in takeaway/note: {rank_in_text}\n\n")
    for k in sorted(issues):
        f.write(f"== {k} ({len(issues[k])}) ==\n")
        for v in issues[k]:
            f.write(f"  {v}\n")
        f.write("\n")
    f.write("== placement (charts per page) ==\n")
    per_page = Counter()
    for cid, pages in placed.items():
        for p in pages:
            per_page[p] += 1
    f.write(f"{dict(per_page)}\n")
json.dump(results, open(OUT_JSON, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
print(open(OUT_TXT, encoding="utf-8").read())

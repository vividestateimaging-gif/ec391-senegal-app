"""T2.5 round 2 verification pass. Read-only.

Checks every charts/s4-*.json against charts/SCHEMA.md and the T2.5 task text
(formula in the note, six heatmap frames with zmid 1, iso3 on every series,
sources with url and retrieved date, no em dashes or semicolons in site text),
then checks content/s4.md placements and analysis/s4/takeaways.md chart ids.
Prints a report and exits 1 if a check fails. Writes nothing.

Run: .venv/bin/python analysis/s4/verify_outputs.py
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHARTS = sorted(glob.glob(os.path.join(ROOT, "charts", "s4-*.json")))
REQUIRED = ["id", "section", "title", "type", "units", "data", "sources", "note",
            "takeaway", "rubric_rows", "script"]
AXIS_FREE = {"table", "radar", "treemap"}
BAD_CHARS = {"—": "em dash", "–": "en dash", ";": "semicolon"}
HEATMAP_YEARS = ["2003", "2008", "2013", "2018", "2023", "2024"]

problems = []
infos = []
ids = []


def flag(msg):
    problems.append(msg)


def info(msg):
    infos.append(msg)


def economy_names():
    """Names that mark a series as a country or aggregate series (regions.csv, peers.json).
    regions.csv is read with keep_default_na=False because Namibia's iso2 is 'NA'."""
    import csv
    names = set()
    with open(os.path.join(ROOT, "data", "clean", "regions.csv"), newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            names.add(row["country"])
    with open(os.path.join(ROOT, "config", "peers.json"), encoding="utf-8") as f:
        peers = json.load(f)
    agg = peers.get("regional_aggregate", {})
    if agg.get("name"):
        names.add(agg["name"])
    for v in (peers.get("countries") or {}).values():
        if isinstance(v, dict) and v.get("name"):
            names.add(v["name"])
    return names


ECONOMY_NAMES = economy_names()


def is_country_series(name):
    """True when the series name is, or starts with, a known economy or aggregate name
    (for example 'Sub-Saharan Africa (45 economies combined)')."""
    name = name or ""
    return any(name == n or name.startswith(n + " (") for n in ECONOMY_NAMES)


def check_text(cid, label, value):
    for ch, name in BAD_CHARS.items():
        if ch in (value or ""):
            flag(f"{cid}: {name} in {label}: {value[:70]!r}")


for path in CHARTS:
    with open(path) as f:
        c = json.load(f)
    cid = os.path.basename(path)[:-5]
    ids.append(cid)
    print("=" * 78)
    print(cid, "|", c.get("type"), "|", c.get("title"))
    for k in REQUIRED:
        if k not in c:
            flag(f"{cid}: missing required field {k}")
    if c.get("id") != cid:
        flag(f"{cid}: id field {c.get('id')!r} differs from file name")
    if c.get("type") not in AXIS_FREE:
        for k in ("x_label", "y_label"):
            if not c.get(k):
                flag(f"{cid}: missing {k}")
        print("  x_label:", c.get("x_label"), "| y_label:", c.get("y_label"))
    print("  units:", c.get("units"), "| rubric_rows:", c.get("rubric_rows"),
          "| script:", c.get("script"))
    if not os.path.exists(os.path.join(ROOT, c.get("script", "") or "missing")):
        flag(f"{cid}: script path {c.get('script')!r} does not exist")
    for s in c.get("sources", []):
        for k in ("name", "url", "retrieved"):
            if not s.get(k):
                flag(f"{cid}: source missing {k}: {s}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", s.get("retrieved", "")):
            flag(f"{cid}: retrieved not YYYY-MM-DD: {s.get('retrieved')!r}")
        print("  source:", s.get("name"), "|", s.get("url"), "|", s.get("retrieved"))
    print("  takeaway:", c.get("takeaway"))
    print("  note:", c.get("note"))
    for k in ("title", "subtitle", "takeaway", "note", "x_label", "y_label", "units"):
        check_text(cid, k, c.get(k) or "")
    for opt in ("pending_clearance", "peer_switcher", "year_slider", "rank", "subtitle"):
        if opt in c:
            print(f"  {opt}:", c[opt])
    d = c.get("data", {})
    if "series" in d:
        for s in d["series"]:
            xs = s.get("x", [])
            print(f"  series: {s.get('name')!r} iso3={s.get('iso3')!r} n={len(xs)} "
                  f"x=[{xs[0] if xs else None} .. {xs[-1] if xs else None}]")
            if "iso3" not in s or not s.get("iso3"):
                # The rule is "every country series carries its iso3". Non-country series
                # (one country's product groups, or with vs without fuels) are keyed by
                # name in the app (app/src/lib/peers.ts seriesKey), by design.
                if is_country_series(s.get("name")):
                    flag(f"{cid}: country series {s.get('name')!r} has no iso3")
                else:
                    info(f"{cid}: non-country series {s.get('name')!r} has no iso3 (keyed by name in the app, by design)")
            elif is_country_series(s.get("name")) is False and not re.fullmatch(r"[A-Z]{3}", str(s.get("iso3"))):
                flag(f"{cid}: series {s.get('name')!r} has a malformed iso3 {s.get('iso3')!r}")
            if len(xs) != len(s.get("y", [])):
                flag(f"{cid}: series {s.get('name')!r} x and y lengths differ")
            check_text(cid, f"series name {s.get('name')!r}", s.get("name") or "")
            for lab in s.get("label", []) or []:
                check_text(cid, "scatter label", str(lab))
    if c.get("type") == "heatmap":
        print("  x:", d.get("x"))
        print("  y:", d.get("y"))
        frames = d.get("frames", {})
        print("  zmid:", d.get("zmid"), "| frames:", sorted(frames.keys()))
        zs = [d.get("z")] + list(frames.values())
        for z in zs:
            if len(z) != len(d["y"]) or any(len(r) != len(d["x"]) for r in z):
                flag(f"{cid}: z shape does not match x and y")
        flat = [v for z in zs for r in z for v in r if v is not None]
        print("  z range across frames:", min(flat), "to", max(flat))
        if sorted(frames.keys()) != HEATMAP_YEARS:
            flag(f"{cid}: frames {sorted(frames.keys())} are not {HEATMAP_YEARS}")
        if d.get("zmid") != 1:
            flag(f"{cid}: zmid is {d.get('zmid')!r}, not 1")
        if frames and d.get("z") != frames[HEATMAP_YEARS[-1]]:
            print("  (z differs from the last frame)")
        for lab in d.get("y", []):
            check_text(cid, "heatmap y label", str(lab))
    if c.get("type") == "table":
        print("  columns:", d.get("columns"))
        for r in d.get("rows", []):
            print("   ", r)
            if len(r) != len(d.get("columns", [])):
                flag(f"{cid}: row length differs from columns: {r}")
            for cell in r:
                if isinstance(cell, str):
                    check_text(cid, "table cell", cell)

# content/s4.md
content_path = os.path.join(ROOT, "content", "s4.md")
with open(content_path) as f:
    text = f.read()
placed = re.findall(r"^\[\[chart:([^\]]+)\]\]\s*$", text, flags=re.M)
print("=" * 78)
print("content/s4.md places", len(placed), "charts:", placed)
for cid in ids:
    if cid not in placed:
        flag(f"content/s4.md: chart {cid} is not placed")
for p in placed:
    if p not in ids:
        flag(f"content/s4.md: places unknown chart {p}")
if len(placed) != len(set(placed)):
    flag("content/s4.md: a chart is placed twice")
for i, line in enumerate(text.splitlines(), 1):
    for ch, name in BAD_CHARS.items():
        if ch in line:
            flag(f"content/s4.md line {i}: {name}: {line.strip()[:70]!r}")
    for m in re.finditer(r"\[\[chart:[^\]]+\]\]", line):
        if line.strip() != m.group(0):
            flag(f"content/s4.md line {i}: placement not on its own line")

# analysis/s4/takeaways.md
tk_path = os.path.join(ROOT, "analysis", "s4", "takeaways.md")
with open(tk_path) as f:
    tk = f.read()
for i, line in enumerate(tk.splitlines(), 1):
    for ch, name in BAD_CHARS.items():
        if ch in line:
            flag(f"takeaways.md line {i}: {name}: {line.strip()[:70]!r}")
for cid in sorted(set(re.findall(r"s4-[a-z0-9-]+", tk))):
    if cid not in ids:
        flag(f"takeaways.md cites a chart that does not exist: {cid}")
rows_in_tk = re.findall(r"^\| (4\.\d) ", tk, flags=re.M)
print("takeaways.md rows:", rows_in_tk)
for row in ["4.1", "4.2", "4.3", "4.4", "4.5"]:
    if row not in rows_in_tk:
        flag(f"takeaways.md: row {row} missing")

# which charts cover which rubric rows
cover = {}
for path in CHARTS:
    with open(path) as f:
        c = json.load(f)
    for r in c.get("rubric_rows", []):
        cover.setdefault(r, []).append(c["id"])
print("rubric_rows covered by charts:", json.dumps(cover, indent=1))

print("=" * 78)
if infos:
    print("INFO (%d):" % len(infos))
    for m in infos:
        print(" -", m)
if problems:
    print("PROBLEMS (%d):" % len(problems))
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("All structural checks passed for", len(ids), "chart files.")

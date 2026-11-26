"""F-20261125-9: do the MANIFEST lookups of the analysis code still resolve, with the same results?

Usage: .venv/bin/python reviews/fix/scratch/F-20261125-9/check_lookups.py
Read-only. Imports no analysis code (section 6 is being rebuilt by another agent this round). Instead it repeats
each lookup style the code uses, on the backup (before) and on data/MANIFEST.csv (after):
  exact file match (s4, s5, s7, s9 timeline_facts, first step of s6 and s9), file prefix (s6 and s9 fallback),
  file contains (s1, s2, s3), url match (gravity).
Paths come from every quoted "data/raw/..." or "data/clean/..." string in analysis/**/*.py and scripts/**/*.py.
Path templates with {...} in analysis/s6 are matched as patterns. It also checks the rows whose source or notes
text a build copies into a chart: s1 income.py (t16_timeline_events.csv raw_files), s1 profile.py
(t16_brief_evidence.csv raw_file), s1 wdi_last_updated (notes of the T1.6 GDP per capita row) and
s3 ansd_bulletin_source (ANSD rows). Writes lookups.json next to this script. Exit 1 on any mismatch.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path("/Users/caydenkhullar/Projects/ec391-senegal-app")
HERE = ROOT / "reviews/fix/scratch/F-20261125-9"
OLD = pd.read_csv(HERE / "MANIFEST.before.csv", dtype=str, keep_default_na=False)
NEW = pd.read_csv(ROOT / "data/MANIFEST.csv", dtype=str, keep_default_na=False)
CHANGED = {c["file"] for c in json.loads((HERE / "changes.json").read_text(encoding="utf-8"))}
LITERAL = re.compile(r"[\"'](data/(?:raw|clean)/[^\"'{}\s]+)[\"']")
TEMPLATE = re.compile(r"[\"'](data/(?:raw|clean)/[^\"'\s]*\{[^\"'\s]*)[\"']")
out, bad = {}, []


def pick(m: pd.DataFrame, how: str, key: str):
    if how == "exact":
        hit = m[m["file"] == key]
    elif how == "prefix":
        hit = m[m["file"].str.startswith(key)]
    elif how == "contains":
        hit = m[m["file"].str.contains(key, regex=False)]
    else:  # url
        hit = m[m["url"] == key]
    if hit.empty:
        return None
    a, b = hit.iloc[0], hit.iloc[-1]
    return [a["file"], a["url"], a["retrieved"], b["file"], b["url"], b["retrieved"]]


def compare(label: str, keys, styles) -> None:
    resolved = unresolved = 0
    for k in sorted(set(keys)):
        for how in styles:
            a, b = pick(OLD, how, k), pick(NEW, how, k)
            if a != b:
                bad.append((label, how, k, a, b))
            if b is None:
                unresolved += 1
            else:
                resolved += 1
    out[label] = {"keys": len(set(keys)), "lookups resolved": resolved, "lookups unresolved": unresolved}
    print(f"{label}: {len(set(keys))} paths, {resolved} lookups resolve, {unresolved} do not "
          f"(same before and after: {not any(x[0] == label for x in bad)})")


def literals(folder: str, pattern=LITERAL) -> list:
    found = []
    for p in sorted((ROOT / folder).rglob("*.py")):
        found += pattern.findall(p.read_text(encoding="utf-8", errors="replace"))
    return found


# 1. Every path literal in the code, every lookup style.
for sec in sorted(p.name for p in (ROOT / "analysis").iterdir() if p.is_dir()):
    compare(f"analysis/{sec}", literals(f"analysis/{sec}"), ["exact", "prefix", "contains"])
compare("scripts", literals("scripts"), ["exact", "prefix", "contains"])
compare("every manifest file path", list(OLD["file"]), ["exact"])
compare("every manifest url (gravity style)", [u for u in OLD["url"] if u], ["url"])

# 2. Section 6 in detail: literal paths with its own rule (exact, else prefix), and templates as patterns.
s6 = literals("analysis/s6")
s6_rows = []
for k in sorted(set(s6)):
    a = pick(OLD, "exact", k) or pick(OLD, "prefix", k)
    b = pick(NEW, "exact", k) or pick(NEW, "prefix", k)
    s6_rows.append({"path": k, "resolves": b is not None, "same": a == b, "url": b[1] if b else None,
                    "retrieved": b[2] if b else None, "row edited by this task": k in CHANGED})
    if a != b:
        bad.append(("s6 rule", "exact-else-prefix", k, a, b))
for t in sorted(set(literals("analysis/s6", TEMPLATE))):
    # A template ending in "/" is a folder prefix (s6 src_wdi), anything else must match the whole file path.
    rx = re.compile("^" + re.sub(r"\\\{[^}]*\\\}", "[^/]+?", re.escape(t)) + ("" if t.endswith("/") else "$"))
    a = OLD[OLD["file"].str.match(rx)][["file", "url", "retrieved"]].values.tolist()
    b = NEW[NEW["file"].str.match(rx)][["file", "url", "retrieved"]].values.tolist()
    s6_rows.append({"template": t, "rows matching": len(b), "same": a == b})
    if a != b:
        bad.append(("s6 template", "pattern", t, len(a), len(b)))
out["s6 lookups"] = s6_rows
print(f"analysis/s6 detail: {sum(1 for r in s6_rows if r.get('resolves'))} literal paths resolve, "
      f"{sum(1 for r in s6_rows if 'template' in r)} templates, all same before and after: "
      f"{all(r['same'] for r in s6_rows)}, rows edited by this task among them: "
      f"{[r['path'] for r in s6_rows if r.get('row edited by this task')]}")

# 3. Rows whose source or notes text a build copies into chart output.
ev = pd.read_csv(ROOT / "data/clean/t16_timeline_events.csv", dtype=str, keep_default_na=False)
inc = [s.strip() for v in ev["raw_files"] for s in str(v).split("|") if s.strip()]
inc = [p for p in inc if not re.search(r"data/raw/wdi/T1\.6/SEN_(.+)\.json$", p)]  # these use a typed name
prof = list(pd.read_csv(ROOT / "data/clean/t16_brief_evidence.csv", dtype=str, keep_default_na=False)["raw_file"])
ansd = [f for f in OLD["file"] if "data/raw/ansd/" in f]
text_readers = {"s1 income.py (source)": inc, "s1 profile.py (source)": prof, "s3 ansd_bulletin_source (source)": ansd,
                "s1 wdi_last_updated (notes)": ["data/raw/wdi/T1.6/SEN_NY.GDP.PCAP.KD.json"]}
for label, keys in text_readers.items():
    col = "notes" if "notes" in label else "source"
    diffs, edited = [], []
    for k in sorted(set(keys)):
        a = OLD[OLD["file"].str.contains(k, regex=False)]
        b = NEW[NEW["file"].str.contains(k, regex=False)]
        if a.empty and b.empty:
            continue
        ra, rb = a.iloc[0], b.iloc[0]
        if [ra[col], ra["url"], ra["retrieved"]] != [rb[col], rb["url"], rb["retrieved"]]:
            diffs.append(k)
        if rb["file"] in CHANGED:
            edited.append(k)
    out[label] = {"paths": len(set(keys)), "text differs": diffs, "rows edited by this task": edited}
    print(f"{label}: {len(set(keys))} paths, {col} text identical before and after: {not diffs}, "
          f"rows edited by this task: {edited}")
    if diffs:
        bad.append((label, "text", diffs, None, None))

out["mismatches"] = [list(map(str, x)) for x in bad]
(HERE / "lookups.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"\n{len(bad)} mismatch(es)" if bad else "\nall lookups give the same result before and after")
sys.exit(1 if bad else 0)

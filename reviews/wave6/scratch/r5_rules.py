"""r5_rules: cross-cutting rule checks. G1.3 (every % of GDP on WDI GDP, D2 exceptions footnoted), G1.4 (2025 FDI marked preliminary),
rank metadata (1 = best stated, N present). Read-only. Run: .venv/bin/python -I reviews/wave6/scratch/r5_rules.py"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r5_lib import Log  # noqa: E402

L = Log("rules")
CH = {os.path.basename(f)[:-5]: json.load(open(f)) for f in sorted(glob.glob(os.path.join(os.getcwd(), "charts", "*.json")))}
gdp_charts = {}
for cid, c in CH.items():
    blob = " ".join(str(c.get(k, "")) for k in ("title", "subtitle", "y_label", "units"))
    if re.search(r"(% of GDP|percent of GDP|share of GDP|% GDP)", blob, flags=re.I):
        srcs = " ".join((s.get("name", "") + " " + s.get("url", "")) for s in c.get("sources", []))
        wdi_gdp = bool(re.search(r"NY\.GDP\.MKTP|WDI|World Bank World Development Indicators|api\.worldbank\.org/v2/(en/)?(country/[^/]*/)?indicator", srcs))
        exception = bool(re.search(r"exception", str(c.get("note", "")), flags=re.I))
        gdp_charts[cid] = (wdi_gdp, exception, [s.get("name", "")[:60] for s in c.get("sources", [])])
ok = {k: v for k, v in gdp_charts.items() if v[0] or v[1]}
bad = {k: v for k, v in gdp_charts.items() if not (v[0] or v[1])}
L.add("G1.3 / every chart whose axis or units are '% of GDP' cites WDI (GDP basis) or states the D2 exception in its note", f"{len(gdp_charts)} charts",
      f"WDI-based: {sorted(k for k, v in gdp_charts.items() if v[0] and not v[1])}; D2 exception stated: {sorted(k for k, v in gdp_charts.items() if v[1])}; neither: {sorted(bad)}",
      "charts/*.json", not bad, "s6 shares recomputed on WDI GDP in block s6; s9 exceptions are D2 (IMF/WB/BCEAO own ratios, footnoted)")
for cid in sorted(k for k, v in gdp_charts.items() if v[1]):
    note = CH[cid].get("note", "")
    L.add(f"D2 / {cid} footnotes its non-WDI GDP basis", "footnote", re.search(r"[^.]*exception[^.]*\.", note, flags=re.I).group(0)[:200], f"charts/{cid}.json", cid.startswith("s9-"),
          "D2 allows the exception for section 9 debt and current account ratios" if cid.startswith("s9-") else "exception outside section 9")
ww = CH["s9-what-to-watch"]
ww_gdp = [r[1] for r in ww["data"]["rows"] if "of GDP" in str(r[1])]
ww_foot = bool(re.search(r"own GDP|exception|WDI GDP", ww.get("note", "")))
L.add("G3.4 (D2 widened) / s9-what-to-watch shows IMF and World Bank % of GDP readings; G3.4 asks for the source-GDP footnote on every section 9 chart", f"{len(ww_gdp)} rows with % of GDP",
      f"note states the GDP basis: {ww_foot} (only the BCEAO primary-income ratio says its GDP: 'divided by BCEAO's nominal GDP')", "charts/s9-what-to-watch.json", "flag" if not ww_foot else True,
      "Wording/rule gap, not a wrong number: the debt (127.7%), current account (-1.2%, -5.5%) and revenue (20.3%) readings are IMF/World Bank ratios on their own GDP, as their source charts footnote")
# G1.4: 2025 FDI preliminary
pre = {}
for cid, c in CH.items():
    if not cid.startswith("s6-"):
        continue
    xs = set()
    for s in c.get("data", {}).get("series", []):
        xs |= {str(x) for x in s.get("x", [])}
    if "2025" in xs:
        blob = json.dumps(c, ensure_ascii=False)
        pre[cid] = ("preliminary" in blob.lower(), c.get("preliminary_x"), "2025" in str(c.get("title", "")) and "prelim" in str(c.get("title", "")).lower() + str(c.get("subtitle", "")).lower())
flows = {k: v for k, v in pre.items() if k != "s6-greenfield-ma"}
L.add("G1.4 / s6 FDI flow and stock charts with 2025 points say 'preliminary' and set preliminary_x (lighter 2025 style)", f"{len(flows)} charts", flows, "charts/s6-*.json",
      all(v[0] and v[1] == [2025] for v in flows.values()),
      "s6-greenfield-ma (announced projects and net M&A deals, not balance of payments FDI) is outside G1.4; s6-rank-table shows the 2025 row only next to final-data rows")
# ranks: every rank block states N and 1 = best direction in its index text
rk = {cid: c["rank"] for cid, c in CH.items() if c.get("rank")}
def says_direction(c):
    blob = " ".join(str(c.get(k, "")) for k in ("takeaway", "note", "subtitle")) + " " + str(c["rank"].get("index", ""))
    return bool(re.search(r"\b1 (=|is|means) ", blob))


missing = [cid for cid, r in rk.items() if (r.get("global") is not None and not r.get("global_n")) or (r.get("regional") is not None and not r.get("regional_n")) or not says_direction(CH[cid])]
L.add("Ranks / every chart rank block has N for each rank it gives, and the chart says what 1 means (rank label, takeaway, note or subtitle)", f"{len(rk)} rank blocks", missing or "all have N and state the direction",
      "charts/*.json", not missing, "rank values, N and region re-derived in each section block (SSA from regions.csv with keep_default_na=False, aggregates excluded)")
L.dump()

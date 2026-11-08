"""T1.5: non-tariff measures (UNCTAD TRAINS data as published on WITS) for SEN, CIV, GHA.

Inputs (data/raw/wits_ntm/, public WITS pages saved 2026-11-07):
  wits_ntm_dataavailability.html   NTM inventory year and counts by NTM chapter (A, B, C, ...), all countries
  wits_ntm_summary_<ISO3>.html     coverage and frequency ratios, top ten measures, measures by sector
Output:
  data/clean/policy_ntm.csv (long): iso3, ntm_year, table, ntm_code, label, metric, value, unit, ...

WITS has no NTM page for Mali (it returns an error), so MLI is absent.
Usage: python3 -I scripts/t15_policy/clean_ntm.py <repo_root>
"""
import re
import sys
from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw/wits_ntm"
RET = "2026-11-07"
# Chapter labels exactly as in the legend of the WITS NTM data availability page (saved raw file)
CHAPTERS = {"A": "Sanitary and phytosanitary measures", "B": "Technical barriers to trade",
            "C": "Pre-shipment inspection and other formalities", "D": "Price control measures",
            "E": "Licences, quotas, prohibitions and other quantity control measures",
            "F": "Charges, taxes and other para-tariff measures", "G": "Finance measures",
            "H": "Anti-competitive measures", "I": "Trade-related investment measures",
            "J": "Distribution restrictions", "L": "Subsidies (excluding export subsidies under P700)",
            "O": "Rules of origin", "P": "Export related measures"}
URL_SUM = "https://wits.worldbank.org/tariff/non-tariff-measures/en/country/{}"
URL_AV = "https://wits.worldbank.org/tariff/non-tariff-measures/en/ntm-dataavailability"


def tables(path):
    s = BeautifulSoup(open(path, encoding="utf-8", errors="ignore").read(), "lxml")
    return s, [[[c.get_text(" ", strip=True) for c in tr.find_all(["th", "td"])] for tr in t.find_all("tr")]
               for t in s.find_all("table")]


def pct(x):
    return float(x.replace("%", "").replace(",", "")) if x not in ("", None) else None


def num(x):
    return float(x.replace(",", "")) if x not in ("", None) else None


def main():
    rows = []
    # 1. availability: year and counts by chapter
    _, T = tables(RAW / "wits_ntm_dataavailability.html")
    years = {}
    for t in T:
        for r in t:
            if len(r) > 3 and re.fullmatch(r"[A-Z]{3}", r[1] or "") and r[1] in ("SEN", "CIV", "GHA"):
                years[r[1]] = int(r[2])
                for cell in r[3:]:
                    m = re.fullmatch(r"([A-P]) \((\d+)\)", cell)
                    if m:
                        rows.append({"iso3": r[1], "ntm_year": int(r[2]), "table": "counts_by_chapter",
                                     "ntm_code": m.group(1), "label": CHAPTERS.get(m.group(1), ""),
                                     "metric": "ntm_count", "value": int(m.group(2)),
                                     "unit": "count as listed on the WITS NTM data availability page",
                                     "source_url": URL_AV})
    # 2. summary pages
    for iso in ("SEN", "CIV", "GHA"):
        s, T = tables(RAW / f"wits_ntm_summary_{iso}.html")
        txt = " ".join(s.get_text(" ", strip=True).split())
        m = re.search(r"Importations of [^.]*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", txt)
        e = re.search(r"Exports of [^.]*? have a coverage ratio of ([\d.]+)% and a frequency ratio of ([\d.]+)%", txt)
        for flow, mm in (("imports", m), ("exports", e)):
            if mm:
                for metric, v in (("coverage_ratio", mm.group(1)), ("frequency_ratio", mm.group(2))):
                    rows.append({"iso3": iso, "ntm_year": years.get(iso), "table": f"summary_{flow}", "ntm_code": "ALL",
                                 "label": f"all products, {flow}", "metric": metric, "value": float(v),
                                 "unit": "percent", "source_url": URL_SUM.format(iso)})
        for t in T:
            head = t[0] if t else []
            kind = "top10_import_measures" if head and head[0] == "Measure" else (
                "import_measures_by_sector" if head and head[0] == "Sector" else None)
            if not kind:
                continue
            for r in t[1:]:
                code = re.search(r"\(([A-P]\d{2,3})\)\s*$", r[0])
                base = {"iso3": iso, "ntm_year": years.get(iso), "table": kind,
                        "ntm_code": code.group(1) if code else "", "label": r[0], "source_url": URL_SUM.format(iso)}
                vals = [("coverage_ratio", pct(r[1]), "percent of import value"),
                        ("frequency_ratio", pct(r[2]), "percent of product lines"),
                        ("affected_products", num(r[3]), "count of HS6 products"),
                        ("affected_trade", num(r[4]), "value of affected imports as published by WITS (appears to be thousand US$)")]
                if kind == "import_measures_by_sector" and len(r) > 5 and r[5]:
                    vals.append(("affected_duty_free_imports", num(r[5]), "as published by WITS"))
                for metric, v, unit in vals:
                    rows.append({**base, "metric": metric, "value": v, "unit": unit})
    out = pd.DataFrame(rows)
    out["source"] = "UNCTAD TRAINS NTM data via World Bank WITS NTM module (public pages)"
    out["retrieved"] = RET
    out["note"] = ("Latest NTM inventory year shown on WITS: SEN 2012, CIV 2012, GHA 2014. These are old snapshots. "
                   "WITS has no NTM page for MLI.")
    out.to_csv(ROOT / "data/clean/policy_ntm.csv", index=False)
    print(len(out), "rows; years:", years)
    print(out[out.table == "counts_by_chapter"].pivot_table(index="ntm_code", columns="iso3", values="value").to_string())


if __name__ == "__main__":
    main()

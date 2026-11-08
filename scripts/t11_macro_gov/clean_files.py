#!/usr/bin/env python3
"""T1.1: tidy the bulk files (PWT 11.0, UNDP HDR 2025, TI CPI 2025) and cross-check WGI.

Run:  python3 -I scripts/t11_macro_gov/clean_files.py
Writes data/clean/macro_pwt.csv, macro_hdi.csv, gov_cpi.csv (long format) and prints:
  - WGI bulk workbook vs API values (every economy, year, dimension)
  - TI "CPI Historical" sheet vs "CPI Timeseries 2012 - 2025" sheet
"""
import os
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import clean_worldbank as cw  # noqa: E402  (shared helpers: META, name_of, write)
import xlsx_strict  # noqa: E402

RAW = cw.RAW

PWT_VARS = {
    "rgdpe": ("Expenditure-side real GDP at chained PPPs", "million 2021 US$ (chained PPPs)"),
    "rgdpo": ("Output-side real GDP at chained PPPs", "million 2021 US$ (chained PPPs)"),
    "rgdpna": ("Real GDP at constant 2021 national prices", "million 2021 US$ (constant national prices)"),
    "cgdpo": ("Output-side real GDP at current PPPs", "million 2021 US$ (current PPPs)"),
    "pop": ("Population", "million people"),
    "emp": ("Number of persons engaged", "million people"),
    "hc": ("Human capital index, based on years of schooling and returns to education", "index"),
    "cn": ("Capital stock at current PPPs", "million 2021 US$ (current PPPs)"),
    "rnna": ("Capital stock at constant 2021 national prices", "million 2021 US$ (constant national prices)"),
}
PWT_SOURCE = "Penn World Table 11.0, released 2025-10-07 (ggdc.net/pwt)"

HDR_VARS = {
    "hdi": ("Human Development Index (value)", "index 0-1"),
    "le": ("Life Expectancy at Birth (years)", "years"),
    "eys": ("Expected Years of Schooling (years)", "years"),
    "mys": ("Mean Years of Schooling (years)", "years"),
    "gnipc": ("Gross National Income Per Capita (2021 PPP$)", "2021 PPP $ per person"),
    "ihdi": ("Inequality-adjusted Human Development Index (value)", "index 0-1"),
}
HDR_SOURCE = "UNDP HDR 2025 composite indices time series (hdr.undp.org)"

# Codes in source files that differ from World Bank codes
CODE_FIX = {"KSV": "XKX", "ROM": "ROU", "ZAR": "COD", "TMP": "TLS"}


def iso_fix(code):
    return CODE_FIX.get(code, code)


def pwt():
    df = pd.read_excel(os.path.join(RAW, "pwt", "pwt110.xlsx"), sheet_name="Data")
    df = df[df.year >= 1960]
    rows = []
    unmatched = set()
    for _, r in df.iterrows():
        iso3 = iso_fix(r.countrycode)
        if iso3 not in cw.META and iso3 not in cw.EXTRA_NAMES:
            unmatched.add((iso3, r.country))
        name = cw.name_of(iso3, r.country)
        for v, (lab, unit) in PWT_VARS.items():
            if pd.notna(r[v]):
                rows.append([iso3, name, int(r.year), f"PWT.{v}", lab, float(r[v]), unit, PWT_SOURCE])
        # Capital per worker, the input for the K/L (Heckscher-Ohlin) comparison
        if pd.notna(r.cn) and pd.notna(r.emp) and r.emp > 0:
            rows.append([iso3, name, int(r.year), "PWT.cn_per_emp",
                         "Capital stock per person engaged, current PPPs (cn / emp)",
                         float(r.cn) / float(r.emp), "2021 US$ per person engaged (current PPPs)",
                         PWT_SOURCE + ", ratio computed in T1.1 clean step"])
        if pd.notna(r.rnna) and pd.notna(r.emp) and r.emp > 0:
            rows.append([iso3, name, int(r.year), "PWT.rnna_per_emp",
                         "Capital stock per person engaged, constant 2021 national prices (rnna / emp)",
                         float(r.rnna) / float(r.emp),
                         "2021 US$ per person engaged (constant national prices)",
                         PWT_SOURCE + ", ratio computed in T1.1 clean step"])
    print("PWT codes not in WB metadata:", sorted(unmatched))
    cw.write("macro_pwt.csv", rows)


def hdi():
    df = pd.read_csv(os.path.join(RAW, "undp_hdr", "HDR25_Composite_indices_complete_time_series.csv"),
                     encoding="latin-1")
    n_ranked = int(df["hdi_rank_2023"].notna().sum())
    rows = []
    unmatched = set()
    for _, r in df.iterrows():
        code = r.iso3
        is_agg = code.startswith("ZZ")
        iso3 = code if is_agg else iso_fix(code)
        if not is_agg and iso3 not in cw.META:
            unmatched.add((iso3, r.country))
        name = f"{r.country} (UNDP aggregate)" if is_agg else cw.name_of(iso3, r.country)
        for v, (lab, unit) in HDR_VARS.items():
            for y in range(1990, 2024):
                col = f"{v}_{y}"
                if col in df.columns and pd.notna(r[col]):
                    rows.append([iso3, name, y, f"HDR.{v}", lab, float(r[col]), unit, HDR_SOURCE])
        if pd.notna(r["hdi_rank_2023"]):
            rows.append([iso3, name, 2023, "HDR.hdi_rank", "HDI Rank", float(r["hdi_rank_2023"]),
                         f"rank (1 = highest HDI), of {n_ranked} ranked countries", HDR_SOURCE])
    print("HDR country codes not in WB metadata:", sorted(unmatched))
    cw.write("macro_hdi.csv", rows)


def cpi():
    wb = xlsx_strict.read_workbook(os.path.join(RAW, "ti_cpi", "CPI2025_Results.xlsx"))
    hist = wb["CPI Historical"]
    hdr = hist[3]
    idx = {h: i for i, h in enumerate(hdr) if h}
    fields = [("CPI score", "TI.CPI.SCORE", "CPI score", "score 0-100 (0 = highly corrupt, 100 = very clean)"),
              ("Rank", "TI.CPI.RANK", "CPI rank", "rank (1 = least corrupt), number ranked varies by year"),
              ("Standard error", "TI.CPI.SE", "CPI standard error", "score points"),
              ("Number of sources", "TI.CPI.NSOURCES", "Number of data sources used", "count"),
              ("Lower CI", "TI.CPI.CI_LOWER", "CPI lower bound of 90% confidence interval", "score 0-100"),
              ("Upper CI", "TI.CPI.CI_UPPER", "CPI upper bound of 90% confidence interval", "score 0-100")]
    src = "Transparency International CPI 2025 results file, sheet CPI Historical (CC BY-ND 4.0)"
    rows = []
    unmatched = set()
    for r in hist[4:]:
        if not r or len(r) < 6 or not r[idx["ISO3"]]:
            continue
        iso3 = iso_fix(str(r[idx["ISO3"]]).strip())
        if iso3 not in cw.META and iso3 not in cw.EXTRA_NAMES:
            unmatched.add((iso3, r[idx["Country / Territory"]]))
        year = int(r[idx["Year"]])
        name = cw.name_of(iso3, r[idx["Country / Territory"]])
        for col, code, lab, unit in fields:
            i = idx[col]
            v = r[i] if i < len(r) else None
            if v is not None and v != "":
                rows.append([iso3, name, year, code, lab, float(v), unit, src])
    print("TI codes not in WB metadata:", sorted(unmatched))
    df = cw.write("gov_cpi.csv", rows)

    # Cross-check against the time-series sheet (scores 2012-2025, ranks 2017-2025)
    ts = wb["CPI Timeseries 2012 - 2025"]
    th = ts[3]
    tidx = {h: i for i, h in enumerate(th) if h}
    look = df.set_index(["iso3", "year", "indicator_code"])["value"].to_dict()
    n = bad = 0
    examples = []
    for r in ts[4:]:
        if not r or not r[1]:
            continue
        iso3 = iso_fix(str(r[1]).strip())
        for h, i in tidx.items():
            hl = h.lower()
            if i >= len(r) or r[i] is None:
                continue
            if hl.startswith("cpi score"):
                code = "TI.CPI.SCORE"
            elif hl.startswith("rank"):
                code = "TI.CPI.RANK"
            else:
                continue
            y = int(h.split()[-1])
            n += 1
            got = look.get((iso3, y, code))
            if got is None or abs(got - float(r[i])) > 1e-9:
                bad += 1
                if len(examples) < 8:
                    examples.append((iso3, y, code, r[i], got))
    print(f"CPI cross-check, Timeseries sheet vs Historical sheet: {n} values, {bad} mismatches {examples}")


def wgi_bulk_check():
    api = pd.read_csv(os.path.join(cw.CLEAN, "gov_wgi.csv"))
    look = api.set_index(["iso3", "year", "indicator_code"])["value"].to_dict()
    path = os.path.join(RAW, "wgi", "wgidataset_with_sourcedata-2026.xlsx")
    n = bad = missing = 0
    examples = []
    for dim in ["va", "pv", "ge", "rq", "rl", "cc"]:
        b = pd.read_excel(path, sheet_name=dim, usecols=range(16))
        for _, r in b.iterrows():
            for col, suf in [("Governance estimate (approx. -2.5 to +2.5)", "EST"),
                             ("Governance score (0-100)", "SC")]:
                v = r[col]
                if v in ("..", None) or pd.isna(v):
                    continue
                code = f"GOV_WGI_{dim.upper()}.{suf}"
                got = look.get((r["Economy (code)"], int(r["Year"]), code))
                n += 1
                if got is None:
                    missing += 1
                    if len(examples) < 8:
                        examples.append((r["Economy (code)"], int(r["Year"]), code, v, None))
                elif abs(got - float(v)) > 1e-6 * max(1.0, abs(float(v))):
                    bad += 1
                    if len(examples) < 8:
                        examples.append((r["Economy (code)"], int(r["Year"]), code, v, got))
    print(f"WGI cross-check, bulk workbook vs API: {n} values, {bad} mismatches, "
          f"{missing} in bulk file but not in API pull {examples}")


def main():
    pwt()
    hdi()
    cpi()
    wgi_bulk_check()


if __name__ == "__main__":
    main()

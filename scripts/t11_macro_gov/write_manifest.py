#!/usr/bin/env python3
"""T1.1: write data/manifest/T1.1.csv (header: file,source,url,retrieved,rows,notes).

Run last:  python3 -I scripts/t11_macro_gov/write_manifest.py
One row per raw file (from each folder's download_log.csv) and one row per clean file.
"""
import csv
import datetime
import os

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(REPO, "data", "manifest", "T1.1.csv")
TODAY = datetime.date.today().isoformat()

RAW_SOURCES = {
    "wdi": "World Bank WDI (API source 2)",
    "wgi": "World Bank Worldwide Governance Indicators (API source 3 and bulk file)",
    "lpi": "World Bank Logistics Performance Index (API source 66)",
    "doing_business": "World Bank Doing Business, legacy (API source 1)",
    "wdi_archive": "World Bank WDI Database Archives (API source 57)",
    "pwt": "Penn World Table 11.0 (GGDC, University of Groningen)",
    "undp_hdr": "UNDP Human Development Report 2025",
    "ti_cpi": "Transparency International Corruption Perceptions Index 2025",
}

CLEAN = {
    # file: (script, raw folders, note)
    "regions.csv": ("clean_worldbank.py", "data/raw/wdi/country_metadata.json",
                    "Every WB economy with its WB region, income group and capital coordinates, plus WB aggregates "
                    "(is_aggregate=1) and 10 non-WB entities found in index coverage. 48 economies in Sub-Saharan Africa"),
    "macro_gdp.csv": ("clean_worldbank.py", "data/raw/wdi/", "GDP current US$ and PPP, per capita, real growth, "
                      "constant 2015 US$. All economies plus SSF and WLD, 2000-2025"),
    "macro_poverty.csv": ("clean_worldbank.py", "data/raw/wdi/ and data/raw/wdi_archive/",
                          "SI.POV.DDAY is now $3.00/day (2021 PPP). The $2.15/day (2017 PPP) line is kept as "
                          "SI.POV.DDAY_ARCHIVE_202504 from the WDI archive. Survey years only. SEN latest 2021. "
                          "Survey break: 2018 and 2021 use EHCVM, earlier years other surveys"),
    "macro_trade.csv": ("clean_worldbank.py", "data/raw/wdi/", "Openness, exports and imports % GDP and US$, BoP "
                        "goods and services, net trade, WTO merchandise totals, current account. SEN BoP series end 2023"),
    "macro_fdi.csv": ("clean_worldbank.py", "data/raw/wdi/", "FDI net inflows and outflows, US$ and % GDP, 2000-2025. "
                      "SEN 2025 inflow is 36.6m US$ (0.1% of GDP) after 3.3bn in 2024: check against IMF and UNCTAD"),
    "macro_resources.csv": ("clean_worldbank.py", "data/raw/wdi/", "Total, oil, gas, coal, mineral and forest rents % "
                            "GDP. All series end 2021, before Senegal's oil and gas start"),
    "macro_social.csv": ("clean_worldbank.py", "data/raw/wdi/", "Life expectancy, adult literacy (sparse), school "
                         "enrollment, population, labor force"),
    "macro_prices.csv": ("clean_worldbank.py", "data/raw/wdi/", "CPI inflation, official exchange rate (LCU per US$), "
                         "REER (no data for SEN or MLI)"),
    "macro_longrun.csv": ("clean_worldbank.py", "data/raw/wdi/", "8 WDI series from 1960 for the countries in "
                          "config/peers.json plus SSF and WLD, for the development timeline"),
    "gov_wgi.csv": ("clean_worldbank.py", "data/raw/wgi/", "WGI 2026, six dimensions, estimate and 0-100 score, "
                    "1996-2025, 216 economies and territories (208-215 per dimension in 2025). No percentile rank "
                    "is published any more: the score is not a percentile"),
    "gov_wgi_uncertainty.csv": ("clean_worldbank.py", "data/raw/wgi/", "WGI standard errors, 90% bounds of the score "
                                "and number of sources, same coverage as gov_wgi.csv"),
    "gov_lpi.csv": ("clean_worldbank.py", "data/raw/lpi/", "LPI scores and ranks, editions 2007-2023, from the LPI "
                    "source. SEN and CIV are not in LPI 2023: SEN latest is 2018"),
    "gov_bready.csv": ("clean_worldbank.py", "data/raw/wdi/IC.BRE.*", "B-READY 2025, 3 pillar and 10 topic scores plus "
                       "3 international trade pillars, 100 economies incl. SEN CIV GHA MLI. No official overall rank"),
    "gov_doing_business.csv": ("clean_worldbank.py", "data/raw/doing_business/", "Legacy Doing Business rank (DB2020 = "
                               "data year 2019, 190 economies) and score (DB17-20 method). Discontinued 2021 after data "
                               "irregularities in DB2018 and DB2020"),
    "macro_pwt.csv": ("clean_files.py", "data/raw/pwt/pwt110.xlsx", "PWT 11.0, 1960-2023, 185 countries: real GDP, "
                      "population, employment, human capital, capital stock, and capital per worker (cn/emp, rnna/emp)"),
    "macro_hdi.csv": ("clean_files.py", "data/raw/undp_hdr/", "HDR 2025: HDI, life expectancy, expected and mean years "
                      "of schooling, GNI per capita, IHDI, 1990-2023, plus 2023 HDI rank. Includes 11 UNDP aggregates"),
    "gov_cpi.csv": ("clean_files.py", "data/raw/ti_cpi/CPI2025_Results.xlsx", "TI CPI 2012-2025 score, rank, standard "
                    "error, sources, 90% interval. Only 2012 onward is comparable. CC BY-ND 4.0"),
}


def main():
    out = []
    for folder, source in RAW_SOURCES.items():
        log = os.path.join(REPO, "data", "raw", folder, "download_log.csv")
        with open(log, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                notes = [r["data_source"]]
                if r["last_updated"]:
                    notes.append(f"source last updated {r['last_updated']}")
                notes.append(f"sha256 of download {r['sha256'][:16]}")
                if r["check"]:
                    notes.append(r["check"].replace("; ", ". "))
                out.append({"file": r["file"], "source": source, "url": r["url"], "retrieved": r["retrieved"],
                            "rows": r["rows"], "notes": ". ".join(n.rstrip(".") for n in notes if n)})
    for name, (script, raw, note) in CLEAN.items():
        path = os.path.join(REPO, "data", "clean", name)
        df = pd.read_csv(path, low_memory=False)
        extra = ""
        if "year" in df.columns:
            extra = (f". {df.indicator_code.nunique()} indicators, {df.iso3.nunique()} codes, "
                     f"years {df.year.min()}-{df.year.max()}")
        out.append({"file": f"data/clean/{name}", "source": "T1.1 clean step (derived)",
                    "url": f"scripts/t11_macro_gov/{script} from {raw}", "retrieved": TODAY,
                    "rows": len(df), "notes": note + extra})
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["file", "source", "url", "retrieved", "rows", "notes"])
        w.writeheader()
        w.writerows(out)
    print(f"wrote data/manifest/T1.1.csv: {len(out)} rows")


if __name__ == "__main__":
    main()

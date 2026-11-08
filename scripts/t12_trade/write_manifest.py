#!/usr/bin/env python3
"""T1.2: write data/manifest/T1.2.csv (file,source,url,retrieved,rows,notes). Row counts are computed, not typed.

Usage: python3 -I write_manifest.py REPO_ROOT INTERDIR SHA256_OF_BACI_ZIP
"""
import csv
import glob
import json
import os
import sys

import pandas as pd

ROOT, INTER, SHA = sys.argv[1], sys.argv[2], sys.argv[3]
os.chdir(ROOT)
DAY = "2026-11-07"
BACI_URL = "https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip"
LIC = "License Etalab Open Licence 2.0. Cite Gaulier and Zignago (2010) BACI: International Trade Database at the Product-Level. The 1994-2007 Version. CEPII Working Paper 2010-23."
rows = []


def add(file, source, url, rows_, notes):
    rows.append(dict(file=file, source=source, url=url, retrieved=DAY, rows=rows_, notes=notes))


def nrows(path):
    if path.endswith(".parquet"):
        return len(pd.read_parquet(path))
    if path.endswith(".csv"):
        return len(pd.read_csv(path, dtype=str, keep_default_na=False))
    return ""


baci_rows = sum(json.load(open(p))["rows"] for p in glob.glob(os.path.join(INTER, "stats_*.json")))
add("data/raw/baci/BACI_HS02_V202601.zip", "CEPII BACI HS02 version 202601 (released 2026-01-22)", BACI_URL, baci_rows,
    f"2052524848 bytes. SHA-256 {SHA}. 23 yearly CSVs 2002-2024 plus country codes, product codes and readme. "
    "Columns t year, i exporter, j importer, k HS6 (HS 2002), v value in thousand current USD, q quantity in metric tons. "
    f"Rows = data rows across all years. Direct download, no sign-up. Git-ignored because of size. {LIC}")
add("data/raw/baci/country_codes_V202601.csv", "CEPII BACI HS02 V202601 (file inside the zip)", BACI_URL,
    nrows("data/raw/baci/country_codes_V202601.csv"),
    "Copied unchanged from the zip. 4 names are double-encoded in the source (Côte d'Ivoire, Curaçao, Saint Barthélemy, Türkiye). Repaired in clean files only.")
add("data/raw/baci/product_codes_HS02_V202601.csv", "CEPII BACI HS02 V202601 (file inside the zip)", BACI_URL,
    nrows("data/raw/baci/product_codes_HS02_V202601.csv"), "HS 2002 6-digit codes and descriptions. Copied unchanged from the zip.")
add("data/raw/baci/Readme.txt", "CEPII BACI HS02 V202601 (file inside the zip)", BACI_URL, "",
    "Version 202601, release date 2026 01 22. States values in thousand USD and quantities in metric tons, and the reference paper.")
add("data/raw/baci/cepii_baci_page_2026-11-07.html", "CEPII BACI web page",
    "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37", "",
    "Saved for the record: license Etalab 2.0, reference paper Gaulier and Zignago (2010), HS02 coverage 2002-2024, CIF costs removed from import values.")

wdi = {"BX.GSR.MRCH.CD": "Goods exports (BoP, current US$)", "BM.GSR.MRCH.CD": "Goods imports (BoP, current US$)",
       "TX.VAL.MRCH.CD.WT": "Merchandise exports (current US$), WTO-based", "TM.VAL.MRCH.CD.WT": "Merchandise imports (current US$), WTO-based"}
for code, label in wdi.items():
    f = f"data/raw/worldbank/T1.2_wdi_{code}_2002-2025.json"
    js = json.load(open(f))
    add(f, f"World Bank WDI API: {label}",
        f"https://api.worldbank.org/v2/country/all/indicator/{code}?format=json&per_page=20000&date=2002:2025",
        len(js[1]), f"All economies and aggregates 2002-2025. WDI last updated {js[0].get('lastupdated')}. Used for the BACI sanity check.")
js = json.load(open("data/raw/worldbank/T1.2_wb_country_metadata.json"))
add("data/raw/worldbank/T1.2_wb_country_metadata.json", "World Bank API country list (capital city, latitude, longitude)",
    "https://api.worldbank.org/v2/country?format=json&per_page=400", len(js[1]),
    "Source of partner capitals and coordinates. Some points are not at the capital (see trade_partner_capitals.csv coord_check).")

for f in sorted(glob.glob("data/raw/comtrade/T1.2_comtrade_preview_SEN_*.json")):
    d = json.load(open(f))
    rec = d["data"][0]
    stem = os.path.basename(f)
    year = rec["period"]
    if "by_partner" in stem:
        fl = "M" if stem.endswith("_M.json") else "X"
        url = f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period={year}&flowCode={fl}&cmdCode=TOTAL&includeDesc=true"
        what = f"Senegal-reported {'imports' if fl == 'M' else 'exports'} by partner, total of all goods"
    elif "AG2" in stem:
        url = f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period={year}&partnerCode=0&flowCode=X,M&cmdCode=AG2&includeDesc=true"
        what = "Senegal-reported exports and imports by HS 2-digit chapter, partner World"
    elif "2709-2711" in stem:
        url = f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period={year}&partnerCode=0&flowCode=X&cmdCode=2709,2710,2711&includeDesc=true"
        what = "Senegal-reported exports of HS 2709, 2710, 2711, partner World"
    else:
        url = f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=686&period={year}&partnerCode=0&flowCode=X,M&cmdCode=TOTAL&includeDesc=true"
        what = "Senegal-reported total exports and imports, partner World"
    add(f, "UN Comtrade keyless public preview endpoint", url, d["count"],
        f"{what}, {year}, US dollars (exports FOB, imports CIF), classification {rec['classificationCode']}. No API key used. Preview allows one period per call.")
add("data/raw/comtrade/T1.2_comtrade_reference_H2.json", "UN Comtrade HS 2002 classification reference",
    "https://comtradeapi.un.org/files/v1/app/reference/H2.json", len(json.load(open("data/raw/comtrade/T1.2_comtrade_reference_H2.json"))["results"]),
    "Chapter, heading and subheading names in HS 2002. Used for names in config/product_groups.csv.")
add("data/raw/wits/T1.2_wits_ProductMetadataforSector.xlsx", "WITS product metadata: HS 1988/92 Sector groups",
    "https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSector.xlsx",
    len(pd.read_excel("data/raw/wits/T1.2_wits_ProductMetadataforSector.xlsx")),
    "16 WITS sector groups with their HS chapters (for example Animal 01-05, Fuels 27). Used for wits_sector in config/product_groups.csv.")
add("data/raw/wits/T1.2_wits_ProductMetadataforSITCRev2.xlsx", "WITS product metadata: SITC Rev. 2 groups",
    "https://wits.worldbank.org/data/public/CountryProfile-ProductMetadataforSITCRev2.xlsx",
    len(pd.read_excel("data/raw/wits/T1.2_wits_ProductMetadataforSITCRev2.xlsx")), "Kept for reference. Not used in the mapping.")
add("data/raw/wits/T1.2_wits_product_metadata_page.html", "WITS Product Metadata page",
    "https://wits.worldbank.org/Product-Metadata.aspx?lang=en", "", "Page that documents the WITS product groups.")
add("data/raw/wco/T1.2_wco_hs2002_nomenclature_table.html", "World Customs Organization: HS Nomenclature 2002 edition table",
    "https://www.wcoomd.org/en/topics/nomenclature/instrument-and-tools/hs_nomenclature_previous_editions/hs_nomenclature_table_2002.aspx", "",
    "Classification code list used only for the 21 HS section titles. NOT on the SOURCES.md approved list (flagged in the T1.2 report).")
add("data/raw/unctadstat_t12/T1.2_unctadstat_DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf",
    "UNCTADstat: UNCTAD product groups and composition (SITC Rev. 3)",
    "https://unctadstat.unctad.org/EN/Classifications/DimSitcRev3Products_DsibSpecialGroupings_Hierarchy.pdf", "",
    "Defines UNCTAD product groups in SITC Rev. 3. Concept behind the commodity vs manufacture columns of config/product_groups.csv (HS2 version is our approximation).")
add("data/raw/naturalearth/T1.2_ne_10m_populated_places_simple_v5.1.2.zip", "Natural Earth 1:10m Populated Places (simple), v5.1.2, public domain",
    "https://naciscdn.org/naturalearth/10m/cultural/ne_10m_populated_places_simple.zip", 7342,
    "NOT on the SOURCES.md approved list. Used only to cross-check World Bank capital coordinates. Its coordinates need clearance before any use as data.")

S = "scripts/t12_trade/"
clean = [
    ("data/clean/trade_world_hs2.parquet", S + "baci_build_clean.py",
     "Exports (thousand USD) by exporter x HS2 x year for every BACI exporter 2002-2024, plus world totals (exporter_iso3 WLD, is_world_total True). Rows exist only where exports > 0. Base for RCA."),
    ("data/clean/trade_world_hs2_world_totals.csv", S + "baci_build_clean.py", "World rows of trade_world_hs2 only."),
    ("data/clean/trade_world_hs4.parquet", S + "baci_build_clean.py",
     "Exports by exporter x HS4 x year for SEN and the 14 other countries in config/peers.json, plus world totals by HS4 (WLD)."),
    ("data/clean/trade_world_hs4_world_totals.csv", S + "baci_build_clean.py", "World rows of trade_world_hs4 only."),
    ("data/clean/trade_sen_hs6.parquet", S + "baci_build_clean.py",
     "Every BACI row with Senegal as exporter (flow export) or importer (flow import): partner, HS6, value (thousand USD), quantity (tonnes, sometimes missing). 2002 is incomplete for Senegal."),
    ("data/clean/trade_bilateral_totals.parquet", S + "baci_build_clean.py",
     "Exporter x importer x year totals for all countries. For partner concentration of any country and gravity extensions."),
    ("data/clean/trade_peers_totals.csv", S + "baci_build_clean.py",
     "Every BACI country: total exports and imports by year (thousand USD) and number of partners. BACI imports are FOB."),
    ("data/clean/trade_sen_partner_year.csv", S + "baci_build_clean.py", "Senegal exports and imports by partner and year (thousand USD)."),
    ("data/clean/trade_partner_capitals.csv", S + "build_partner_capitals.py",
     "Capital and coordinates (World Bank API) for all 238 BACI countries, Senegal's trade with each, and a Natural Earth cross-check. 17 Senegal partners (0.88% of 2002-2024 trade) lack World Bank coordinates."),
    ("data/clean/trade_sen_baci_vs_wdi.csv", S + "sen_checks.py",
     "Sanity check: BACI totals vs WDI BoP goods, WDI WTO-based merchandise and Senegal-reported Comtrade totals, SEN, CIV, GHA, MLI and world, with gaps in percent."),
    ("data/clean/trade_sen_gap_2024_by_hs2_partner.csv", S + "sen_checks.py",
     "2024 BACI vs Senegal-reported (Comtrade preview) values by HS2 chapter and by partner, both flows, US dollars."),
    ("data/clean/trade_sen_fuels_hs27.csv", S + "sen_checks.py",
     "Senegal fuel exports (HS 27, 2709, 2710, 2711) by year from BACI 2002-2024 and Senegal-reported Comtrade 2023-2025, plus 2709 partners 2023-2024. US dollars."),
    ("data/clean/trade_sen_comtrade_preview.csv", S + "sen_checks.py", "Tidy table of every record in the saved Comtrade preview files. US dollars."),
    ("config/product_groups.csv", S + "build_product_groups.py",
     "HS2 (HS 2002) chapter to WCO section, WITS sector, UNCTAD SITC group (HS2 approximation), commodity vs manufacture, and project broad group and sub-group. 96 chapters."),
    ("config/product_groups_fish_hs.csv", S + "build_product_groups.py", "Fish-related HS codes outside chapter 03 (1504, 1604, 1605, 230120)."),
]
for f, script, note in clean:
    add(f, "Derived (T1.2) from the raw files above", script, nrows(f), note)

out = "data/manifest/T1.2.csv"
with open(out, "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["file", "source", "url", "retrieved", "rows", "notes"])
    w.writeheader()
    w.writerows(rows)
print(out, len(rows), "rows")

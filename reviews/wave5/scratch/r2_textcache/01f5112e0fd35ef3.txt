# data/raw/baci (task T1.2)

**What:** CEPII BACI, HS 2002 revision, version 202601 (released January 2026). Bilateral trade flows at the HS 6-digit product level, 2002 to 2024, about 200 countries.

**How it was obtained:** direct download with curl on 2026-11-07, no sign-up, no terms to accept:
https://www.cepii.fr/DATA_DOWNLOAD/baci/data/BACI_HS02_V202601.zip
(2,052,524,848 bytes, server Last-Modified Thu, 22 Jan 2026 19:33:56 GMT). The SHA-256 checksum is in `data/manifest/T1.2.csv`.
Script: `scripts/t12_trade/download_baci.sh` (resumable).

**Files:**
- `BACI_HS02_V202601.zip`: the bulk file (git-ignored because of its size). It holds one CSV per year (`BACI_HS02_Y<year>_V202601.csv`) plus the files below.
- `country_codes_V202601.csv`, `product_codes_HS02_V202601.csv`, and the readme from inside the zip, copied out so they can be read without opening the zip.
- `cepii_baci_page_2026-11-07.html`: the CEPII BACI web page as downloaded on 2026-11-07. It states the license and the paper to cite.

**Columns of the yearly CSVs:** t year, i exporter (BACI country code), j importer, k HS6 product (HS 2002), v value in thousands of current US dollars, q quantity in metric tons (missing for some rows).

**License:** Etalab Open Licence 2.0 (stated on the CEPII page).

**Cite as:** Gaulier, G. and Zignago, S. (2010). BACI: International Trade Database at the Product-Level. The 1994-2007 Version. CEPII Working Paper N°2010-23.

**Method in one line (from the CEPII page):** importers report CIF values and exporters report FOB values. CEPII estimates the CIF costs, removes them from import values, and reconciles the two declarations of each flow into one FOB value.

**How we use it:** never loaded whole. `scripts/t12_trade/baci_extract_years.py` streams one year at a time from the zip and writes small per-year aggregates. `scripts/t12_trade/baci_build_clean.py` turns those into the `data/clean/trade_*` files.

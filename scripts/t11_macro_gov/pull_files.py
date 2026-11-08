#!/usr/bin/env python3
"""T1.1: download bulk files (Penn World Table 11.0, UNDP HDR 2025, TI CPI 2025, WGI 2026 bulk).

Run:  python3 -I scripts/t11_macro_gov/pull_files.py
All are direct downloads with no sign-in, registration or terms to accept.
Each file is saved untouched in data/raw/<folder>/ and logged in that folder's download_log.csv.
"""
import csv
import datetime
import hashlib
import os
import sys
import time

import requests

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
RAW = os.path.join(REPO, "data", "raw")
TODAY = datetime.date.today().isoformat()

FILES = [
    # folder, file name, url, note
    ("pwt", "pwt110.xlsx", "https://dataverse.nl/api/access/datafile/554105",
     "Penn World Table 11.0 (Feenstra, Inklaar and Timmer), published 2025-10-07, DOI 10.34894/FABVLR, CC BY 4.0"),
    ("undp_hdr", "HDR25_Composite_indices_complete_time_series.csv",
     "https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv",
     "UNDP Human Development Report 2025, composite indices time series 1990-2023"),
    ("undp_hdr", "HDR25_Composite_indices_metadata.xlsx",
     "https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_metadata.xlsx",
     "UNDP HDR 2025 composite indices metadata (variable definitions)"),
    ("ti_cpi", "CPI2025_Results.xlsx", "https://images.transparencycdn.org/images/CPI2025_Results.xlsx",
     "Transparency International Corruption Perceptions Index 2025, results and trends, CC BY-ND 4.0"),
    ("wgi", "wgidataset_with_sourcedata-2026.xlsx",
     "https://www.worldbank.org/content/dam/sites/govindicators/doc/wgidataset_with_sourcedata-2026.xlsx",
     "Worldwide Governance Indicators 2026 update (1996-2025), full dataset bulk file"),
]

LOG_FIELDS = ["file", "url", "retrieved", "sha256", "bytes", "data_source", "last_updated", "rows", "check"]


def log_add(folder, row):
    path = os.path.join(RAW, folder, "download_log.csv")
    rows = {}
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                rows[r["file"]] = r
    rows[row["file"]] = {k: row.get(k, "") for k in LOG_FIELDS}
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=LOG_FIELDS)
        w.writeheader()
        for k in sorted(rows):
            w.writerow(rows[k])


def main():
    s = requests.Session()
    s.headers["User-Agent"] = "EC391 Senegal country app data pull (Boston University class project)"
    for folder, name, url, note in FILES:
        os.makedirs(os.path.join(RAW, folder), exist_ok=True)
        path = os.path.join(RAW, folder, name)
        for attempt in range(4):
            try:
                r = s.get(url, timeout=300, allow_redirects=True)
                if r.status_code == 200:
                    break
                print("HTTP", r.status_code, url)
            except requests.RequestException as e:
                print("ERR", e)
            time.sleep(5 * (attempt + 1))
        else:
            sys.exit(f"failed: {url}")
        ctype = r.headers.get("content-type", "")
        if "html" in ctype.lower():
            sys.exit(f"got an HTML page instead of a data file (login or terms page?): {url}")
        with open(path, "wb") as f:
            f.write(r.content)
        log_add(folder, {"file": os.path.relpath(path, REPO), "url": url, "retrieved": TODAY,
                         "sha256": hashlib.sha256(r.content).hexdigest(), "bytes": len(r.content),
                         "data_source": note, "last_updated": r.headers.get("last-modified", ""),
                         "rows": "", "check": f"content-type {ctype}"})
        print(f"saved {os.path.relpath(path, REPO)} ({len(r.content):,} bytes, {ctype})", flush=True)


if __name__ == "__main__":
    main()

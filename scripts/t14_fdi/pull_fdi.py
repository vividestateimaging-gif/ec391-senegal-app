#!/usr/bin/env python3
"""T1.4 FDI data pull (Wave 1, data-puller).

Downloads every raw file that the FDI clean step uses, into data/raw/<source>/,
and records url, retrieved date, size and sha256 for each file in
scripts/t14_fdi/download_log.json (read by clean_fdi.py to write the manifest part).

Run from the repo root:
    python3 scripts/t14_fdi/pull_fdi.py           # skip files that already exist
    python3 scripts/t14_fdi/pull_fdi.py --force   # download everything again

Sources (all on the Approved list in SOURCES.md):
  UNCTADstat bulk FDI flows and stocks, IMF DIP (formerly CDIS), IMF BOP, IMF IIP,
  OECD FDI statistics by counterpart, UNCTAD World Investment Report 2026 annex tables
  and chapters, UNCTAD bilateral FDI statistics (2014 release), BCEAO Senegal balance
  of payments reports. No keys, no sign-in.
"""
import datetime as dt
import hashlib
import json
import os
import sys
import time

import requests

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
LOG = os.path.join(ROOT, "scripts", "t14_fdi", "download_log.json")
FORCE = "--force" in sys.argv
UA = {"User-Agent": "EC391-Senegal-app data pull (Boston University student project)"}

with open(os.path.join(ROOT, "config", "peers.json"), encoding="utf-8") as f:
    PEERS = json.load(f)
COUNTRIES = ["SEN"] + [c for c in PEERS["countries"] if c != "SEN"]  # SEN + all WAEMU/ECOWAS peers

IMF = "https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA"
IMF_CSV = {"Accept": "application/vnd.sdmx.data+csv;version=2.0.0"}
IMF_ATTRS = "STATUS,DERIVATION_TYPE,SCALE,PUBLICATION_DATE,UPDATE_DATE"

OECD_KEY = ".".join(["", "LE_FA_F+LE_FA_F5+LE_FA_FL+T_FA_F+T_FA_F5A+T_FA_F5B+T_FA_FL", "USD_EXC",
                     "", "", "", "", "", "SEN", "", "", "A", ""])

WIR = "https://unctad.org/system/files/non-official-document/"
BCEAO = "https://www.bceao.int/sites/default/files/"

# (relative path, url, request headers, request params, source name, note)
JOBS = [
    ("data/raw/unctadstat/US_FdiFlowsStock.csv.7z",
     "https://unctadstat-api.unctad.org/bulkdownload/US.FdiFlowsStock/US_FdiFlowsStock", None, None,
     "UNCTADstat bulk download", "FDI inward/outward flows and stocks, all economies, 1990-2025. 7z archive (git-ignored)."),
    ("data/raw/imf/imf_dip_SEN_all_indicators.csv",
     f"{IMF}/DIP/12.0.1/SEN.*.*.*.A", IMF_CSV, {"attributes": IMF_ATTRS},
     "IMF DIP (formerly CDIS), api.imf.org SDMX 3.0",
     "Senegal inward and outward direct investment positions by counterpart economy. DV_TYPE O = reported by Senegal, SCC = derived from partner reports."),
    ("data/raw/imf/imf_dip_peers_totals.csv",
     f"{IMF}/DIP/12.0.1/{'+'.join(COUNTRIES[1:])}.*.INWD_D_NETLA_FALL_ALL+OTWD_D_NETAL_FALL_ALL.*.A",
     IMF_CSV, {"attributes": IMF_ATTRS},
     "IMF DIP (formerly CDIS), api.imf.org SDMX 3.0",
     "WAEMU/ECOWAS peers: total inward and outward DI positions by counterpart, official and derived."),
    ("data/raw/imf/imf_dip_codelist_country.json",
     "https://api.imf.org/external/sdmx/3.0/structure/codelist/IMF.STA/CL_DIP_COUNTRY/+", None, None,
     "IMF DIP codelist", "Counterpart economy codes and names (ISO3 plus IMF group codes)."),
    ("data/raw/imf/imf_bop_di_flows.csv",
     f"{IMF}/BOP/21.0.0/{'+'.join(COUNTRIES)}.A_NFA_T+L_NIL_T+NNAFANIL_T.D_F+D_F5+D_F5A+D_F5B+D_FL.USD.A",
     IMF_CSV, {"attributes": IMF_ATTRS},
     "IMF BOP, api.imf.org SDMX 3.0",
     "Direct investment financial flows (assets, liabilities, net) by instrument, USD, SEN and peers."),
    ("data/raw/imf/imf_iip_di_positions.csv",
     f"{IMF}/IIP/13.0.0/{'+'.join(COUNTRIES)}.A_P+L_P.D_F+D_F5+D_FL.USD.A",
     IMF_CSV, {"attributes": IMF_ATTRS},
     "IMF IIP, api.imf.org SDMX 3.0",
     "Direct investment positions (assets, liabilities) by instrument, USD, SEN and peers."),
    ("data/raw/oecd_fdi/oecd_fdi_by_counterpart_SEN.csv",
     f"https://sdmx.oecd.org/public/rest/data/OECD.DAF.INV,DSD_FDI@DF_FDI_CTRY_IND_SUMM,1.0/{OECD_KEY}",
     None, {"dimensionAtObservation": "AllDimensions", "format": "csvfilewithlabels"},
     "OECD FDI statistics (BMD4), sdmx.oecd.org",
     "OECD reporters' FDI positions and flows with Senegal as counterpart, USD, directional inward and outward."),
    ("data/raw/unctad_bilateral/webdiaeia2014d3_SEN.xls",
     WIR + "webdiaeia2014d3_SEN.xls", None, None,
     "UNCTAD Bilateral FDI Statistics (2014 release)",
     "Senegal FDI flows and stocks by partner, 2001-2012, mostly from partner reports."),
    ("data/raw/unctad_wir/wir2026_ch01_en.pdf",
     "https://unctad.org/system/files/official-document/wir2026_ch01_en.pdf", None, None,
     "UNCTAD World Investment Report 2026", "Chapter I, International investment trends (Africa section, no Senegal mention)."),
    ("data/raw/unctad_wir/wir2026_ch02_en.pdf",
     "https://unctad.org/system/files/official-document/wir2026_ch02_en.pdf", None, None,
     "UNCTAD World Investment Report 2026", "Chapter II, Investment policy trends (mentions Senegal digital investment platform)."),
]
WIR_TITLES = {
    1: "FDI inflows by region and economy 1990-2025", 2: "FDI outflows by region and economy 1990-2025",
    3: "FDI inward stock by region and economy 1990-2025", 4: "FDI outward stock by region and economy 1990-2025",
    5: "Value of net cross-border M&A sales by region/economy of seller 1990-2025",
    6: "Value of net cross-border M&A purchases by region/economy of purchaser 1990-2025",
    7: "Number of net cross-border M&A sales by region/economy of seller 1990-2025",
    8: "Number of net cross-border M&A purchases by region/economy of purchaser 1990-2025",
    9: "Value of net cross-border M&A sales by sector/industry 1990-2025 (world only)",
    10: "Value of net cross-border M&A purchases by sector/industry 1990-2025 (world only)",
    11: "Number of net cross-border M&A sales by sector/industry 1990-2025 (world only)",
    12: "Number of net cross-border M&A purchases by sector/industry 1990-2025 (world only)",
    13: "Value of announced greenfield FDI projects by source 2003-2025",
    14: "Value of announced greenfield FDI projects by destination 2003-2025",
    15: "Value of announced greenfield FDI projects by sector/industry 2003-2025 (world only)",
    16: "Number of announced greenfield FDI projects by source 2003-2025",
    17: "Number of announced greenfield FDI projects by destination 2003-2025",
    18: "Number of announced greenfield FDI projects by sector/industry 2003-2025 (world only)",
}
for i, title in WIR_TITLES.items():
    JOBS.append((f"data/raw/unctad_wir/wir26_tab{i:02d}.xlsx", f"{WIR}wir26_tab{i:02d}.xlsx", None, None,
                 "UNCTAD World Investment Report 2026 annex tables", f"Annex table {i:02d}: {title}."))
for year, path in [
    (2024, "2026-09/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202024%20-%20S%C3%A9n%C3%A9gal.pdf"),
    (2022, "2024-05/BDP%20SENEGAL-2022.pdf"),
    (2021, "2023-01/Balance%20des%20Paiements%20et%20Position%20Ext%C3%A9rieure%20Globale%202021%20-%20S%C3%A9n%C3%A9gal.pdf"),
    (2020, "2022-05/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%202020.pdf"),
    (2019, "2020-12/Balance%20des%20paiements%20et%20position%20ext%C3%A9rieure%20globale%20du%20S%C3%A9n%C3%A9gal%20-%202019.pdf"),
]:
    JOBS.append((f"data/raw/bceao/bceao_bdp_peg_senegal_{year}.pdf", BCEAO + path, None, None,
                 "BCEAO, Balance des paiements et position exterieure globale du Senegal",
                 f"Annual BOP and IIP report for {year} (French, amounts in CFA francs)."))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url, headers, params, dest):
    hdrs = dict(UA)
    hdrs.update(headers or {})
    for attempt in range(4):
        try:
            r = requests.get(url, headers=hdrs, params=params, timeout=300)
            if r.status_code == 200 and len(r.content) > 0:
                tmp = dest + ".part"
                with open(tmp, "wb") as f:
                    f.write(r.content)
                os.replace(tmp, dest)
                return r.url
            print(f"  HTTP {r.status_code} ({len(r.content)} bytes), attempt {attempt + 1}")
        except requests.RequestException as e:
            print(f"  error {e!r}, attempt {attempt + 1}")
        time.sleep(5 * (attempt + 1))
    raise SystemExit(f"FAILED: {url}")


def main():
    log = {}
    if os.path.exists(LOG):
        with open(LOG, encoding="utf-8") as f:
            log = json.load(f)
    today = dt.date.today().isoformat()
    for rel, url, headers, params, source, note in JOBS:
        dest = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        if FORCE or not os.path.exists(dest):
            print("GET", rel)
            full_url = fetch(url, headers, params, dest)
            retrieved = today
        else:
            print("have", rel)
            full_url = log.get(rel, {}).get("url") or requests.Request("GET", url, params=params).prepare().url
            retrieved = log.get(rel, {}).get("retrieved") or dt.date.fromtimestamp(os.path.getmtime(dest)).isoformat()
        log[rel] = {"url": full_url, "source": source, "retrieved": retrieved, "bytes": os.path.getsize(dest),
                    "sha256": sha256(dest), "note": note,
                    "accept_header": (headers or {}).get("Accept", "")}

    # Extract the UNCTADstat CSV next to the archive (the CSV is what the clean step reads).
    import py7zr  # pip install py7zr
    arc = os.path.join(ROOT, "data/raw/unctadstat/US_FdiFlowsStock.csv.7z")
    out_csv = os.path.join(ROOT, "data/raw/unctadstat/US_FdiFlowsStock.csv")
    if FORCE or not os.path.exists(out_csv):
        with py7zr.SevenZipFile(arc, "r") as z:
            z.extractall(path=os.path.dirname(arc))
    rel = "data/raw/unctadstat/US_FdiFlowsStock.csv"
    log[rel] = dict(log["data/raw/unctadstat/US_FdiFlowsStock.csv.7z"])
    log[rel].update({"bytes": os.path.getsize(out_csv), "sha256": sha256(out_csv),
                     "note": "Extracted unchanged from US_FdiFlowsStock.csv.7z. All economies, 1990-2025."})

    with open(LOG, "w", encoding="utf-8") as f:
        json.dump(log, f, indent=1, sort_keys=True)
    print("logged", len(log), "files to", os.path.relpath(LOG, ROOT))


if __name__ == "__main__":
    main()

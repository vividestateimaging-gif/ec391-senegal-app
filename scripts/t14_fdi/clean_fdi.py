#!/usr/bin/env python3
"""T1.4 FDI clean step (Wave 1, data-puller).

Reads the raw files downloaded by pull_fdi.py and writes tidy long-format CSVs:
  data/clean/fdi_flows_stocks.csv   UNCTADstat inflows, outflows, inward and outward stock, all economies, 1990-2025
  data/clean/fdi_components.csv     IMF BOP flows and IMF IIP positions split into equity, reinvested earnings and debt,
                                    plus BCEAO's 2023-2024 Senegal figures (CFA francs) from its 2024 report annex
  data/clean/fdi_by_source.csv      FDI positions (and some flows) by partner economy: IMF DIP official and derived,
                                    OECD reporters, UNCTAD bilateral statistics 2001-2012. IMF DIP values published
                                    as 0.0 are kept with flag "reported zero" (OECD and UNCTAD zeros are left out)
  data/clean/fdi_by_sector.csv      BCEAO 2024 FDI debt inflows (intercompany loans) for the six sectors its text
                                    names, NOT net FDI by sector. data/clean/fdi_sector_flows.csv (built by
                                    scripts/f20261125_7_fdi_sector.py) has all eight sectors and their total
  data/clean/fdi_greenfield_ma.csv  WIR 2026 annex: announced greenfield projects and net cross-border M&A, all economies
and the manifest part data/manifest/T1.4.csv.

Run from the repo root:  .venv/bin/python -I scripts/t14_fdi/clean_fdi.py
Needs pandas, openpyxl, xlrd, pycountry, and either the poppler commands pdftotext and pdfinfo (`brew install poppler`)
or pypdf, which reads the PDFs when poppler is missing (see pdf_text).
Every value is copied or unit-converted from a raw file. Nothing is typed in by hand.

2026-11-25 changes (fix round after the Wave 5 verification): IMF DIP zeros kept and flagged, fdi_by_sector.csv
relabeled as debt inflows (same columns, measure ids and values), pypdf fallback for machines without poppler.

2026-11-30 change (F-20261129-8, Gate 3 decision G3.8): UNCTADstat code 736 "Sudan (...2011)" maps to SDN with row_type
"economy" (SUCCESSOR_M49), so Sudan's 1990-2011 inflows and inward stock count as Sudan's. Only fdi_flows_stocks.csv
changes: the same 141,064 rows, of which the 176 code-736 rows now carry iso3 SDN and row_type "economy". That fix
rebuilt this one file by calling build_flows_stocks() alone (reviews/fix/scratch/F-20261129-8/s7_rebuild_flows.py),
because main() also rewrites the other four clean files and data/manifest/T1.4.csv.
"""
import csv
import datetime as dt
import json
import os
import re
import subprocess
import sys

import openpyxl
import pandas as pd
import pycountry
import xlrd

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
RAW = os.path.join(ROOT, "data", "raw")
CLEAN = os.path.join(ROOT, "data", "clean")
TODAY = dt.date.today().isoformat()
SCRIPT = "scripts/t14_fdi/clean_fdi.py"
CHECKS = []  # cross-check results printed at the end and copied into the report
with open(os.path.join(ROOT, "config", "peers.json"), encoding="utf-8") as _f:
    PEER_CODES = list(json.load(_f)["countries"])


def rel(p):
    return os.path.relpath(p, ROOT)


# ---------------------------------------------------------------- code lookups
HISTORIC_M49 = {"200", "230", "960", "530", "891", "810", "890"}  # former economies in UNCTADstat, kept apart
# A former economy that is one of today's economies under an older code. UNCTADstat files Sudan up to 2011 under 736
# "Sudan (...2011)" and from 2012 under 729 "Sudan" (South Sudan, 728, starts in 2012). The two codes never have a
# value in the same year, so 736 is Sudan's own series before 2012 and maps to SDN like 729 (Gate 3 decision G3.8,
# 2026-11-29). Without it the Sub-Saharan FDI line left Sudan out in 2003-2011. build_flows_stocks() checks that the
# mapping creates no duplicate iso3-year-measure-unit row. The economy label and unctad_code columns keep UNCTAD's own
# label and code, so the row still says where it came from.
SUCCESSOR_M49 = {"736": "SDN"}


def m49_to_iso3(code):
    if code == "412":
        return "XKX"  # Kosovo has no ISO code, World Bank uses XKX
    if code in SUCCESSOR_M49:
        return SUCCESSOR_M49[code]
    if code in HISTORIC_M49:
        return ""
    c = pycountry.countries.get(numeric=code)
    return c.alpha_3 if c else ""


# WIR annex names that differ from UNCTADstat labels. "" = region, group or former economy.
WIR_NAME_FIX = {
    "Bahamas (the)": "BHS", "Bolivia, Plurinational State of": "BOL", "Congo, Democratic Republic of": "COD",
    "Côte d'Ivoire": "CIV", "Democratic People’s Republic of Korea": "PRK", "Faeroe Islands": "FRO",
    "Falkland Islands (Malvinas)": "FLK", "Hong Kong, China": "HKG", "Iran, Islamic Republic of": "IRN",
    "Lao People's Democratic Republic": "LAO", "Macao, China": "MAC", "Marshall Islands (the)": "MHL",
    "Micronesia, Federated States of": "FSM", "Netherlands": "NLD", "Saint Barthelemy": "BLM",
    "São Tomé and Principe": "STP", "Taiwan Province of China": "TWN", "Türkiye": "TUR",
    "US Virgin Islands": "VIR", "United States": "USA", "Venezuela, Bolivarian Republic of": "VEN",
    "Wallis and Futuna Islands": "WLF", "American Samoa": "ASM", "Andorra": "AND", "Gibraltar": "GIB",
    "Greenland": "GRL", "Guam": "GUM", "Guernsey": "GGY", "Holy See": "VAT", "Isle of Man": "IMN",
    "Jersey": "JEY", "Liechtenstein": "LIE", "Monaco": "MCO", "Niue": "NIU", "Norfolk Island": "NFK",
    "Northern Mariana Islands": "MNP", "Puerto Rico": "PRI", "Saint Pierre and Miquelon": "SPM",
    "San Marino": "SMR", "Tokelau": "TKL",
    # former economies and non-economy rows
    "Czechoslovakia (former)": "", "Yugoslavia (former)": "", "Zaire": "", "Multi-National": "",
    "Supranational": "", "Unspecified": "",
}

# UNCTAD bilateral (2014) partner names
BILAT_NAME_FIX = {"Côte d' Ivoire": "CIV", "Turkey": "TUR", "United States": "USA", "Hong Kong, China": "HKG"}


def name_to_iso3(name):
    if name in BILAT_NAME_FIX:
        return BILAT_NAME_FIX[name]
    try:
        return pycountry.countries.lookup(name).alpha_3
    except LookupError:
        return ""


def num_fr(s):
    """'1 963,1' or '1.963,1' or '-2 862 559,5' -> float"""
    s = s.replace(" ", " ").replace(" ", "").replace(".", "").replace(",", ".")
    return float(s)


PDF_READER = []  # which tool read the PDFs in this run, printed with the cross-checks


def pdf_text(path, layout):
    """Text of every page, pages separated by form feeds, from pdftotext (poppler) when it is installed.

    Without poppler (as on the Mac) pypdf reads the PDF instead. pypdf writes BCEAO's thousands separator as a narrow
    no-break space (U+202F), so both no-break spaces become plain spaces, as in pdftotext's text. Checked 2026-11-25:
    the pypdf route rebuilds fdi_components.csv byte for byte and gives the same sector values and pages as the
    Wave 1 pdftotext run.
    """
    args = ["pdftotext"] + (["-layout"] if layout else []) + [path, "-"]
    try:
        out = subprocess.run(args, capture_output=True, text=True, check=True).stdout
        tool = "pdftotext"
    except FileNotFoundError:
        try:
            import pypdf
        except ImportError:
            sys.exit("Neither pdftotext (`brew install poppler`) nor pypdf (`pip install pypdf`) is installed.")
        mode = "layout" if layout else "plain"
        pages = [p.extract_text(extraction_mode=mode).replace(" ", " ").replace("\xa0", " ")
                 for p in pypdf.PdfReader(path).pages]
        out = "\f".join(pages) + "\f"
        tool = f"pypdf {pypdf.__version__} (pdftotext not installed)"
    if tool not in PDF_READER:
        PDF_READER.append(tool)
    return out


# ---------------------------------------------------------------- 1. UNCTADstat
def build_flows_stocks():
    src = os.path.join(RAW, "unctadstat", "US_FdiFlowsStock.csv")
    df = pd.read_csv(src, dtype={"Economy": str, "Flow": str, "Direction": str})
    measure = {("Flow", "Inward"): "inflow", ("Flow", "Outward"): "outflow",
               ("Stock", "Inward"): "inward_stock", ("Stock", "Outward"): "outward_stock"}
    df["measure"] = [measure[(f, d)] for f, d in zip(df["Flow Label"], df["Direction Label"])]
    df["iso3"] = [m49_to_iso3(c) if len(c) == 3 else "" for c in df["Economy"]]
    df["row_type"] = ["aggregate" if len(c) == 4 else ("former economy" if c in HISTORIC_M49 else "economy")
                      for c in df["Economy"]]
    units = [("Millions of US$ at current prices", "USD millions, current prices"),
             ("Percentage of total world", "percent of world total"),
             ("Percentage of Gross Domestic Product", "percent of GDP"),
             ("Percentage of Gross Fixed Capital Formation", "percent of gross fixed capital formation")]
    parts = []
    for col, unit in units:
        p = df[["iso3", "Economy Label", "Economy", "row_type", "Year", "measure", col,
                col + " Footnote", col + " Missing value"]].copy()
        p.columns = ["iso3", "economy", "unctad_code", "row_type", "year", "measure", "value", "foot", "miss"]
        p["unit"] = unit
        p["flag"] = [";".join(str(x).strip() for x in (a, b) if isinstance(x, str) and x.strip())
                     for a, b in zip(p["foot"], p["miss"])]
        # keep values, and keep empty values only when UNCTAD says why (not for 'Not applicable')
        keep = p["value"].notna() | (p["miss"].notna() & (p["miss"] != "Not applicable"))
        parts.append(p[keep])
    out = pd.concat(parts, ignore_index=True)
    # A code mapped to a successor must not give its iso3 two rows for one year, measure and unit.
    succ = out[out["iso3"].isin(set(SUCCESSOR_M49.values()))]
    dup = succ.duplicated(["iso3", "year", "measure", "unit"], keep=False)
    if dup.any():
        sys.exit("Successor mapping gives duplicate rows:\n" + succ[dup].to_string())
    out["source"] = "UNCTADstat US.FdiFlowsStock"
    out = out[["iso3", "year", "measure", "value", "unit", "source", "economy", "unctad_code", "row_type", "flag"]]
    out = out.sort_values(["row_type", "economy", "measure", "unit", "year"])
    path = os.path.join(CLEAN, "fdi_flows_stocks.csv")
    out.to_csv(path, index=False)  # full precision, values pass through unchanged
    return path, out


# ---------------------------------------------------------------- 2. IMF BOP + IIP + BCEAO annex
def imf_read(name):
    d = pd.read_csv(os.path.join(RAW, "imf", name), low_memory=False)
    assert set(d["SCALE"].dropna().astype(int)) <= {6}, name  # OBS_VALUE is in units, SCALE 6 = shown in millions
    return d


def build_components():
    rows = []
    bop = imf_read("imf_bop_di_flows.csv")
    ent = {"L_NIL_T": "bop_di_inflow", "A_NFA_T": "bop_di_outflow", "NNAFANIL_T": "bop_di_net_assets_minus_liabilities"}
    ins = {"D_F": "total", "D_F5": "equity_total", "D_F5A": "equity_excl_reinvested_earnings",
           "D_F5B": "reinvested_earnings", "D_FL": "debt_instruments"}
    for r in bop.itertuples():
        if pd.isna(r.OBS_VALUE):
            continue
        rows.append([r.COUNTRY, int(r.TIME_PERIOD), ent[r.BOP_ACCOUNTING_ENTRY], ins[r.INDICATOR],
                     round(r.OBS_VALUE / 1e6, 6), "USD millions", "IMF BOP (api.imf.org, BOP 21.0.0)",
                     "" if pd.isna(r.STATUS) else str(r.STATUS)])
    iip = imf_read("imf_iip_di_positions.csv")
    ent = {"L_P": "iip_di_inward_position", "A_P": "iip_di_outward_position"}
    ins = {"D_F": "total", "D_F5": "equity_total", "D_FL": "debt_instruments"}
    for r in iip.itertuples():
        if pd.isna(r.OBS_VALUE):
            continue
        rows.append([r.COUNTRY, int(r.TIME_PERIOD), ent[r.BOP_ACCOUNTING_ENTRY], ins[r.INDICATOR],
                     round(r.OBS_VALUE / 1e6, 6), "USD millions, end of year", "IMF IIP (api.imf.org, IIP 13.0.0)",
                     "" if pd.isna(r.STATUS) else str(r.STATUS)])
    rows += bceao_annex_2024()
    out = pd.DataFrame(rows, columns=["iso3", "year", "measure", "instrument", "value", "unit", "source", "flag"])
    out = out.sort_values(["iso3", "source", "measure", "instrument", "year"])
    path = os.path.join(CLEAN, "fdi_components.csv")
    out.to_csv(path, index=False)
    return path, out


NUMRE = re.compile(r"-?\d{1,3}(?: \d{3})*,\d")


def bceao_annex_2024():
    """Direct investment lines of the BCEAO 2024 report annex (BPM6 tables, millions of CFA francs)."""
    pdf = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
    pages = pdf_text(pdf, layout=True).split("\f")
    src = "BCEAO, Balance des paiements et PEG du Senegal 2024 (annex, PDF p.{})"
    out = []
    # financial account: columns 2023 [assets, liabilities, balance], 2024 [assets, liabilities, balance]
    fin = {"310000_4_N_AL_AL": "total", "311000_4_N_AL_AL": "equity_total",
           "311100_4_N_AL_AL": "equity_excl_reinvested_earnings", "311000_4R_N_AL_A": "reinvested_earnings",
           "312000_4_N_AL_AL": "debt_instruments"}
    found = {}
    for pno, page in enumerate(pages, start=1):
        if "Compte financier" not in page and "Instruments de dette" not in page:
            continue
        lines = page.split("\n")
        for i, line in enumerate(lines):
            for code, inst in fin.items():
                if code in line and inst not in found:
                    for j in range(i - 1, min(i + 3, len(lines))):
                        nums = NUMRE.findall(lines[j])
                        if len(nums) == 6:
                            v = [num_fr(x) for x in nums]
                            # identity check: assets - liabilities = balance, both years
                            assert abs(v[0] - v[1] - v[2]) < 0.2 and abs(v[3] - v[4] - v[5]) < 0.2, (code, v)
                            found[inst] = (pno, v)
                            break
    assert set(found) == set(fin.values()), f"BCEAO annex parse incomplete: {sorted(found)}"
    for inst, (pno, v) in found.items():
        for k, year in ((0, 2023), (3, 2024)):
            out.append(["SEN", year, "bop_di_outflow", inst, v[k], "XOF millions", src.format(pno), ""])
            out.append(["SEN", year, "bop_di_inflow", inst, v[k + 1], "XOF millions", src.format(pno), ""])
            out.append(["SEN", year, "bop_di_net_assets_minus_liabilities", inst, v[k + 2], "XOF millions",
                        src.format(pno), ""])
    tot, eq, debt = found["total"][1], found["equity_total"][1], found["debt_instruments"][1]
    assert abs(eq[4] + debt[4] - tot[4]) < 0.2 and abs(eq[1] + debt[1] - tot[1]) < 0.2
    # IIP: assets [start, other, end, flow], liabilities [start, other, end, flow]
    iip = {"310000_4_N_A": "total", "311000_4_N_A": "equity_total", "312000_4_N_A": "debt_instruments"}
    got = {}
    for pno, page in enumerate(pages, start=1):
        if "Position extérieure Globale du Sénégal au titre de l'année 2024" not in page:
            continue
        for line in page.split("\n"):
            for code, inst in iip.items():
                if line.startswith(code + " ") and inst not in got:
                    v = [num_fr(x) for x in NUMRE.findall(line)]
                    assert len(v) == 8, (code, line)
                    assert abs(v[0] + v[1] + v[3] - v[2]) < 0.2 and abs(v[4] + v[5] + v[7] - v[6]) < 0.2, v
                    got[inst] = (pno, v)
    assert set(got) == set(iip.values()), f"BCEAO IIP parse incomplete: {sorted(got)}"
    for inst, (pno, v) in got.items():
        s = src.format(pno)
        out.append(["SEN", 2023, "iip_di_outward_position", inst, v[0], "XOF millions, end of year", s, ""])
        out.append(["SEN", 2024, "iip_di_outward_position", inst, v[2], "XOF millions, end of year", s, ""])
        out.append(["SEN", 2023, "iip_di_inward_position", inst, v[4], "XOF millions, end of year", s, ""])
        out.append(["SEN", 2024, "iip_di_inward_position", inst, v[6], "XOF millions, end of year", s, ""])
    gap = got["total"][1][6] - got["equity_total"][1][6] - got["debt_instruments"][1][6]
    CHECKS.append(f"BCEAO 2024 IIP: inward DI total minus (equity + debt) = {gap:,.1f} XOF millions at end-2024 "
                  f"(same gap at end-2023). BCEAO's total does not equal its two components.")
    return out


# ---------------------------------------------------------------- 3. by source / destination
def imf_codelist():
    with open(os.path.join(RAW, "imf", "imf_dip_codelist_country.json"), encoding="utf-8") as f:
        cl = json.load(f)["data"]["codelists"][0]["codes"]
    return {c["id"]: (c.get("name") or c.get("names", {}).get("en", "")) for c in cl}


def cp_type(code):
    if re.fullmatch(r"[A-Z]{3}", code):
        return "economy"
    if code == "TX983":
        return "not specified (incl. confidential)"
    if code == "G001":
        return "world total"
    return "group or territory"


def build_by_source():
    names = imf_codelist()
    rows = []
    dip_ind = {"INWD_D_NETLA_FALL_ALL": "inward_position", "INWD_D_NETLA_F51_ALL": "inward_position_equity",
               "INWD_D_NETLA_FL_ALL": "inward_position_debt", "OTWD_D_NETAL_FALL_ALL": "outward_position",
               "OTWD_D_NETAL_F51_ALL": "outward_position_equity", "OTWD_D_NETAL_FL_ALL": "outward_position_debt"}
    zeros, tiny = {}, 0
    for f in ("imf_dip_SEN_all_indicators.csv", "imf_dip_peers_totals.csv"):
        d = imf_read(f)
        d = d[d["INDICATOR"].isin(dip_ind)]
        for r in d.itertuples():
            conf = r.STATUS == "C"
            if pd.isna(r.OBS_VALUE) and not conf:
                continue
            # A value the IMF publishes as 0.0 is kept and flagged "reported zero" (Wave 1 dropped them). So an
            # economy-partner-year with no IMF DIP row has no IMF value at all, it is not a hidden zero.
            zero = not conf and r.OBS_VALUE == 0
            cp = r.COUNTERPART_COUNTRY
            typ = cp_type(cp)
            if r.DV_TYPE == "O":
                dtype, by = "official (reported by the economy itself)", r.COUNTRY
            else:
                dtype = "derived (mirror, reported by the partner economy)"
                by = cp if typ == "economy" else "sum of partner reports"
            if zero:
                zeros[dtype] = zeros.get(dtype, 0) + 1
                value = 0.0  # also turns a raw -0.0 into 0.0
            else:
                value = None if pd.isna(r.OBS_VALUE) else round(r.OBS_VALUE / 1e6, 6)
                tiny += value == 0  # under half a US dollar, rounds to 0 at six decimals in millions
            rows.append([r.COUNTRY, cp if typ == "economy" else "", names.get(cp, cp), typ, int(r.TIME_PERIOD),
                         dip_ind[r.INDICATOR], value,
                         "USD millions, end of year", "IMF DIP, formerly CDIS (api.imf.org, DIP 12.0.1)", dtype, by,
                         "confidential, value suppressed" if conf else ("reported zero" if zero else "")])
    CHECKS.append(f"IMF DIP values published as 0.0, kept with flag 'reported zero': {sum(zeros.values())} rows ("
                  + ", ".join(f"{k.split(' ')[0]} {v}" for k, v in sorted(zeros.items()))
                  + f"). IMF DIP rows that show 0 only because the value is under half a US dollar (not flagged): "
                  f"{tiny}.")
    # OECD reporters with Senegal as counterpart (mirror data seen from Senegal)
    o = pd.read_csv(os.path.join(RAW, "oecd_fdi", "oecd_fdi_by_counterpart_SEN.csv"), low_memory=False)
    assert set(o["UNIT_MULT"].dropna().astype(int)) == {6} and set(o["UNIT_MEASURE"]) == {"USD_EXC"}
    o_meas = {("DO", "LE_FA_F"): "inward_position", ("DO", "LE_FA_F5"): "inward_position_equity",
              ("DO", "LE_FA_FL"): "inward_position_debt", ("DO", "T_FA_F"): "inflow",
              ("DO", "T_FA_F5A"): "inflow_equity_excl_reinvested_earnings",
              ("DO", "T_FA_F5B"): "inflow_reinvested_earnings", ("DO", "T_FA_FL"): "inflow_debt",
              ("DI", "LE_FA_F"): "outward_position", ("DI", "LE_FA_F5"): "outward_position_equity",
              ("DI", "LE_FA_FL"): "outward_position_debt", ("DI", "T_FA_F"): "outflow",
              ("DI", "T_FA_F5A"): "outflow_equity_excl_reinvested_earnings",
              ("DI", "T_FA_F5B"): "outflow_reinvested_earnings", ("DI", "T_FA_FL"): "outflow_debt"}
    conf_txt = {"C": "confidential, value suppressed", "N": "not for publication",
                "D": "secondary confidentiality, value suppressed"}
    o = o.rename(columns={"Reference area": "REF_AREA_NAME"})
    for r in o.itertuples():
        flag = conf_txt.get(r.CONF_STATUS, "")
        if pd.isna(r.OBS_VALUE) and not flag:
            continue
        if not pd.isna(r.OBS_VALUE) and r.OBS_VALUE == 0:
            continue
        m = o_meas[(r.MEASURE_PRINCIPLE, r.MEASURE)]
        unit = "USD millions, end of year" if "position" in m else "USD millions"
        rows.append(["SEN", r.REF_AREA, r.REF_AREA_NAME, "economy", int(r.TIME_PERIOD), m,
                     None if pd.isna(r.OBS_VALUE) else float(r.OBS_VALUE), unit,
                     "OECD FDI statistics BMD4 (DF_FDI_CTRY_IND_SUMM)",
                     "derived (mirror, reported by the partner economy)", r.REF_AREA, flag])
    # UNCTAD bilateral FDI statistics 2014 (flows by partner, 2001-2012, partner reports)
    wb = xlrd.open_workbook(os.path.join(RAW, "unctad_bilateral", "webdiaeia2014d3_SEN.xls"))
    for sheet, m in (("inflows", "inflow"), ("outflows", "outflow")):
        sh = wb.sheet_by_name(sheet)
        years = [int(float(sh.cell_value(4, c))) for c in range(1, sh.ncols)]
        for r in range(6, sh.nrows):
            name = str(sh.cell_value(r, 0)).strip()
            if not name or name.startswith(("Source", "Note")):
                continue
            iso = name_to_iso3(name)
            assert iso, f"unmapped UNCTAD bilateral partner {name}"
            for c, y in enumerate(years, start=1):
                v = sh.cell_value(r, c)
                if v in ("", "..") or float(v) == 0:
                    continue
                rows.append(["SEN", iso, name, "economy", y, m, float(v), "USD millions",
                             "UNCTAD Bilateral FDI Statistics 2014 (webdiaeia2014d3_SEN)",
                             "derived (mirror, reported by the partner economy)", iso, ""])
    out = pd.DataFrame(rows, columns=["iso3", "counterpart_iso3", "counterpart", "counterpart_type", "year",
                                      "measure", "value", "unit", "source", "data_type", "reported_by", "flag"])
    out = out.sort_values(["iso3", "source", "data_type", "measure", "year", "counterpart"])
    path = os.path.join(CLEAN, "fdi_by_source.csv")
    out.to_csv(path, index=False)
    return path, out


# ---------------------------------------------------------------- 4. by sector (BCEAO 2024 text)
# The measure ids below are kept as Wave 1 wrote them because analysis code filters on them (analysis/s7 until it
# moves to data/clean/fdi_sector_flows.csv). SECTOR_MEASURE is a FDI debt inflow, whatever its old name says.
SECTOR_MEASURE = "net_fdi_inflow_by_sector"
NET_TOTAL_MEASURE = "net_fdi_inflow_total_all_sectors"


def build_by_sector():
    """BCEAO's 2024 Senegal report names six sectors with 2024 amounts in its financial account text (PDF p.44).

    The text calls them net FDI flows ("flux nets d'IDE"), but they are FDI debt inflows (intercompany loans). Chart 22
    on the next page (a picture, so not parsed here, checked by eye on 2026-11-25) splits the 2024 total of FDI debt
    instruments into eight sectors, six of them these six values, and the eight add up to that total. So a sector
    share is out of the debt-instrument total, not out of net FDI. The notes say so and point to
    data/clean/fdi_sector_flows.csv, which has all eight sectors. Columns, measure ids and values are unchanged.
    """
    pdf = os.path.join(RAW, "bceao", "bceao_bdp_peg_senegal_2024.pdf")
    pages = pdf_text(pdf, layout=False).split("\f")
    flat = [" ".join(p.split()) for p in pages]  # pypdf breaks "flux nets d'IDE" over two lines
    N = r"(\d{1,3}(?:[.\s]\d{3})*,\d)"
    pats = {"Hydrocarbons": r"des hydrocarbures \(" + N + r" milliards\)",
            "Telecommunications services": r"services de t.l.communications \(" + N,
            "Mining": r"des mines \(" + N + r" milliards\)",
            "Industry": r"de l.industrie \(" + N + r" milliards\)",
            "Construction": r"de la construction \(" + N + r" milliards\)",
            "Energy": r"de l.(?:é|e)nergie \(" + N + r" milliards\)"}
    hits = [i for i, p in enumerate(flat) if "flux nets d" in p and "hydrocarbures (" in p]
    assert len(hits) == 1, hits
    pno = hits[0] + 1
    page = flat[hits[0]]
    src = f"BCEAO, Balance des paiements et PEG du Senegal 2024 (Compte financier, PDF p.{pno}, printed p.27)"
    vals = {}
    for sector, pat in pats.items():
        m = re.findall(pat, page)
        assert len(m) == 1, (sector, m)
        vals[sector] = num_fr(m[0])
    m = re.findall(r"IDE, " + N + r" milliards contre " + N, page)
    assert len(m) == 1, m
    net24, net23 = num_fr(m[0][0]), num_fr(m[0][1])
    m = re.findall(r"pour s.(?:é|e)tablir (?:à|a) " + N + r" milliards en 2024", page)
    assert len(m) == 1, m
    debt24 = num_fr(m[0])
    # the six named sectors must fit inside the debt-instrument total they belong to
    assert sum(vals.values()) <= debt24, (sum(vals.values()), debt24)
    chart = f"chart 22 (PDF p.{pno + 1})"  # the picture sits on the page after the text
    note = (f"2024 FDI debt inflows (intercompany loans) into this sector, not net FDI. BCEAO's text calls the six "
            f"values net FDI flows (flux nets d'IDE), but its {chart} splits the {debt24:,.1f} billion of 2024 FDI "
            f"debt inflows into eight sectors, six of them these values, and the eight add up to that total. So a "
            f"sector's share is out of {debt24:,.1f}, not out of the {net24:,.1f} billion of net FDI. Use "
            f"data/clean/fdi_sector_flows.csv, which has all eight sectors (adding fishing and services) and the "
            f"total. The measure name is unchanged so code that still reads it keeps working.")
    rows = [["SEN", 2024, SECTOR_MEASURE, sector, v, "XOF billions", src, note] for sector, v in vals.items()]
    rows.append(["SEN", 2024, NET_TOTAL_MEASURE, "All sectors", net24, "XOF billions", src,
                 "Total net direct investment in the financial account (net incurrence of liabilities minus net "
                 "acquisition of assets). Same paragraph. It is not the total of the six sector values, which are FDI "
                 "debt inflows (see the debt instruments row)."])
    rows.append(["SEN", 2023, NET_TOTAL_MEASURE, "All sectors", net23, "XOF billions", src,
                 "2023 net direct investment, the comparison figure in the same sentence. No 2023 sector split is "
                 "given."])
    rows.append(["SEN", 2024, "fdi_inflow_debt_instruments", "All sectors", debt24, "XOF billions", src,
                 f"Inward FDI in the form of debt instruments (intercompany loans). The six sector values are part of "
                 f"this total, and BCEAO's {chart} splits all of it into eight sectors (in "
                 f"data/clean/fdi_sector_flows.csv). BCEAO says 2024 also saw the start of repayment of the debt "
                 f"contracted to finance the Sangomar oil project."])
    out = pd.DataFrame(rows, columns=["iso3", "year", "measure", "sector", "value", "unit", "source", "note"])
    path = os.path.join(CLEAN, "fdi_by_sector.csv")
    out.to_csv(path, index=False)
    return path, out


# ---------------------------------------------------------------- 5. greenfield and M&A (WIR 2026 annex)
WIR_MEASURES = {5: ("ma_net_sales_value", "USD millions"), 6: ("ma_net_purchases_value", "USD millions"),
                7: ("ma_net_sales_number", "number of deals"), 8: ("ma_net_purchases_number", "number of deals"),
                13: ("greenfield_value_by_source", "USD millions"),
                14: ("greenfield_value_by_destination", "USD millions"),
                16: ("greenfield_number_by_source", "number of projects"),
                17: ("greenfield_number_by_destination", "number of projects")}


FORMER = {"Czechoslovakia (former)", "Yugoslavia (former)", "Zaire", "Serbia and Montenegro"}
UNALLOCATED = {"Multi-National", "Supranational", "Unspecified"}


def unctad_labels():
    u = pd.read_csv(os.path.join(RAW, "unctadstat", "US_FdiFlowsStock.csv"), dtype={"Economy": str},
                    usecols=["Economy", "Economy Label"]).drop_duplicates()
    return dict(zip(u["Economy Label"].str.strip(), u["Economy"]))


def read_wir(table, labels):
    ws = openpyxl.load_workbook(os.path.join(RAW, "unctad_wir", f"wir26_tab{table:02d}.xlsx"),
                                read_only=True, data_only=True).worksheets[0]
    rows = list(ws.iter_rows(values_only=True))

    def as_year(x):  # tables 01-04 store years as text, the others as numbers
        if isinstance(x, str) and re.fullmatch(r"\d{4}", x.strip()):
            x = int(x)
        return int(x) if isinstance(x, (int, float)) and 1989 <= x <= 2030 else None

    # header = first row whose first cell names the economy column AND whose other cells are years
    # (the title row also contains the word "economy", so the year test is needed)
    h = [i for i, r in enumerate(rows) if r[0] and "economy" in str(r[0]).lower()
         and sum(as_year(x) is not None for x in r[1:]) >= 10][0]
    years = [as_year(y) for y in rows[h][1:] if y is not None]
    assert years == list(range(years[0], years[0] + len(years))), (table, years)
    recs, seen = [], {}
    for r in rows[h + 1:]:
        if not r[0] or not isinstance(r[0], str):
            continue
        name = r[0].strip()
        vals = r[1:1 + len(years)]
        if not any(isinstance(x, (int, float)) for x in vals):
            continue
        seen[name] = seen.get(name, 0) + 1
        code = labels.get(name, "")
        if name in WIR_NAME_FIX:
            iso = WIR_NAME_FIX[name]
        elif code:
            iso = m49_to_iso3(code) if len(code) == 3 else ""
        else:
            iso = name_to_iso3(name)
        if iso:
            row_type = "economy"
        elif name in FORMER or code in HISTORIC_M49:
            row_type = "former economy"
        elif name in UNALLOCATED:
            row_type = "unallocated"
        else:
            row_type = "aggregate"
        for y, v in zip(years, vals):
            if isinstance(v, (int, float)):
                recs.append((iso, name, row_type, y, float(v)))
    dups = [n for n, k in seen.items() if k > 1]
    return recs, years, dups


def build_greenfield_ma():
    labels = unctad_labels()
    rows, dupnote = [], []
    for t, (m, unit) in WIR_MEASURES.items():
        recs, years, dups = read_wir(t, labels)
        if dups:
            dupnote.append(f"table {t}: repeated row names {dups}")
        for iso, name, row_type, y, v in recs:
            rows.append([iso, y, m, v, unit, f"UNCTAD WIR 2026 annex table {t:02d}", name, row_type])
    out = pd.DataFrame(rows, columns=["iso3", "year", "measure", "value", "unit", "source", "economy", "row_type"])
    # an economy that maps to ISO3 must not appear twice in the same table-year
    d = out[out.iso3 != ""].duplicated(["iso3", "year", "measure"])
    assert not d.any(), out[out.iso3 != ""][d].head()
    out = out.sort_values(["row_type", "economy", "measure", "year"])
    out["value"] = out["value"].round(6)  # strips binary float noise only (Excel stores e.g. 1393023.2808299998)
    path = os.path.join(CLEAN, "fdi_greenfield_ma.csv")
    out.to_csv(path, index=False)
    if dupnote:
        CHECKS.append("WIR annex repeated region names (kept, they are aggregates): " + "; ".join(dupnote))
    return path, out


# ---------------------------------------------------------------- cross-checks
def cross_checks(fs, comp, src):
    labels = unctad_labels()
    # WIR annex tables 01-04 vs UNCTADstat bulk file (both UNCTAD, should be identical)
    m = {1: "inflow", 2: "outflow", 3: "inward_stock", 4: "outward_stock"}
    u = fs[(fs.unit == "USD millions, current prices") & (fs.iso3 != "")]
    parts, unmatched = [], 0
    for t, meas in m.items():
        recs, _, _ = read_wir(t, labels)
        w = pd.DataFrame(recs, columns=["iso3", "name", "row_type", "year", "v"])
        w = w[w.iso3 != ""]
        j = w.merge(u[u.measure == meas], on=["iso3", "year"], how="left")
        assert len(j) > 1000, f"WIR table {t} matched only {len(j)} rows"
        unmatched += int(j.value.isna().sum())
        j = j.dropna(subset=["value"]).assign(measure=meas)
        parts.append(j)
    j = pd.concat(parts)
    j["d"] = (j.v - j.value).abs()
    peers = ["SEN"] + [c for c in PEER_CODES if c != "SEN"]
    big = j[j.d > 1].groupby("iso3").d.max().sort_values(ascending=False)
    CHECKS.append(f"WIR 2026 annex tables 01-04 vs UNCTADstat bulk file: {len(j)} economy-years compared, "
                  f"{int((j.d <= 0.001).sum())} identical to 0.001m. SEN and all peers: largest gap "
                  f"{j[j.iso3.isin(peers)].d.max():.4f}m. Economies with gaps above 1m: "
                  f"{', '.join(f'{k} {v:,.1f}' for k, v in big.items()) or 'none'}. "
                  f"{unmatched} WIR values have no UNCTADstat value (mostly small islands and pre-split economies).")
    # IMF BOP inflow vs UNCTADstat inflow for Senegal
    b = comp[(comp.iso3 == "SEN") & (comp.measure == "bop_di_inflow") & (comp.instrument == "total") &
             (comp.unit == "USD millions")].set_index("year").value
    us = fs[(fs.iso3 == "SEN") & (fs.measure == "inflow") & (fs.unit == "USD millions, current prices")
            ].set_index("year").value
    j = pd.concat([b.rename("imf"), us.rename("unctad")], axis=1).dropna().sort_index()
    same = sorted(j[(j.imf - j.unctad).abs() < 0.05].index)
    diff = j.loc[sorted(set(j.index) - set(same))]
    CHECKS.append(f"Senegal inflows, IMF BOP vs UNCTADstat: identical (within 0.05m) in {len(same)} of {len(j)} "
                  f"common years: {same}. They differ in {len(diff)} years ({diff.index.min()}-{diff.index.max()}), "
                  f"largest gap {(diff.imf - diff.unctad).abs().max():.1f}m. IMF BOP for SEN ends {int(b.index.max())}, "
                  f"UNCTAD runs to {int(us.index.max())}.")
    # IMF IIP (equity+debt) vs IMF DIP official total vs UNCTAD inward stock
    i = comp[(comp.iso3 == "SEN") & (comp.measure == "iip_di_inward_position") & (comp.unit.str.startswith("USD"))]
    iip = i.pivot_table(index="year", columns="instrument", values="value").sum(axis=1)
    dip = src[(src.iso3 == "SEN") & (src.counterpart == "World") & (src.measure == "inward_position") &
              (src.data_type.str.startswith("official"))].set_index("year").value
    der = src[(src.iso3 == "SEN") & (src.counterpart == "World") & (src.measure == "inward_position") &
              (src.data_type.str.startswith("derived"))].set_index("year").value
    ust = fs[(fs.iso3 == "SEN") & (fs.measure == "inward_stock") & (fs.unit == "USD millions, current prices")
             ].set_index("year").value
    t = pd.concat([iip.rename("IMF_IIP"), dip.rename("IMF_DIP_official"), der.rename("IMF_DIP_derived"),
                   ust.rename("UNCTAD")], axis=1).sort_index().loc[2009:].round(1)
    CHECKS.append("Senegal inward FDI position, USD millions (IIP = equity + debt):\n" + t.to_string())
    return t


# ---------------------------------------------------------------- manifest part
def count_rows(path):
    if path.endswith(".csv"):
        return len(pd.read_csv(path, low_memory=False))
    if path.endswith(".xlsx"):
        return openpyxl.load_workbook(path, read_only=True).worksheets[0].max_row
    if path.endswith(".xls"):
        return sum(s.nrows for s in xlrd.open_workbook(path).sheets())
    if path.endswith(".json"):
        with open(path, encoding="utf-8") as f:
            return len(json.load(f)["data"]["codelists"][0]["codes"])
    if path.endswith(".pdf"):
        try:
            out = subprocess.run(["pdfinfo", path], capture_output=True, text=True).stdout
        except FileNotFoundError:  # no poppler: pypdf gives the same page counts (checked 2026-11-25)
            import pypdf
            return len(pypdf.PdfReader(path).pages)
        return int(re.search(r"Pages:\s+(\d+)", out).group(1))
    return ""


def write_manifest(clean_files):
    with open(os.path.join(ROOT, "scripts", "t14_fdi", "download_log.json"), encoding="utf-8") as f:
        log = json.load(f)
    rows = []
    for relpath, e in sorted(log.items()):
        p = os.path.join(ROOT, relpath)
        n = count_rows(p) if not relpath.endswith(".7z") else ""
        kind = " pages" if relpath.endswith(".pdf") else (" codes" if relpath.endswith(".json") else "")
        extra = f" Accept header: {e['accept_header']}." if e.get("accept_header") else ""
        note = (f"T1.4 FDI. {e['note']}{extra} rows={n}{kind}. sha256={e['sha256']}. bytes={e['bytes']}.")
        rows.append([relpath, e["source"], e["url"], e["retrieved"], n, note])
    for path, desc, inputs in clean_files:
        rows.append([rel(path), "Derived (T1.4 clean step)", "", TODAY, count_rows(path),
                     f"T1.4 FDI. {desc} Built by {SCRIPT} from {inputs}."])
    out = os.path.join(ROOT, "data", "manifest", "T1.4.csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["file", "source", "url", "retrieved", "rows", "notes"])
        w.writerows(rows)
    return out


def main():
    os.makedirs(CLEAN, exist_ok=True)
    p1, fs = build_flows_stocks()
    p2, comp = build_components()
    p3, src = build_by_source()
    p4, sec = build_by_sector()
    p5, gm = build_greenfield_ma()
    cross_checks(fs, comp, src)
    man = write_manifest([
        (p1, "UNCTADstat FDI inflows, outflows, inward and outward stock for all economies and UNCTAD aggregates, "
             "1990-2025, in USD millions, percent of GDP, percent of GFCF and percent of world.",
         "data/raw/unctadstat/US_FdiFlowsStock.csv"),
        (p2, "Direct investment flows and positions split by instrument (equity, reinvested earnings, debt): IMF "
             "BOP and IIP for SEN and WAEMU/ECOWAS peers (USD), BCEAO 2024 report annex for SEN 2023-2024 (XOF).",
         "data/raw/imf/imf_bop_di_flows.csv, data/raw/imf/imf_iip_di_positions.csv, "
         "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"),
        (p3, "FDI positions and flows by partner economy: IMF DIP official and derived (SEN and peers), OECD "
             "reporters' data with SEN as counterpart, UNCTAD bilateral statistics 2001-2012. IMF DIP values "
             "published as 0.0 are kept with flag 'reported zero', OECD and UNCTAD zeros are left out.",
         "data/raw/imf/imf_dip_*.csv, data/raw/imf/imf_dip_codelist_country.json, "
         "data/raw/oecd_fdi/oecd_fdi_by_counterpart_SEN.csv, data/raw/unctad_bilateral/webdiaeia2014d3_SEN.xls"),
        (p4, "2024 FDI debt inflows (intercompany loans) into Senegal for the six sectors BCEAO names in its text, "
             "not net FDI by sector, plus the 2024 and 2023 net FDI totals and the 2024 debt-inflow total, XOF "
             "billions. data/clean/fdi_sector_flows.csv has all eight sectors.",
         "data/raw/bceao/bceao_bdp_peg_senegal_2024.pdf"),
        (p5, "Announced greenfield FDI projects (value and number, by destination and by source, 2003-2025) and net "
             "cross-border M&A (value and number, sales by seller economy and purchases by purchaser economy, "
             "1990-2025), all economies.",
         "data/raw/unctad_wir/wir26_tab05-08,13,14,16,17.xlsx"),
    ])
    CHECKS.append("PDF text read with: " + ", ".join(PDF_READER))
    for p, d in ((p1, fs), (p2, comp), (p3, src), (p4, sec), (p5, gm)):
        print(f"{rel(p)}: {len(d)} rows")
    print(f"{rel(man)} written")
    print("\nCROSS-CHECKS")
    for c in CHECKS:
        print("-", c)


if __name__ == "__main__":
    main()

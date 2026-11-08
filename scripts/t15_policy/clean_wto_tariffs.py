"""T1.5: clean WTO World Tariff Profiles 2026 into tidy CSVs.

Inputs (data/raw/wto_tariff_profiles/):
  - <ISO2>_e.pdf                one-page tariff profile per ECOWAS/WAEMU member
  - TariffProfilesSummary_E.zip summary tariff tables, all WTO members (all, ag, non-ag)
  - TradeSummary_E.zip          summary trade tables, all WTO members

Outputs (data/clean/):
  - policy_tariffs.csv                  long table: iso3 x scope x measure (all members + product groups)
  - policy_tariffs_freqdist.csv         frequency distribution of duties (15 ECOWAS/WAEMU members)
  - policy_tariffs_duties_faced.csv     Part B: exports to top 5 markets and duties faced

Usage: python3 -I scripts/t15_policy/clean_wto_tariffs.py <repo_root>
"""
import io
import re
import sys
import zipfile
from pathlib import Path

import pandas as pd
import pdfplumber
import pycountry

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".")
RAW = ROOT / "data/raw/wto_tariff_profiles"
CLEAN = ROOT / "data/clean"
RETRIEVED = "2026-11-07"
PDF_URL = "https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/{}_e.pdf"
SUM_URL = "https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TariffProfilesSummary_E.zip"
TRADE_URL = "https://www.wto.org/english/res_e/statis_e/daily_update_e/tariff_profiles/TradeSummary_E.zip"
PUB = "WTO, ITC and UNCTAD, World Tariff Profiles 2026"

ISO2_TO_ISO3 = {"SN": "SEN", "CI": "CIV", "GH": "GHA", "ML": "MLI", "BJ": "BEN", "BF": "BFA",
                "GW": "GNB", "NE": "NER", "TG": "TGO", "CV": "CPV", "GM": "GMB", "GN": "GIN",
                "LR": "LBR", "NG": "NGA", "SL": "SLE"}

# WTO members whose M49 code is not a plain ISO country
SPECIAL_M49 = {918: ("EUN", "European Union"), 490: ("TWN", "Chinese Taipei"), 158: ("TWN", "Chinese Taipei"),
               344: ("HKG", "Hong Kong, China"), 446: ("MAC", "Macao, China"),
               892: ("SRB", "Serbia"), 893: ("MNE", "Montenegro")}  # WTO-internal codes in WTP26 tables

PRODUCT_GROUPS = [
    "Live animals and meat", "Dairy products", "Fruits and vegetables", "Coffee, tea, cocoa and spices",
    "Cereals and food preparations", "Oilseeds, fats and oils", "Sugars and confectionery",
    "Beverages and tobacco", "Cotton, silk and wool", "Other agricultural products",
    "Fish and fish products", "Minerals and metals", "Petroleum", "Chemicals", "Wood, paper, furniture",
    "Textiles", "Clothing", "Rubber, leather and footwear", "Mechanical, office and computing machinery",
    "Electrical machinery and electronic equipment", "Transport equipment", "Other Manufactures"]
AG_GROUPS = set(PRODUCT_GROUPS[:10])

# Right-edge x positions (points) of each column, relative to the page's left margin ("Part" label x0)
COLS_SUMMARY = {"year": 172, "total": 206, "ag": 243, "nonag": 279, "right": 447}
COLS_FREQ = [176, 210, 247, 283, 316, 351, 387, 411, 447]
FREQ_BINS = ["duty_free", "0_to_5", "5_to_10", "10_to_15", "15_to_25", "25_to_50", "50_to_100", "over_100", "nav"]
COLS_PG = [174, 202, 238, 275, 312, 351, 379, 419, 447]
PG_FIELDS = [("bound_simple_avg", "percent"), ("bound_duty_free_share", "percent of HS6 subheadings"),
             ("bound_max_duty", "percent"), ("binding_coverage", "percent of HS6 subheadings"),
             ("mfn_applied_simple_avg", "percent"), ("mfn_applied_duty_free_share", "percent of HS6 subheadings"),
             ("mfn_applied_max_duty", "percent"), ("import_share", "percent of total imports"),
             ("imports_duty_free_share", "percent of group imports")]
COLS_B = [172, 208, 243, 279, 308, 342, 379, 415, 452]
B_FIELDS = ["year", "bilateral_imports_musd", "div_hs2_95pct", "div_hs6_95pct", "mfn_avg_simple",
            "mfn_avg_weighted", "pref_margin_weighted", "duty_free_tl_pct", "duty_free_value_pct"]


def num(tok):
    tok = tok.replace(",", "")
    if tok in {"-", ""}:
        return None
    try:
        return float(tok)
    except ValueError:
        return None


def is_numtok(tok):
    return bool(re.fullmatch(r"-|\d[\d,]*(\.\d+)?", tok))


def lines_of(page, tol=3.0):
    words = page.extract_words()
    words.sort(key=lambda w: (w["top"], w["x0"]))
    lines = []
    for w in words:
        if lines and abs(lines[-1]["top"] - w["top"]) <= tol:
            lines[-1]["words"].append(w)
        else:
            lines.append({"top": w["top"], "words": [w]})
    for ln in lines:
        ln["words"].sort(key=lambda w: w["x0"])
        ln["text"] = " ".join(w["text"] for w in ln["words"])
    return lines


def assign(words, margin, centers, tol=9):
    """Map numeric tokens to column index by right edge."""
    out = {}
    for w in words:
        if not is_numtok(w["text"]):
            continue
        rel = w["x1"] - margin
        best = min(range(len(centers)), key=lambda i: abs(centers[i] - rel))
        if abs(centers[best] - rel) <= tol:
            out[best] = w["text"]
    return out


def parse_profile(pdf_path, iso2):
    iso3 = ISO2_TO_ISO3[iso2]
    with pdfplumber.open(pdf_path) as pdf:
        page = pdf.pages[0]
        lines = lines_of(page)
    margin = next(w["x0"] for ln in lines for w in ln["words"] if w["text"] == "Part")
    country = lines[1]["text"].strip() if len(lines) > 1 else iso3
    tops = {k: next(ln["top"] for ln in lines if ln["text"].startswith(k)) for k in ["Part A.1", "Part A.2", "Part B"]}
    rows, freq, faced, issues = [], [], [], []

    def add(scope, pg, measure, year, val, unit):
        rows.append({"iso3": iso3, "country": country, "scope": scope, "product_group": pg, "measure": measure,
                     "year": year, "value": val, "unit": unit})

    # ---- Part A.1 summary
    summ_cols = list(COLS_SUMMARY.values())
    keys = list(COLS_SUMMARY.keys())
    for ln in [l for l in lines if tops["Part A.1"] < l["top"] < tops["Part A.2"]]:
        t = ln["text"]
        a = {keys[i]: v for i, v in assign(ln["words"], margin, summ_cols).items()}
        if t.startswith("Summary Total"):
            m = re.search(r"since\s+(\d{4})", t)
            if m:
                add("all", "", "wto_member_since", None, float(m.group(1)), "year")
        elif t.startswith("Simple average final bound"):
            for sc in ["total", "ag", "nonag"]:
                add("all" if sc == "total" else sc, "", "bound_simple_avg", None, num(a.get(sc, "-")), "percent")
            add("all", "", "binding_coverage", None, num(a.get("right", "-")), "percent of HS6 subheadings")
        elif t.startswith("MFN applied") and "Simple" not in t:
            add("nonag", "", "binding_coverage", None, num(a.get("right", "-")), "percent of HS6 subheadings")
        elif t.startswith("Simple average") and "bound" not in t:
            yr = num(a.get("year", "-"))
            for sc in ["total", "ag", "nonag"]:
                add("all" if sc == "total" else sc, "", "mfn_applied_simple_avg", yr, num(a.get(sc, "-")), "percent")
            add("ag", "", "ag_tariff_quota_share", None, num(a.get("right", "-")), "percent of HS6 subheadings")
        elif t.startswith("Trade weighted average"):
            yr = num(a.get("year", "-"))
            for sc in ["total", "ag", "nonag"]:
                add("all" if sc == "total" else sc, "", "mfn_applied_trade_weighted_avg", yr, num(a.get(sc, "-")),
                    "percent")
            add("ag", "", "ag_special_safeguard_share", None, num(a.get("right", "-")), "percent of HS6 subheadings")
        elif t.startswith("Imports in billion"):
            yr = num(a.get("year", "-"))
            for sc in ["total", "ag", "nonag"]:
                add("all" if sc == "total" else sc, "", "imports_bn_usd", yr, num(a.get(sc, "-")), "billion US$")

    # ---- Frequency distribution
    sector = None
    for ln in [l for l in lines if tops["Part A.1"] < l["top"] < tops["Part A.2"]]:
        t = ln["text"]
        if t.startswith("Agricultural products"):
            sector = "ag"
            continue
        if t.startswith("Non-agricultural products"):
            sector = "nonag"
            continue
        if sector and (t.startswith("Final bound") or t.startswith("MFN applied") or t.startswith("Imports")):
            kind = "bound_lines" if t.startswith("Final") else ("applied_lines" if t.startswith("MFN") else "imports")
            yr_m = re.search(r"\b(20\d\d)\b", t)
            vals = assign([w for w in ln["words"] if not re.fullmatch(r"20\d\d", w["text"])], margin, COLS_FREQ)
            if len(vals) != 9:
                issues.append(f"{iso3} freq {sector} {kind}: {len(vals)} of 9 cells")
            for i, b in enumerate(FREQ_BINS):
                freq.append({"iso3": iso3, "country": country, "scope": sector, "series": kind,
                             "year": float(yr_m.group(1)) if yr_m else None, "bin": b,
                             "value": num(vals.get(i, "-")), "unit": "percent"})

    # ---- Part A.2 product groups: numeric rows in order
    pg_lines = [l for l in lines if tops["Part A.2"] < l["top"] < tops["Part B"]]
    numrows = []
    for ln in pg_lines:
        vals = assign([w for w in ln["words"] if w["x1"] - margin > 150], margin, COLS_PG)
        if len(vals) >= 5:
            numrows.append(vals)
    if len(numrows) != 22:
        issues.append(f"{iso3} product groups: found {len(numrows)} numeric rows, expected 22")
    for pg, vals in zip(PRODUCT_GROUPS, numrows):
        scope = "pg_ag" if pg in AG_GROUPS else "pg_nonag"
        for i, (field, unit) in enumerate(PG_FIELDS):
            yr = None
            if field.startswith("mfn"):
                yr = next((r["year"] for r in rows if r["measure"] == "mfn_applied_simple_avg"), None)
            if field.startswith("import"):
                yr = next((r["year"] for r in rows if r["measure"] == "imports_bn_usd"), None)
            add(scope, pg, field, yr, num(vals.get(i, "-")), unit)

    # ---- Part B duties faced
    sector = None
    for ln in [l for l in lines if l["top"] > tops["Part B"]]:
        t = ln["text"]
        if t.startswith("Agricultural products"):
            sector = "ag"
            continue
        if t.startswith("Non-agricultural products"):
            sector = "nonag"
            continue
        m = re.match(r"^(\d)\.\s+(.*)$", t)
        if sector and m:
            label = " ".join(w["text"] for w in ln["words"][1:] if w["x1"] - margin < 150)
            vals = assign([w for w in ln["words"] if w["x1"] - margin > 150], margin, COLS_B)
            rec = {"iso3": iso3, "country": country, "scope": sector, "rank": int(m.group(1)), "market": label}
            for i, f in enumerate(B_FIELDS):
                rec[f] = num(vals.get(i, "-"))
            faced.append(rec)
    for r in rows + freq + faced:
        r["source"] = f"{PUB}, country profile {iso2}"
        r["source_url"] = PDF_URL.format(iso2)
        r["retrieved"] = RETRIEVED
    return rows, freq, faced, issues


def m49_to_iso3(code, name):
    code = int(code)
    if code in SPECIAL_M49:
        return SPECIAL_M49[code][0]
    c = pycountry.countries.get(numeric=f"{code:03d}")
    return c.alpha_3 if c else f"M49_{code}"


def read_zip_xlsx(zpath, member):
    with zipfile.ZipFile(zpath) as z:
        return pd.read_excel(io.BytesIO(z.read(member)), sheet_name="Sheet1", header=None)


def parse_summary():
    rows = []
    z = RAW / "TariffProfilesSummary_E.zip"
    spec = [(2, "mfn_applied_year", "year"), (3, "binding_coverage", "percent of HS6 subheadings"),
            (4, "bound_simple_avg", "percent"), (5, "mfn_applied_simple_avg", "percent"),
            (6, "bound_duty_free_share", "percent of HS6 subheadings"),
            (7, "mfn_applied_duty_free_share", "percent of HS6 subheadings"),
            (8, "bound_nav_share", "percent of HS6 subheadings"), (9, "mfn_applied_nav_share", "percent of HS6 subheadings"),
            (10, "bound_share_above_15pct", "percent of HS6 subheadings"),
            (11, "mfn_applied_share_above_15pct", "percent of HS6 subheadings"),
            (12, "bound_share_above_3x_avg", "percent of HS6 subheadings"),
            (13, "mfn_applied_share_above_3x_avg", "percent of HS6 subheadings"),
            (14, "bound_concessions_not_implemented", "percent of HS6 subheadings"),
            (15, "bound_max_duty", "percent"), (16, "mfn_applied_max_duty", "percent"),
            (17, "bound_n_distinct_rates", "count"), (18, "mfn_applied_n_distinct_rates", "count"),
            (19, "bound_coef_variation", "percent"), (20, "mfn_applied_coef_variation", "percent"),
            (21, "mfn_applied_n_tariff_lines", "count")]
    for member, scope in [("Summ_all_EN_WTP26.xlsx", "all"), ("Summ_ag_EN_WTP26.xlsx", "ag"),
                          ("Summ_nonag_EN_WTP26.xlsx", "nonag")]:
        df = read_zip_xlsx(z, member)
        body = df[pd.to_numeric(df[0], errors="coerce").notna()]
        for _, r in body.iterrows():
            name = str(r[1]).strip()
            iso3 = m49_to_iso3(r[0], name)
            year = pd.to_numeric(r[2], errors="coerce")
            for col, measure, unit in spec[1:]:
                v = pd.to_numeric(r[col], errors="coerce")
                if pd.isna(v):
                    continue
                yr = None if measure.startswith("bound") or measure == "binding_coverage" else (
                    None if pd.isna(year) else float(year))
                note = ""
                if measure == "bound_max_duty" and str(r[25]).strip() == "I":
                    note = "maximum based on ad valorem equivalent (italics in source)"
                if measure == "mfn_applied_max_duty" and str(r[26]).strip() == "I":
                    note = "maximum based on ad valorem equivalent (italics in source)"
                rows.append({"iso3": iso3, "country": name, "m49": int(r[0]), "scope": scope, "product_group": "",
                             "measure": measure, "year": yr, "value": float(v), "unit": unit, "flag": note,
                             "source": f"{PUB}, summary tariff tables ({member})", "source_url": SUM_URL,
                             "retrieved": RETRIEVED})
    return rows


def parse_trade_summary():
    rows = []
    df = read_zip_xlsx(RAW / "TradeSummary_E.zip", "Summ_Trade_EN_WTP26.xlsx")
    body = df[pd.to_numeric(df[0], errors="coerce").notna()]
    groups = [(3, "imports_bn_usd", "billion US$"), (6, "mfn_applied_trade_weighted_avg", "percent"),
              (9, "imports_duty_free_share", "percent of imports"),
              (12, "export_div_hs2_chapters", "count of HS chapters (95% of exports)"),
              (15, "export_div_hs6", "count of HS6 subheadings (95% of exports)"),
              (18, "tariff_faced_weighted_top5", "percent")]
    for _, r in body.iterrows():
        name = str(r[1]).strip()
        iso3 = m49_to_iso3(r[0], name)
        year = pd.to_numeric(r[2], errors="coerce")
        dfi = [pd.to_numeric(r[c], errors="coerce") for c in (9, 10, 11)]
        dfi_bad = (not any(pd.isna(x) for x in dfi)) and dfi[0] == 0 and dfi[2] > 0
        for start, measure, unit in groups:
            for off, scope in enumerate(["all", "ag", "nonag"]):
                v = pd.to_numeric(r[start + off], errors="coerce")
                if pd.isna(v):
                    continue
                flag = ""
                if measure == "imports_duty_free_share" and scope == "all" and dfi_bad:
                    flag = "SOURCE INCONSISTENCY: all-products value is 0 while non-ag value is positive; do not use"
                yr = None if pd.isna(year) else float(year)
                if measure.startswith("export") or measure.startswith("tariff_faced"):
                    yr = None
                    flag = flag or "export profile: partner-reported imports, year varies by partner (see Part B)"
                rows.append({"iso3": iso3, "country": name, "m49": int(r[0]), "scope": scope, "product_group": "",
                             "measure": measure, "year": yr, "value": float(v), "unit": unit, "flag": flag,
                             "source": f"{PUB}, summary trade tables", "source_url": TRADE_URL,
                             "retrieved": RETRIEVED})
    return rows


def main():
    prof_rows, freq_rows, faced_rows, issues = [], [], [], []
    for iso2 in ISO2_TO_ISO3:
        r, f, b, iss = parse_profile(RAW / f"{iso2}_e.pdf", iso2)
        prof_rows += r
        freq_rows += f
        faced_rows += b
        issues += iss
    prof = pd.DataFrame(prof_rows)
    prof["m49"] = None
    prof["flag"] = ""
    prof["scope"] = prof["scope"].replace({"total": "all"})
    # keep only product-group and A.1-only measures from the PDFs (all-member tables carry the rest)
    a1_only = {"wto_member_since", "ag_tariff_quota_share", "ag_special_safeguard_share"}
    prof = prof[(prof["scope"].isin(["pg_ag", "pg_nonag"])) | (prof["measure"].isin(a1_only)) |
                ((prof["scope"] == "nonag") & (prof["measure"] == "binding_coverage"))]
    summ = pd.DataFrame(parse_summary())
    trade = pd.DataFrame(parse_trade_summary())
    out = pd.concat([summ, trade, prof], ignore_index=True)
    cols = ["iso3", "country", "m49", "scope", "product_group", "measure", "year", "value", "unit", "flag",
            "source", "source_url", "retrieved"]
    out = out[cols].sort_values(["iso3", "scope", "product_group", "measure"]).reset_index(drop=True)
    out["year"] = out["year"].astype("Int64")
    out.to_csv(CLEAN / "policy_tariffs.csv", index=False)
    fq = pd.DataFrame(freq_rows)
    fq["year"] = fq["year"].astype("Int64")
    fq.to_csv(CLEAN / "policy_tariffs_freqdist.csv", index=False)
    fb = pd.DataFrame(faced_rows)
    fb["year"] = fb["year"].astype("Int64")
    fb.to_csv(CLEAN / "policy_tariffs_duties_faced.csv", index=False)

    # Cross-check: PDF summary values must equal the all-member summary tables
    pdf_sum = pd.DataFrame(prof_rows)
    chk = []
    for (iso3, scope, measure), g in pdf_sum[pdf_sum["product_group"] == ""].groupby(["iso3", "scope", "measure"]):
        sc = "all" if scope == "total" else scope
        src = pd.concat([summ, trade])
        m = src[(src.iso3 == iso3) & (src.scope == sc) & (src.measure == measure)]
        if len(m):
            a, b = g["value"].iloc[0], m["value"].iloc[0]
            if a is not None and not pd.isna(a) and abs(a - b) > 0.051:
                chk.append(f"MISMATCH {iso3} {sc} {measure}: pdf {a} vs table {b}")
    print("rows:", len(out), "freq:", len(fq), "faced:", len(fb))
    print("parse issues:", issues or "none")
    print("pdf vs summary-table cross-check:", chk or "all match")


if __name__ == "__main__":
    main()
